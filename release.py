"""Pre-registered release run (PREREGISTRATION A1-A6, S1-S8). Called only via
`run_all.py --mode full --release --reason ...`, which logs access first.
Writes results/release/*.csv, results/raw_results.csv, results/metrics.json, results/statistics.json."""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
from amrproj.data import load_tidy, pathogen_counts, inclusion  # noqa: E402
from amrproj.estimand import Options, coverage_draws, PATHOGENS  # noqa: E402
from amrproj.forecast import PConfig, component_panel, stable_id  # noqa: E402
from amrproj import evaluate as ev  # noqa: E402

OUT = ROOT / "results" / "release"
SEED = 20261201
ND = 4000
REGS = ["R1", "R2", "R3", "R4", "R5", "R6"]
FREGS = ["R1", "R2", "R3"]
TEST_ORIGINS = [2022, 2023, 2024]
MAXY = 2025
W2 = (2023, 2025)
REGION = {**{c: "Northern" for c in "DK EE FI IS IE LV LT NO SE UK".split()},
          **{c: "Western" for c in "AT BE FR DE LI LU NL".split()},
          **{c: "Southern" for c in "EL IT MT PT ES SI HR".split()},
          **{c: "Eastern" for c in "BG CZ HU PL RO SK".split()},
          "CY": "Western Asia (UN M49)"}


# ------------------------------------------------------------------ A1 draws for all country-years

def all_draws(t, opt=None, regimens=REGS, years=None, fixed=None):
    years = years or (2012, MAXY)
    inc = inclusion(t, years)
    cnt = pathogen_counts(t)
    store = {}
    for (c, y), cell in t[t.year.between(*years)].groupby(["country", "year"]):
        if (c, y) not in inc.index or not inc.loc[(c, y), "included"]:
            continue
        rng = np.random.default_rng([SEED, stable_id(c), y])
        o = opt
        if fixed is not None:
            o = Options(**{**(opt.__dict__ if opt else {}), "fixed_weights": fixed[c]})
        res, comp, w = coverage_draws(cell, cnt.loc[(c, y)].to_dict(), rng, ND, o, regimens)
        store[(c, y)] = res
    return store, inc


def summarise(store, inc):
    rows = []
    for (c, y), res in store.items():
        for r, (L, U) in res.items():
            rows.append(dict(country=c, year=y, regimen=r, L=np.median(L), U=np.median(U), width=np.median(U) - np.median(L),
                             L_lo=np.percentile(L, 2.5), U_hi=np.percentile(U, 97.5),
                             incomplete_mix=bool(inc.loc[(c, y), "incomplete_mix"]),
                             total_isolates=float(inc.loc[(c, y), "total_isolates"]), region=REGION.get(c, "?")))
    return pd.DataFrame(rows)


# ------------------------------------------------------------------ A2 change, A3 decomposition

def change(store, regimens=REGS, w1=(2012, 2014), w2=None):
    w2 = w2 or W2
    rows = []
    countries = sorted({c for c, _ in store})
    for c in countries:
        y1 = [y for y in range(w1[0], w1[1] + 1) if (c, y) in store]
        y2 = [y for y in range(w2[0], w2[1] + 1) if (c, y) in store]
        if len(y1) < 2 or len(y2) < 2:
            continue
        for r in regimens:
            a = np.mean([store[(c, y)][r][0] for y in y1], axis=0)
            b = np.mean([store[(c, y)][r][0] for y in y2], axis=0)
            d = (b - a) * 100
            rows.append(dict(country=c, regimen=r, L_early=np.median(a), L_late=np.median(b), diff_pp=np.median(d),
                             diff_lo=np.percentile(d, 2.5), diff_hi=np.percentile(d, 97.5),
                             years_early=len(y1), years_late=len(y2)))
    return pd.DataFrame(rows)


def point_q_w(t):
    """Point estimates for R1 Kitagawa decomposition: w_k (shares) and q_k (R1 coverage, SPN at lower bound)."""
    cnt = pathogen_counts(t)
    rows = []
    for (c, y), g in t.groupby(["country", "year"]):
        if (c, y) not in cnt.index:
            continue
        n = cnt.loc[(c, y)]
        if n.sum() <= 0:
            continue
        r = {(a.pathogen, a.group): (a.R + 0.5) / (a.N + 1) for a in g.itertuples()}
        q = {"ECO": 1 - r.get(("ECO", "3GC"), np.nan), "KPN": 1 - r.get(("KPN", "3GC"), np.nan), "PAE": 0.0, "ACI": 0.0,
             "SAU": 1 - r.get(("SAU", "MRSA"), np.nan), "SPN": 1 - r.get(("SPN", "PEN"), np.nan), "EFA": 0.0, "EFM": 0.0}
        for k in PATHOGENS:
            rows.append(dict(country=c, year=y, pathogen=k, w=n[k] / n.sum(), q=q[k]))
    return pd.DataFrame(rows)


def kitagawa(qw, countries, w1=(2012, 2014), w2=None):
    w2 = w2 or W2
    rows = []
    for c in countries:
        g = qw[qw.country == c]
        a = g[g.year.between(*w1)].groupby("pathogen")[["w", "q"]].mean()
        b = g[g.year.between(*w2)].groupby("pathogen")[["w", "q"]].mean()
        if a.empty or b.empty or a.q.isna().any() or b.q.isna().any():
            continue
        a, b = a.reindex(PATHOGENS).fillna(0), b.reindex(PATHOGENS).fillna(0)
        mix = (((a.q + b.q) / 2) * (b.w - a.w)).sum() * 100
        res = (((a.w + b.w) / 2) * (b.q - a.q)).sum() * 100
        rows.append(dict(country=c, total_pp=mix + res, mix_pp=mix, resistance_pp=res))
    return pd.DataFrame(rows)


# ------------------------------------------------------------------ A4 agreement

def flags(obs, t, thr_cov=0.90, thr_res=0.10, reg="R1", rule="ECO"):
    o = obs[obs.regimen == reg].set_index(["country", "year"])
    g = t[t.group.isin(["3GC", "CARB"])].copy()
    g["p"] = g.R / g.N
    res_rule = {}
    for (c, y), gg in g.groupby(["country", "year"]):
        d = {(a.pathogen, a.group): a.p for a in gg.itertuples()}
        if reg == "R3":
            v = d.get(("KPN", "CARB"))
            res_rule[(c, y)] = None if v is None else v > thr_res
        elif rule == "ECO":
            v = d.get(("ECO", "3GC"))
            res_rule[(c, y)] = None if v is None else v > thr_res
        else:
            v1, v2 = d.get(("ECO", "3GC")), d.get(("KPN", "3GC"))
            res_rule[(c, y)] = None if v1 is None or v2 is None else (v1 > thr_res or v2 > thr_res)
    rows = []
    for (c, y), r in o.iterrows():
        rr = res_rule.get((c, y))
        if rr is None:
            continue
        rows.append(dict(country=c, year=y, cov_flag=bool(r.L < thr_cov), res_flag=bool(rr), L=r.L))
    return pd.DataFrame(rows)


def agreement(f, B=2000, seed=SEED):
    def stats(df):
        either = (df.cov_flag | df.res_flag).sum()
        disc = (df.cov_flag ^ df.res_flag).sum()
        po = 1 - df.cov_flag.ne(df.res_flag).mean()
        pa, pb = df.cov_flag.mean(), df.res_flag.mean()
        pe = pa * pb + (1 - pa) * (1 - pb)
        kappa = (po - pe) / (1 - pe) if pe < 1 else np.nan
        return (disc / either if either else np.nan), kappa, int(either), int(disc)
    d, k, n_either, n_disc = stats(f)
    countries = f.country.unique()
    rng = np.random.default_rng(seed)
    bd, bk = [], []
    groups = {c: g for c, g in f.groupby("country")}
    for _ in range(B):
        s = pd.concat([groups[c] for c in rng.choice(countries, len(countries), replace=True)])
        x = stats(s); bd.append(x[0]); bk.append(x[1])
    return dict(discordance=d, discordance_lo=np.nanpercentile(bd, 2.5), discordance_hi=np.nanpercentile(bd, 97.5),
                kappa=k, kappa_lo=np.nanpercentile(bk, 2.5), kappa_hi=np.nanpercentile(bk, 97.5),
                n_country_years=len(f), n_flagged_either=n_either, n_discordant=n_disc,
                n_cov_only=int((f.cov_flag & ~f.res_flag).sum()), n_res_only=int((~f.cov_flag & f.res_flag).sum()))


# ------------------------------------------------------------------ forecasting test

def forecast_test(t, obs, sel, internal, external):
    allc = internal + external
    panel = component_panel(t, allc, MAXY)
    series = {r: ev.l_series(obs, r) for r in FREGS}
    out = {}
    for setname, cs in (("internal", internal), ("external", external)):
        cl = {r: ev.cases(series[r], cs, TEST_ORIGINS, (1, 2, 3), MAXY) for r in FREGS}
        # fit-time data restriction: every model only uses year <= origin (enforced inside model code)
        frames = []
        for m in ["B1", "B2", "B3", "B4", "B5"]:
            frames.append(ev.run_direct(m, series, cl, internal, sel.get(m, {})))
        frames.append(ev.run_gbm(series, cl, internal, ev.comp_obs_table(panel), sel["B6"]))
        frames.append(ev.run_P("P", PConfig(**sel["P"]), panel, series, cl, internal))
        for name in ["P_nopool", "P_fullpool", "P_nodamp", "P_nomeas", "P_direct", "P_hist2012"]:
            frames.append(ev.run_P(name, PConfig(**sel[name]), panel, series, cl, internal))
        df = pd.concat(frames)
        df["set"] = setname
        out[setname] = df
    return pd.concat(out.values())


def cluster_boot_diff(df, a, b, reg="R1", B=2000, seed=SEED):
    x = df[(df.regimen == reg) & (df.model == a)].set_index(["country", "origin", "h"]).crps
    y = df[(df.regimen == reg) & (df.model == b)].set_index(["country", "origin", "h"]).crps
    d = (x - y.reindex(x.index)).dropna().reset_index()
    groups = {c: g.crps.values for c, g in d.groupby("country")}
    cs = list(groups)
    rng = np.random.default_rng(seed)
    bs = []
    for _ in range(B):
        s = rng.choice(cs, len(cs), replace=True)
        bs.append(np.concatenate([groups[c] for c in s]).mean())
    bs = np.array(bs)
    p = 2 * min((bs <= 0).mean(), (bs >= 0).mean())
    return dict(diff=d.crps.mean(), lo=np.percentile(bs, 2.5), hi=np.percentile(bs, 97.5), p=max(p, 1 / B), n=len(d),
                n_countries=len(cs))


def holm(ps):
    order = np.argsort(ps); m = len(ps); adj = np.empty(m); run = 0
    for i, k in enumerate(order):
        run = max(run, (m - i) * ps[k]); adj[k] = min(1.0, run)
    return adj


def early_warning(fc_samples_df, thr=0.90):
    d = fc_samples_df.copy()
    d["event"] = (d.y < thr).astype(int)
    out = dict(n=len(d), n_events=int(d.event.sum()))
    p = d.p_event.clip(1e-4, 1 - 1e-4)
    out["brier"] = float(np.mean((d.p_event - d.event) ** 2))
    if out["n_events"] >= 10 and (len(d) - out["n_events"]) >= 10:
        from sklearn.metrics import roc_auc_score
        import statsmodels.api as sm
        out["auroc"] = float(roc_auc_score(d.event, d.p_event))
        X = sm.add_constant(np.log(p / (1 - p)))
        m = sm.GLM(d.event, X, family=sm.families.Binomial()).fit()
        out["cal_intercept"], out["cal_slope"] = float(m.params.iloc[0]), float(m.params.iloc[1])
    else:
        out["auroc"] = "not estimable (<10 events or non-events)"
    nb = {}
    for pt in (0.1, 0.2, 0.3, 0.4, 0.5):
        pred = d.p_event >= pt
        tp = (pred & (d.event == 1)).sum(); fp = (pred & (d.event == 0)).sum(); n = len(d)
        nb[str(pt)] = dict(model=float(tp / n - fp / n * pt / (1 - pt)),
                           treat_all=float(d.event.mean() - (1 - d.event.mean()) * pt / (1 - pt)), treat_none=0.0)
    out["net_benefit"] = nb
    return out


def release_run(reason, rehearsal=False):
    """rehearsal=True: dry run on development data only (internal countries, years <= 2022,
    pseudo-test origins 2019-2021, last 4 internal countries as pseudo-external). Never reads
    external countries or years > 2022. Output to results/rehearsal/."""
    global OUT, MAXY, TEST_ORIGINS, W2
    t0 = time.time()
    t = load_tidy()
    internal = (ROOT / "data/splits/internal_countries.txt").read_text().split()
    if rehearsal:
        OUT, MAXY, TEST_ORIGINS, W2 = ROOT / "results" / "rehearsal", 2022, [2019, 2020, 2021], (2020, 2022)
        t = t[t.country.isin(internal) & (t.year <= 2022)]
        internal, external = internal[:-4], internal[-4:]
    else:
        external = (ROOT / "data/splits/external_countries.txt").read_text().split()
    OUT.mkdir(parents=True, exist_ok=True)
    sel = json.loads((ROOT / "results/dev_selected_configs.json").read_text())
    stats, metrics = {"reason": reason}, {}

    # A1
    store, inc = all_draws(t)
    obs = summarise(store, inc)
    obs.to_csv(OUT / "A1_coverage_country_year.csv", index=False)
    eu = obs.groupby(["regimen", "year"]).agg(median_L=("L", "median"), median_U=("U", "median"),
                                               q1_L=("L", lambda s: s.quantile(.25)), q3_L=("L", lambda s: s.quantile(.75)),
                                               median_width=("width", "median"), n_countries=("country", "nunique")).reset_index()
    eu.to_csv(OUT / "A1_eu_median_by_year.csv", index=False)
    wid = obs.groupby("regimen").width.agg(["median", "max", lambda s: (s > 0.10).mean()]).reset_index()
    wid.columns = ["regimen", "median_width", "max_width", "share_width_gt_10pp"]
    wid.to_csv(OUT / "A1_bounds_width.csv", index=False)
    inc.reset_index().to_csv(OUT / "inclusion.csv", index=False)

    # A2, A3
    ch = change(store); ch.to_csv(OUT / "A2_change_2012_14_vs_2023_25.csv", index=False)
    qw = point_q_w(t)
    kg = kitagawa(qw, sorted(obs.country.unique())); kg.to_csv(OUT / "A3_decomposition_R1.csv", index=False)

    # A4 (+ secondary thresholds and R3)
    a4 = {}
    for name, kw in {"primary_R1_cov90_ECO10": dict(), "R1_cov90_ECO20": dict(thr_res=0.20),
                     "R1_cov90_ECOorKPN10": dict(rule="ECOorKPN"), "R1_cov80_ECO10": dict(thr_cov=0.80),
                     "R1_cov95_ECO10": dict(thr_cov=0.95), "R3_cov90_KPNcarb10": dict(reg="R3")}.items():
        f = flags(obs, t, **kw)
        f.to_csv(OUT / f"A4_flags_{name}.csv", index=False)
        a4[name] = agreement(f)
    stats["A4"] = a4
    h1 = a4["primary_R1_cov90_ECO10"]
    stats["H1"] = dict(discordance=h1["discordance"], ci=[h1["discordance_lo"], h1["discordance_hi"]],
                       supported=bool(h1["discordance"] >= 0.20),
                       failed=bool(h1["discordance"] < 0.20 and h1["discordance_hi"] < 0.20))

    # S1-S8 sensitivity
    sens = []
    avg_counts = {}
    cnt = pathogen_counts(t)
    for c in obs.country.unique():
        cc = cnt.loc[c]
        cc = cc[(cc.index >= 2012)]
        avg_counts[c] = cc.mean().to_dict()
    variants = {"S1_I_as_R": dict(opt=Options(i_as_resistant=True)), "S2_ACI_3GC_unknown": dict(opt=Options(aci_3gc_unknown=True)),
                "S3_EFA_carb": dict(opt=Options(efa_carb_if_amp_s=True)), "S4_SAU_van099": dict(opt=Options(sau_van=0.99)),
                "S5_fixed_mix": dict(opt=Options(), fixed=avg_counts), "S8_independence": dict(opt=Options(independence=True))}
    for name, kw in variants.items():
        st, _ = all_draws(t, kw["opt"], REGS, fixed=kw.get("fixed"))
        o2 = summarise(st, inc)
        o2.to_csv(OUT / f"S_{name}.csv", index=False)
        m = obs.merge(o2, on=["country", "year", "regimen"], suffixes=("", "_s"))
        for r, g in m.groupby("regimen"):
            sens.append(dict(variant=name, regimen=r, median_diff_L_pp=float(((g.L_s - g.L) * 100).median()),
                             max_abs_diff_L_pp=float(((g.L_s - g.L) * 100).abs().max()),
                             share_outside_bounds=float(((g.L_s < g.L - 1e-9) | (g.L_s > g.U + 1e-9)).mean()) if name == "S8_independence" else np.nan))
        f = flags(o2, t)
        sens.append(dict(variant=name, regimen="A4_discordance", median_diff_L_pp=agreement(f, B=500)["discordance"]))
    for name, mask in {"S6_complete_mix": ~obs.incomplete_mix, "S7_ge100_isolates": obs.total_isolates >= 100}.items():
        f = flags(obs[mask], t)
        sens.append(dict(variant=name, regimen="A4_discordance", median_diff_L_pp=agreement(f, B=500)["discordance"]))
    pd.DataFrame(sens).to_csv(OUT / "S_summary.csv", index=False)

    # subgroups
    obs.groupby(["regimen", "region"]).L.describe().reset_index().to_csv(OUT / "subgroup_region.csv", index=False)

    # A5 forecasting test
    fobs = obs[obs.regimen.isin(FREGS)]
    fc = forecast_test(t, fobs, sel, internal, external)
    fc.to_csv(OUT / "A5_forecast_cases.csv", index=False)
    if not rehearsal:
        fc.to_csv(ROOT / "results" / "raw_results.csv", index=False)
    summ = fc.groupby(["set", "regimen", "model"]).agg(n=("crps", "size"), crps=("crps", "mean"), mae=("ae", "mean"),
                                                        cov80=("cov80", "mean"), cov95=("cov95", "mean"),
                                                        width95=("width95", "mean")).reset_index()
    summ.to_csv(OUT / "A5_forecast_summary.csv", index=False)
    byh = fc.groupby(["set", "regimen", "model", "h"]).crps.mean().reset_index()
    byh.to_csv(OUT / "A5_forecast_by_horizon.csv", index=False)
    comps = {}
    for setname in ("internal", "external"):
        d = fc[fc.set == setname]
        res = {b: cluster_boot_diff(d, "P", b) for b in ["B1", "B2", "B3", "B4", "B5", "B6"]}
        adj = holm(np.array([res[b]["p"] for b in res]))
        for (b, r), a in zip(res.items(), adj):
            r["p_holm"] = float(a)
        comps[setname] = res
        comps[setname + "_ablations"] = {a: cluster_boot_diff(d, a, "P") for a in
                                         ["P_nopool", "P_fullpool", "P_nodamp", "P_nomeas", "P_direct", "P_hist2012"]}
    stats["A5"] = comps
    dev = pd.read_csv(ROOT / "results/dev_summary.csv")
    best_base = dev[(dev.regimen == "R1") & dev.model.isin(["B1", "B2", "B3", "B4", "B5", "B6"])].sort_values("crps").iloc[0].model
    ci = comps["internal"][best_base]; ce = comps["external"][best_base]
    stats["RQ4_success"] = dict(best_dev_baseline=best_base, internal=ci, external=ce,
                                success=bool(ci["diff"] < 0 and ci["p_holm"] < 0.05 and ce["lo"] <= 0))

    # A6 early warning (needs samples): recompute P predictive event probabilities on test cases
    from amrproj.forecast import ComponentForecaster
    panel = component_panel(t, internal + external, MAXY)
    series = ev.l_series(fobs, "R1")
    ew_rows = []
    for setname, cs in (("internal", internal), ("external", external)):
        for (c, T, h) in ev.cases(series, cs, TEST_ORIGINS, (1, 2, 3), MAXY):
            f = ComponentForecaster(PConfig(**sel["P"]), ev.N_SAMP, 0).fit(panel, internal, T)
            smp = f.predict(panel, c, T, h, ("R1",))["R1"]
            ew_rows.append(dict(set=setname, country=c, origin=T, h=h, y=series[c][T + h], p_event=float((smp < 0.90).mean()),
                                p_event95=float((smp < 0.95).mean())))
    ew = pd.DataFrame(ew_rows); ew.to_csv(OUT / "A6_early_warning_cases.csv", index=False)
    stats["A6"] = {s: early_warning(ew[ew.set == s]) for s in ("internal", "external")}
    ew95 = ew.assign(p_event=ew.p_event95)
    stats["A6_thr95"] = {s: early_warning(ew95[ew95.set == s], 0.95) for s in ("internal", "external")}

    metrics = dict(n_country_years_included=int(inc.included.sum()), n_countries=int(obs.country.nunique()),
                   forecast_summary=summ.to_dict(orient="records"), bounds_width=wid.to_dict(orient="records"),
                   runtime_s=time.time() - t0)
    base = OUT if rehearsal else ROOT / "results"
    (base / "metrics.json").write_text(json.dumps(metrics, indent=2, default=float))
    (base / "statistics.json").write_text(json.dumps(stats, indent=2, default=float))
    print(json.dumps({"H1": stats["H1"], "RQ4": stats["RQ4_success"]["success"], "runtime_s": time.time() - t0},
                     default=float, indent=1))
