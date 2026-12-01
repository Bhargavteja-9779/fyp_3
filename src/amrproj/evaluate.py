"""Rolling-origin evaluation of all forecasting models (PREREGISTRATION 8)."""
from __future__ import annotations

import time
import numpy as np
import pandas as pd

from .forecast import (ComponentForecaster, PConfig, crps_samples, expit, forecast_arima, forecast_ets,
                       gaussian_samples, logit, m_mean3, m_persist, make_m_trend, _pooled_error_sd,
                       stable_id, _series_stats)

N_SAMP = 1000


def l_series(obs: pd.DataFrame, regimen: str) -> dict:
    o = obs[obs.regimen == regimen]
    return {c: g.set_index("year")["L"].sort_index() for c, g in o.groupby("country")}


def cases(series: dict, countries, origins, horizons, max_target, min_hist=4):
    out = []
    for c in countries:
        s = series.get(c)
        if s is None:
            continue
        for T in origins:
            if (s.index <= T).sum() < min_hist or T not in s.index:
                continue
            for h in horizons:
                if T + h <= max_target and (T + h) in s.index:
                    out.append((c, T, h))
    return out


def score(samples, y):
    q = np.quantile(samples, [0.025, 0.1, 0.5, 0.9, 0.975])
    return dict(crps=crps_samples(samples, y) * 100, ae=abs(q[2] - y) * 100,
                cov80=float(q[1] <= y <= q[3]), cov95=float(q[0] <= y <= q[4]),
                width95=(q[4] - q[0]) * 100, median=q[2])


# ------------------------------------------------------------------ direct baselines

def run_direct(name, series_by_reg, case_list, pool_countries, cfg=None, seed=0):
    """B1-B5 on each regimen's L series. Returns long DataFrame of per-case scores."""
    rows = []
    for reg, series in series_by_reg.items():
        pool = {c: series[c] for c in pool_countries if c in series}
        sd_cache = {}
        for (c, T, h) in case_list[reg]:
            rng = np.random.default_rng([seed, stable_id(c), T, h, stable_id(name)])
            hist = series[c][series[c].index <= T]
            y = series[c][T + h]
            fallback = 0
            if name in ("B1", "B2", "B3"):
                m = {"B1": m_persist, "B2": m_mean3}.get(name) or make_m_trend(cfg["window"])
                key = (T, h)
                if key not in sd_cache:
                    sd_cache[key] = _pooled_error_sd(pool, m, T, h)
                smp = gaussian_samples(m(hist, h), sd_cache[key], N_SAMP, rng)
            elif name == "B4":
                try:
                    smp = forecast_ets(hist, h, N_SAMP, rng)
                except Exception:
                    fallback = 1; smp = gaussian_samples(make_m_trend(5)(hist, h), 0.3, N_SAMP, rng)
            elif name == "B5":
                try:
                    smp = forecast_arima(hist, h, N_SAMP, rng)
                except Exception:
                    fallback = 1; smp = gaussian_samples(make_m_trend(5)(hist, h), 0.3, N_SAMP, rng)
            rows.append(dict(model=name, regimen=reg, country=c, origin=T, h=h, y=y, fallback=fallback,
                             **score(smp, y)))
    return pd.DataFrame(rows)


# ------------------------------------------------------------------ B6 LightGBM

def _gbm_features(series_by_reg, comp_obs, c, T, h, reg):
    s = series_by_reg[reg][c]
    hist = s[s.index <= T]
    f = {"h": h, "year": T}
    vals = logit(hist.values)
    for i in range(3):
        f[f"L_lag{i}"] = vals[-1 - i] if len(vals) > i else np.nan
    f["L_slope"] = np.polyfit(hist.index.values[-5:], vals[-5:], 1)[0] if len(vals) >= 3 else np.nan
    co = comp_obs.get((c, T), {})
    for k, v in co.items():
        f[k] = v
    return f


def comp_obs_table(panel):
    """{(country, year): {feature: value}} logit resistance + pathogen shares at each year."""
    out = {}
    res = panel[~panel.comp.str.startswith("W:")]
    for r in res.itertuples(index=False):
        out.setdefault((r.country, r.year), {})["r_" + r.comp] = float(logit((r.R + 0.5) / (r.N + 1)))
    w = panel[panel.comp.str.startswith("W:")]
    tot = w.groupby(["country", "year"]).N.sum()
    for r in w.itertuples(index=False):
        t = tot.get((r.country, r.year), 0)
        out.setdefault((r.country, r.year), {})["w_" + r.comp[2:]] = r.N / t if t > 0 else np.nan
    return out


def run_gbm(series_by_reg, case_list, pool_countries, comp_obs, params, seeds=range(10)):
    import lightgbm as lgb
    rows = []
    for reg, series in series_by_reg.items():
        origins = sorted({T for (_, T, _) in case_list[reg]})
        for T in origins:
            # training rows: pool countries, origins T' with T'+h <= T
            X, Y = [], []
            for c in pool_countries:
                if c not in series:
                    continue
                s = series[c]
                for To in s.index:
                    for h in (1, 2, 3):
                        if To + h <= T and (To + h) in s.index and (s.index <= To).sum() >= 3:
                            X.append(_gbm_features(series_by_reg, comp_obs, c, To, h, reg)); Y.append(logit(s[To + h]))
            X = pd.DataFrame(X); Y = np.array(Y)
            cols = list(X.columns)
            preds = {}
            for (c, To, h) in [k for k in case_list[reg] if k[1] == T]:
                preds[(c, To, h)] = pd.DataFrame([_gbm_features(series_by_reg, comp_obs, c, To, h, reg)]).reindex(columns=cols)
            if not preds:
                continue
            P = pd.concat(preds.values()); keys = list(preds.keys())
            qs = {}
            for a in (0.05, 0.5, 0.95):
                acc = np.zeros(len(P))
                for sd in seeds:
                    m = lgb.LGBMRegressor(objective="quantile", alpha=a, random_state=sd, verbose=-1,
                                          subsample=0.8, subsample_freq=1, colsample_bytree=0.8, **params)
                    m.fit(X, Y)
                    acc += m.predict(P)
                qs[a] = acc / len(seeds)
            for i, (c, To, h) in enumerate(keys):
                mu = qs[0.5][i]; sd = max((qs[0.95][i] - qs[0.05][i]) / (2 * 1.645), 1e-3)
                rng = np.random.default_rng([0, stable_id(c), To, h, 6])
                smp = gaussian_samples(mu, sd, N_SAMP, rng)
                y = series[c][To + h]
                rows.append(dict(model="B6", regimen=reg, country=c, origin=To, h=h, y=y, fallback=0, **score(smp, y)))
    return pd.DataFrame(rows)


# ------------------------------------------------------------------ proposed P

def run_P(name, cfg: PConfig, panel, series_by_reg, case_list, pool_countries, opt=None, seed=0):
    rows = []
    regs = list(series_by_reg)
    allcases = sorted({k for r in regs for k in case_list[r]})
    fitted = {}
    for (c, T, h) in allcases:
        if T not in fitted:
            f = ComponentForecaster(cfg, N_SAMP, seed)
            if cfg.direct:
                f.pool = {}
                for r in regs:
                    bs, vbs, sds = [], [], []
                    for pc in pool_countries:
                        s = series_by_reg[r].get(pc)
                        if s is None:
                            continue
                        s = s[s.index <= T]
                        if len(s) < 4:
                            continue
                        b, vb, sdd = _series_stats(logit(s.values), s.index.values.astype(float), cfg.window)
                        if np.isfinite(vb):
                            bs.append(b); vbs.append(vb)
                        if np.isfinite(sdd):
                            sds.append(sdd)
                    if len(bs) >= 3:
                        f.pool["L:" + r] = dict(mu=float(np.mean(bs)), tau2=max(float(np.var(bs) - np.mean(vbs)), 1e-6),
                                                sd=float(np.median(sds)))
            else:
                f.fit(panel, pool_countries, T)
            fitted[T] = f
        f = fitted[T]
        want = [r for r in regs if (c, T, h) in set(case_list[r])]
        smp = f.predict(panel, c, T, h, tuple(want), opt, L_hist={r: series_by_reg[r][c] for r in want})
        for r in want:
            y = series_by_reg[r][c][T + h]
            rows.append(dict(model=name, regimen=r, country=c, origin=T, h=h, y=y, fallback=0, **score(smp[r], y)))
    return pd.DataFrame(rows)
