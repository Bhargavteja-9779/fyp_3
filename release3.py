"""Release run 3 (Deviation D4): completion of pre-registered A6 items + probabilistic persistence control.
Called only via `run_all.py --mode full --release --amendment D4 --reason ...` (logged)."""
import json, sys, time
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT / "src"))
import release as R  # noqa: E402
from amrproj.data import load_tidy  # noqa: E402
from amrproj.estimand import Options  # noqa: E402
from amrproj.forecast import PConfig, component_panel, ComponentForecaster, gaussian_samples, m_persist, _pooled_error_sd, stable_id  # noqa: E402
from amrproj import evaluate as ev  # noqa: E402
OUT = ROOT / "results" / "release3"
THR = {"R1": 0.90, "R2": 0.90}


def metrics(d, B=2000, seed=20261201):
    from sklearn.metrics import roc_auc_score
    import statsmodels.api as sm
    out = {"n": len(d), "n_events": int(d.event.sum())}
    est = d.event.sum() >= 10 and (len(d) - d.event.sum()) >= 10

    def core(x):
        o = {"brier_P": float(np.mean((x.pP - x.event) ** 2)), "brier_B1": float(np.mean((x.pB1 - x.event) ** 2))}
        if x.event.nunique() == 2:
            o["auroc_P"] = float(roc_auc_score(x.event, x.pP)); o["auroc_B1"] = float(roc_auc_score(x.event, x.pB1))
        return o
    out.update(core(d))
    if est:
        for m in ("P", "B1"):
            lp = np.log(d["p" + m] / (1 - d["p" + m]))
            f = sm.GLM(d.event, sm.add_constant(lp), family=sm.families.Binomial()).fit()
            citl = sm.GLM(d.event, np.ones((len(d), 1)), family=sm.families.Binomial(), offset=lp).fit()
            out[f"cal_slope_{m}"] = float(f.params.iloc[1]); out[f"citl_{m}"] = float(citl.params.iloc[0])
        groups = {c: g for c, g in d.groupby("country")}; cs = list(groups); rng = np.random.default_rng(seed); bs = []
        for _ in range(B):
            s = pd.concat([groups[c] for c in rng.choice(cs, len(cs))])
            if s.event.nunique() == 2:
                bs.append(core(s))
        bs = pd.DataFrame(bs)
        for k in bs:
            out[k + "_ci"] = [float(bs[k].quantile(.025)), float(bs[k].quantile(.975))]
        out["auroc_diff_ci"] = [float((bs.auroc_P - bs.auroc_B1).quantile(q)) for q in (.025, .975)]
        out["brier_diff_ci"] = [float((bs.brier_P - bs.brier_B1).quantile(q)) for q in (.025, .975)]
    else:
        out["note"] = "not estimable (<10 events or non-events)"
    return out


def lead_time(d):
    rows = []
    for c, g in d.groupby("country"):
        ev_years = sorted(g[g.event == 1].target.unique())
        if not ev_years:
            continue
        first_event = ev_years[0]
        al = g[(g.pP >= 0.5)].origin
        rows.append(dict(country=c, first_event=first_event, first_alert_origin=int(al.min()) if len(al) else None,
                         lead=(first_event - al.min()) if len(al) else None))
    return rows


def release3(reason):
    t0 = time.time(); OUT.mkdir(parents=True, exist_ok=True)
    t = load_tidy()
    internal = (ROOT / "data/splits/internal_countries.txt").read_text().split()
    external = (ROOT / "data/splits/external_countries.txt").read_text().split()
    sel = json.loads((ROOT / "results/dev_selected_configs.json").read_text())
    panel = component_panel(t, internal + external, 2025)
    res = {"reason": reason}
    for estname, opt, src in (("all_pathogen", Options(), ROOT / "results/release/A1_coverage_country_year.csv"),
                              ("spectrum", Options(spectrum=True), ROOT / "results/release2/A1s_spectrum_coverage.csv")):
        obs = pd.read_csv(src)
        for reg in ("R1", "R2"):
            series = ev.l_series(obs, reg); pool = {c: series[c] for c in internal if c in series}
            rows = []
            for setname, cs in (("internal", internal), ("external", external)):
                for (c, T, h) in ev.cases(series, cs, R.TEST_ORIGINS, (1, 2, 3), 2025):
                    f = ComponentForecaster(PConfig(**sel["P"]), ev.N_SAMP, 0).fit(panel, internal, T)
                    sP = f.predict(panel, c, T, h, (reg,), opt)[reg]
                    rng = np.random.default_rng([0, stable_id(c), T, h, stable_id("B1")])
                    hist = series[c][series[c].index <= T]
                    sB = gaussian_samples(m_persist(hist, h), _pooled_error_sd(pool, m_persist, T, h), ev.N_SAMP, rng)
                    y = series[c][T + h]; thr = THR[reg]
                    rows.append(dict(set=setname, country=c, origin=T, h=h, target=T + h, y=y, event=int(y < thr),
                                     pP=((sP < thr).sum() + .5) / (len(sP) + 1), pB1=((sB < thr).sum() + .5) / (len(sB) + 1)))
            d = pd.DataFrame(rows); d.to_csv(OUT / f"A6_{estname}_{reg}.csv", index=False)
            res[f"{estname}_{reg}"] = {s: metrics(d[d.set == s]) for s in ("internal", "external")}
            res[f"{estname}_{reg}"]["lead_time"] = lead_time(d)
    res["runtime_s"] = time.time() - t0
    (OUT / "statistics.json").write_text(json.dumps(res, indent=1, default=float))
    for k, v in res.items():
        if isinstance(v, dict):
            print(k, {s: {m: (round(x, 3) if isinstance(x, float) else x) for m, x in v[s].items() if not m.endswith("_ci")}
                      for s in ("internal", "external")})
