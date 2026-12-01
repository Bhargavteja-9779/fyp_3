"""Release run 2 (exploratory; PREREGISTRATION Deviations D1, D2). Frozen hyperparameters from
results/dev_selected_configs.json; no retuning. Called only via
`run_all.py --mode full --release --amendment D2 --reason ...` (access logged)."""
import json, sys, time
from pathlib import Path
import numpy as np
import pandas as pd
ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
import release as R  # noqa: E402
from amrproj.data import load_tidy  # noqa: E402
from amrproj.estimand import Options  # noqa: E402
from amrproj.forecast import PConfig, component_panel, ComponentForecaster  # noqa: E402
from amrproj import evaluate as ev  # noqa: E402

OUT = ROOT / "results" / "release2"


def run_P_opt(name, cfg, panel, series, cl, pool, opt):
    return ev.run_P(name, PConfig(**cfg), panel, series, cl, pool, opt=opt)


def release2(reason):
    t0 = time.time(); OUT.mkdir(parents=True, exist_ok=True)
    t = load_tidy()
    internal = (ROOT / "data/splits/internal_countries.txt").read_text().split()
    external = (ROOT / "data/splits/external_countries.txt").read_text().split()
    sel = json.loads((ROOT / "results/dev_selected_configs.json").read_text())
    st = {"reason": reason, "label": "exploratory (Deviations D1, D2)"}
    # D1: S1 corrected
    s1, inc = R.all_draws(t, Options(i_as_resistant=True))
    base = pd.read_csv(ROOT / "results/release/A1_coverage_country_year.csv")
    o1 = R.summarise(s1, inc); o1.to_csv(OUT / "S1_corrected.csv", index=False)
    m = base.merge(o1, on=["country", "year", "regimen"], suffixes=("", "_s"))
    st["S1_corrected"] = {r: dict(median_diff_pp=float(((g.L_s - g.L) * 100).median()),
                                  max_abs_diff_pp=float(((g.L_s - g.L) * 100).abs().max()))
                          for r, g in m.groupby("regimen")}
    # D2: spectrum-restricted coverage
    opt = Options(spectrum=True)
    store, inc = R.all_draws(t, opt)
    obs = R.summarise(store, inc); obs.to_csv(OUT / "A1s_spectrum_coverage.csv", index=False)
    eu = obs.groupby(["regimen", "year"]).agg(median_L=("L", "median"), median_U=("U", "median"),
                                               q1_L=("L", lambda s: s.quantile(.25)), q3_L=("L", lambda s: s.quantile(.75)),
                                               n_countries=("country", "nunique")).reset_index()
    eu.to_csv(OUT / "A1s_eu_median_by_year.csv", index=False)
    st["A1s_share_below90"] = {r: float((g.L < 0.90).mean()) for r, g in obs.groupby("regimen")}
    ch = R.change(store); ch.to_csv(OUT / "A2s_change.csv", index=False)
    a4 = {}
    for name, kw in {"R1s_cov90_ECO10": dict(), "R1s_cov90_ECO20": dict(thr_res=0.20),
                     "R1s_cov90_ECOorKPN10": dict(rule="ECOorKPN"), "R1s_cov80_ECO10": dict(thr_cov=0.80),
                     "R1s_cov95_ECO10": dict(thr_cov=0.95), "R3s_cov90_KPNcarb10": dict(reg="R3")}.items():
        f = R.flags(obs, t, **kw); f.to_csv(OUT / f"A4s_flags_{name}.csv", index=False)
        a4[name] = R.agreement(f)
    st["A4s"] = a4
    # A5/A6 with spectrum-restricted target, frozen configs
    fobs = obs[obs.regimen.isin(R.FREGS)]
    allc = internal + external
    panel = component_panel(t, allc, 2025)
    series = {r: ev.l_series(fobs, r) for r in R.FREGS}
    frames = []
    for setname, cs in (("internal", internal), ("external", external)):
        cl = {r: ev.cases(series[r], cs, R.TEST_ORIGINS, (1, 2, 3), 2025) for r in R.FREGS}
        fs = [ev.run_direct(mm, series, cl, internal, sel.get(mm, {})) for mm in ["B1", "B2", "B3", "B4", "B5"]]
        fs.append(ev.run_gbm(series, cl, internal, ev.comp_obs_table(panel), sel["B6"]))
        fs.append(run_P_opt("P", sel["P"], panel, series, cl, internal, opt))
        d = pd.concat(fs); d["set"] = setname; frames.append(d)
    fc = pd.concat(frames); fc.to_csv(OUT / "A5s_forecast_cases.csv", index=False)
    summ = fc.groupby(["set", "regimen", "model"]).agg(n=("crps", "size"), crps=("crps", "mean"), mae=("ae", "mean"),
                                                        cov80=("cov80", "mean"), cov95=("cov95", "mean")).reset_index()
    summ.to_csv(OUT / "A5s_forecast_summary.csv", index=False)
    fc.groupby(["set", "regimen", "model", "h"]).crps.mean().reset_index().to_csv(OUT / "A5s_forecast_by_horizon.csv", index=False)
    comps = {}
    for s in ("internal", "external"):
        d = fc[fc.set == s]
        res = {b: R.cluster_boot_diff(d, "P", b) for b in ["B1", "B2", "B3", "B4", "B5", "B6"]}
        adj = R.holm(np.array([res[b]["p"] for b in res]))
        for (b, r), a in zip(res.items(), adj):
            r["p_holm"] = float(a)
        comps[s] = res
    st["A5s"] = comps
    # A6 early warning on spectrum-restricted R1, P and best simple baseline (persistence, B1)
    ser = series["R1"]; rows = []
    for s, cs in (("internal", internal), ("external", external)):
        for (c, T, h) in ev.cases(ser, cs, R.TEST_ORIGINS, (1, 2, 3), 2025):
            f = ComponentForecaster(PConfig(**sel["P"]), ev.N_SAMP, 0).fit(panel, internal, T)
            smp = f.predict(panel, c, T, h, ("R1",), opt)["R1"]
            rows.append(dict(set=s, country=c, origin=T, h=h, y=ser[c][T + h], p_event=float((smp < 0.90).mean()),
                             p_event95=float((smp < 0.95).mean()), last_obs=ser[c][T]))
    ew = pd.DataFrame(rows); ew.to_csv(OUT / "A6s_cases.csv", index=False)
    st["A6s"] = {s: R.early_warning(ew[ew.set == s]) for s in ("internal", "external")}
    pers = ew.assign(p_event=(ew.last_obs < 0.90).astype(float))
    st["A6s_persistence_rule"] = {s: R.early_warning(pers[pers.set == s]) for s in ("internal", "external")}
    st["runtime_s"] = time.time() - t0
    (OUT / "statistics.json").write_text(json.dumps(st, indent=2, default=float))
    print(json.dumps({k: st[k] for k in ["A1s_share_below90"]}, indent=1, default=float))
    print(json.dumps(st["A4s"]["R1s_cov90_ECO10"], default=float))
    print(json.dumps({s: {k: v for k, v in st["A6s"][s].items() if k != "net_benefit"} for s in st["A6s"]}, default=float))
