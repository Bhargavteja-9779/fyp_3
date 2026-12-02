"""Forecasting of the coverage lower bound L (PREREGISTRATION section 8).

All models return predictive samples of L(c, T+h, r) given data with year <= T.
Development code must call `observed_coverage` / `component_panel` with
countries = internal countries and max_year <= 2022 (enforced by run_all.py).
"""
from __future__ import annotations

import warnings
from dataclasses import dataclass

import numpy as np
import pandas as pd

from .data import pathogen_counts
from .estimand import PATHOGENS, Options, coverage_draws, coverage_from_components

COMPONENTS = [("ECO", "3GC"), ("ECO", "AG"), ("ECO", "CARB"), ("ECO", "COMB"), ("ECO", "AMP"),
              ("KPN", "3GC"), ("KPN", "AG"), ("KPN", "CARB"), ("KPN", "COMB"),
              ("PAE", "AG"), ("PAE", "CARB"), ("ACI", "AG"), ("ACI", "CARB"),
              ("SAU", "MRSA"), ("SPN", "PEN"), ("EFA", "VAN"), ("EFM", "VAN"), ("EFA", "AMP"), ("EFM", "AMP")]
EPS = 1e-4


def stable_id(s: str) -> int:
    """Deterministic small integer from a string (Python hash() is salted per process)."""
    return sum((i + 1) * ord(ch) for i, ch in enumerate(s)) % 100003


def logit(p):
    p = np.clip(p, EPS, 1 - EPS)
    return np.log(p / (1 - p))


def expit(x):
    return 1 / (1 + np.exp(-x))


# ---------------------------------------------------------------- observed data

def observed_coverage(t: pd.DataFrame, countries, years, nd=4000, seed=20261201, regimens=("R1", "R2", "R3"),
                      opt: Options | None = None) -> pd.DataFrame:
    """Median L and U (and 2.5/97.5 percentiles) per included country-year-regimen."""
    from .data import inclusion
    inc = inclusion(t, (min(years), max(years)))
    cnt = pathogen_counts(t)
    rows = []
    sub = t[t.country.isin(countries) & t.year.between(min(years), max(years))]
    for (c, y), cell in sub.groupby(["country", "year"]):
        if (c, y) not in inc.index or not inc.loc[(c, y), "included"]:
            continue
        rng = np.random.default_rng([seed, stable_id(c), y])
        counts = cnt.loc[(c, y)].to_dict()
        res, _, _ = coverage_draws(cell, counts, rng, nd, opt, regimens)
        for r, (L, U) in res.items():
            rows.append(dict(country=c, year=y, regimen=r, L=np.median(L), U=np.median(U),
                             L_lo=np.percentile(L, 2.5), U_hi=np.percentile(U, 97.5),
                             incomplete_mix=bool(inc.loc[(c, y), "incomplete_mix"])))
    return pd.DataFrame(rows)


def component_panel(t: pd.DataFrame, countries, max_year: int, min_year: int = 2005) -> pd.DataFrame:
    """Long table: country, year, comp, N, R (resistance cells) plus pathogen counts (comp='W:<k>')."""
    sub = t[t.country.isin(countries) & t.year.between(min_year, max_year)]
    rows = []
    keys = set(COMPONENTS)
    for r in sub.itertuples(index=False):
        if (r.pathogen, r.group) in keys:
            rows.append((r.country, r.year, f"{r.pathogen}|{r.group}", float(r.N), float(r.R)))
    cnt = pathogen_counts(sub)
    for (c, y), row in cnt.iterrows():
        for k in PATHOGENS:
            rows.append((c, y, f"W:{k}", float(row[k]), np.nan))
    return pd.DataFrame(rows, columns=["country", "year", "comp", "N", "R"])


# ---------------------------------------------------------------- scoring

def crps_samples(x: np.ndarray, y: float) -> float:
    """CRPS of empirical distribution x at observation y (energy form)."""
    x = np.sort(np.asarray(x, float))
    n = len(x)
    t1 = np.mean(np.abs(x - y))
    # E|X - X'| = 2/n^2 * sum_i (2i - n - 1) x_(i)
    t2 = 2.0 / (n * n) * np.sum((2 * np.arange(1, n + 1) - n - 1) * x)
    return t1 - 0.5 * t2


# ---------------------------------------------------------------- direct baselines

def _hist(series: pd.Series, T: int) -> pd.Series:
    s = series[series.index <= T].dropna()
    return s


def _pooled_error_sd(all_series: dict, method, T: int, h: int, min_len=4, fixed_fallback=False) -> float:
    """Empirical sd of h-step logit errors of `method` from rolling origins <= T-h over all series.
    R04-1 fix: if fewer than 5 errors with min_len history, relax to min_len=1; if still too few, use the sd of
    observed h-step logit changes in the pool. fixed_fallback=True reproduces the original (0.5) behaviour."""
    def collect(ml):
        errs = []
        for s in all_series.values():
            s = s[s.index <= T]
            for o in s.index:
                if o + h > T or (o + h) not in s.index:
                    continue
                hist = s[s.index <= o]
                if len(hist) < ml:
                    continue
                errs.append(logit(s[o + h]) - method(hist, h))
        return errs
    errs = collect(min_len)
    if len(errs) >= 5:
        return float(np.std(errs))
    if fixed_fallback:
        return 0.5
    errs = collect(1)
    if len(errs) >= 5:
        return float(np.std(errs))
    ch = [logit(s[o + h]) - logit(s[o]) for s in all_series.values() for o in s.index
          if o + h <= T and (o + h) in s.index]
    return float(np.std(ch)) if len(ch) >= 2 else 0.5


def m_persist(hist, h):
    return logit(hist.iloc[-1])


def m_mean3(hist, h):
    return float(np.mean(logit(hist.iloc[-3:].values)))


def make_m_trend(w):
    def f(hist, h):
        z = hist.iloc[-w:]
        x = z.index.values.astype(float); y = logit(z.values)
        if len(z) < 3:
            return y[-1]
        b = np.polyfit(x, y, 1)
        return float(np.polyval(b, hist.index.max() + h))
    return f


def gaussian_samples(mu, sd, n, rng):
    return expit(rng.normal(mu, sd, n))


def forecast_ets(hist, h, n, rng):
    from statsmodels.tsa.holtwinters import ExponentialSmoothing
    y = logit(hist.values)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        m = ExponentialSmoothing(y, trend="add", damped_trend=True, initialization_method="estimated").fit()
    mu = m.forecast(h)[-1]
    sd = np.std(m.resid) * np.sqrt(h) if len(y) > 3 else 0.3
    return gaussian_samples(mu, max(sd, 1e-3), n, rng)


def forecast_arima(hist, h, n, rng):
    from statsmodels.tsa.arima.model import ARIMA
    y = logit(hist.values)
    best = None
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for d in (0, 1):
            for p in (0, 1):
                for q in (0, 1):
                    try:
                        f = ARIMA(y, order=(p, d, q), trend="c" if d == 0 else "n").fit()
                        k = p + q + 1 + (1 if d == 0 else 0); nobs = len(y) - d
                        aicc = f.aic + (2 * k * (k + 1)) / max(nobs - k - 1, 1)
                        if best is None or aicc < best[0]:
                            best = (aicc, f)
                    except Exception:
                        continue
    fc = best[1].get_forecast(h)
    mu = fc.predicted_mean[-1]; sd = np.sqrt(fc.var_pred_mean[-1])
    return gaussian_samples(mu, max(sd, 1e-3), n, rng)


# ---------------------------------------------------------------- proposed model P

@dataclass
class PConfig:
    window: int = 6          # drift estimation window (years)
    damping: float = 0.8     # phi
    shrink_mult: float = 1.0  # multiplies empirical-Bayes shrinkage weight towards pooled drift; 0 = no pooling
    full_pool: bool = False  # use pooled drift only
    meas_error: bool = True  # sample state at T from binomial posterior
    min_year: int = 2005     # history start for components (ablation: 2012)
    direct: bool = False     # ablation: model L directly with the pooled trend model


def _series_stats(y: np.ndarray, x: np.ndarray, window: int):
    """OLS drift over last `window` points and its variance; random-walk innovation sd."""
    xs, ys = x[-window:], y[-window:]
    if len(xs) < 3:
        return 0.0, np.inf, np.nan
    b, a = np.polyfit(xs, ys, 1)
    res = ys - (a + b * xs)
    s2 = np.sum(res ** 2) / max(len(xs) - 2, 1)
    vb = s2 / np.sum((xs - xs.mean()) ** 2)
    innov = np.diff(y)
    innov_sd = np.std(innov - b) if len(innov) >= 2 else np.nan
    return b, vb, innov_sd


class ComponentForecaster:
    """Partially pooled damped local-trend forecaster for every component, recombined into L."""

    def __init__(self, cfg: PConfig, n_samples=1000, seed=0):
        self.cfg, self.n, self.seed = cfg, n_samples, seed

    def fit(self, panel: pd.DataFrame, pool_countries, T: int):
        """Learn pooled drift mean/variance and innovation sd per component from pool countries <= T."""
        cfg = self.cfg
        p = panel[(panel.year <= T) & (panel.year >= cfg.min_year)]
        self.pool = {}
        pp = p[p.country.isin(pool_countries)]
        eco = pp[pp.comp == "W:ECO"].set_index(["country", "year"]).N
        for comp, g in pp.groupby("comp"):
            if comp == "W:ECO":
                continue
            bs, vbs, sds = [], [], []
            for c, gc in g.groupby("country"):
                if comp.startswith("W:"):
                    gc = gc.sort_values("year")
                    e = eco.reindex(list(zip(gc.country, gc.year))).values
                    ok = (gc.N.values > 0) & (e > 0)
                    x, y = gc.year.values[ok].astype(float), np.log(gc.N.values[ok] / e[ok])
                else:
                    x, y = self._xy(gc, comp)
                if len(x) < 4:
                    continue
                b, vb, sd = _series_stats(y, x, cfg.window)
                if np.isfinite(vb):
                    bs.append(b); vbs.append(vb)
                if np.isfinite(sd):
                    sds.append(sd)
            if len(bs) >= 3:
                bs, vbs = np.array(bs), np.array(vbs)
                mu = float(np.mean(bs))
                tau2 = max(float(np.var(bs) - np.mean(vbs)), 1e-6)
                self.pool[comp] = dict(mu=mu, tau2=tau2, sd=float(np.median(sds)) if sds else 0.2)
        return self

    @staticmethod
    def _xy(gc, comp):
        gc = gc.sort_values("year")
        if comp.startswith("W:"):
            return gc.year.values.astype(float), gc.N.values  # raw counts; log-ratios built later
        y = logit((gc.R.values + 0.5) / (gc.N.values + 1.0))
        return gc.year.values.astype(float), y

    def _drift(self, comp, b, vb):
        pool = self.pool.get(comp)
        if pool is None:
            return b, vb
        if self.cfg.full_pool:
            return pool["mu"], pool["tau2"]
        if not np.isfinite(vb):
            return pool["mu"], pool["tau2"]
        lam = pool["tau2"] / (pool["tau2"] + vb)          # weight on own drift
        lam = 1 - min(1.0, (1 - lam) * self.cfg.shrink_mult)  # shrink_mult scales pull to pool
        d = lam * b + (1 - lam) * pool["mu"]
        v = lam ** 2 * vb + (1 - lam) ** 2 * pool["tau2"] / 4
        return d, v

    def _simulate(self, comp, x, y, T, h, rng, n_at_T=None, r_at_T=None):
        cfg = self.cfg
        b, vb, sd = _series_stats(y, x, cfg.window)
        d, vd = self._drift(comp, b, vb)
        pool = self.pool.get(comp, {})
        sd = pool.get("sd", sd if np.isfinite(sd) else 0.2)
        if cfg.meas_error and n_at_T is not None:
            p0 = rng.beta(r_at_T + 0.5, n_at_T - r_at_T + 0.5, self.n)
            y0 = logit(p0)
        else:
            y0 = np.full(self.n, y[-1])
        dd = rng.normal(d, np.sqrt(max(vd, 0.0)), self.n)
        phi = cfg.damping
        damp_sum = sum(phi ** i for i in range(1, h + 1))
        noise = rng.normal(0, sd * np.sqrt(h), self.n)
        return y0 + damp_sum * dd + noise

    def predict(self, panel: pd.DataFrame, country: str, T: int, h: int, regimens=("R1",),
                opt: Options | None = None, L_hist: dict | None = None):
        """Returns {regimen: samples of L}. For direct ablation L_hist = {regimen: pd.Series}."""
        rng = np.random.default_rng([self.seed, stable_id(country), T, h])
        cfg = self.cfg
        if cfg.direct:
            out = {}
            for r in regimens:
                s = L_hist[r][L_hist[r].index <= T].dropna()
                x, y = s.index.values.astype(float), logit(s.values)
                out[r] = expit(self._simulate("L:" + r, x, y, T, h, rng))
            return out
        g = panel[(panel.country == country) & (panel.year <= T) & (panel.year >= cfg.min_year)]
        rd = {}
        for comp, gc in g[~g.comp.str.startswith("W:")].groupby("comp"):
            gc = gc.sort_values("year")
            if gc.year.max() != T or len(gc) < 3:
                continue  # component not reported at origin -> unknown (bounds [0,1])
            x, y = self._xy(gc, comp)
            last = gc.iloc[-1]
            z = self._simulate(comp, x, y, T, h, rng, last.N, last.R)
            p, grp = comp.split("|")
            rd[(p, grp)] = expit(z)
        # pathogen mix: additive log-ratios vs E. coli
        W = g[g.comp.str.startswith("W:")].pivot_table(index="year", columns="comp", values="N").sort_index()
        W.columns = [c[2:] for c in W.columns]
        present = [k for k in PATHOGENS if k in W and W[k].iloc[-1] > 0]
        lr = {}
        for k in present:
            if k == "ECO":
                continue
            yrs = W.index[(W[k] > 0) & (W["ECO"] > 0)]
            x = yrs.values.astype(float)
            y = np.log(W.loc[yrs, k].values / W.loc[yrs, "ECO"].values)
            lr[k] = self._simulate("W:" + k, x, y, T, h, rng) if len(x) >= 3 else np.full(self.n, y[-1])
        expo = {"ECO": np.ones(self.n)}
        for k, v in lr.items():
            expo[k] = np.exp(v)
        tot = sum(expo.values())
        w = {k: (expo[k] / tot if k in expo else np.zeros(self.n)) for k in PATHOGENS}
        res, _ = coverage_from_components(rd, w, list(present), self.n, opt, tuple(regimens))
        return {r: res[r][0] for r in regimens}
