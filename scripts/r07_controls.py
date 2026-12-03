"""R07 reviewer control analyses (not part of the repository). Run from repo root."""
import json, sys, itertools
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "src")); sys.path.insert(0, str(ROOT))
import release as R
import amrproj.estimand as E
from amrproj.data import load_tidy, pathogen_counts, inclusion
from amrproj.estimand import Options, PATHOGENS
OUT = Path(__file__).parent
R.ND = 1000
t = load_tidy(); inc = inclusion(t); cnt = pathogen_counts(t); incl = set(inc[inc.included].index)
res = {}

# ---------------- A. change windows (R1 all-pathogen and R1 spectrum) ----------------
store, _ = R.all_draws(t, Options(), ["R1", "R2", "R3"])
E_SPEC0 = dict(E.SPECTRUM)
stores = {"all": store}
stores["spec"], _ = R.all_draws(t, Options(spectrum=True), ["R1", "R2", "R3", "R4", "R5"])
WINS = {"12-14v23-25 (paper)": ((2012, 2014), (2023, 2025)), "12-15v22-25": ((2012, 2015), (2022, 2025)),
        "12-14v17-19 (pre-COVID)": ((2012, 2014), (2017, 2019)), "15-17v23-25": ((2015, 2017), (2023, 2025)),
        "12-13v24-25": ((2012, 2013), (2024, 2025))}
A = {}
for nm, (w1, w2) in WINS.items():
    for sname, st in stores.items():
        ch = R.change(st, ["R1", "R3"], w1, w2)
        for r, g in ch.groupby("regimen"):
            A[f"{nm}|{sname}|{r}"] = dict(n=len(g), fell=int((g.diff_hi < 0).sum()), rose=int((g.diff_lo > 0).sum()),
                                         median_pp=round(float(g.diff_pp.median()), 2))
res["A_change_windows"] = A

# ---------------- B. Kitagawa decomposition under alternative windows / rules ----------------
rng = np.random.default_rng(7); ND = 500
def qw(c, y, spn_hi=False, spec=None, sau_zero=False):
    g = t[(t.country == c) & (t.year == y)]
    r = {(a.pathogen, a.group): rng.beta(a.R + .5, a.N - a.R + .5, ND) for a in g.itertuples()}
    n = cnt.loc[(c, y)].copy()
    if spec is not None:
        n[[k for k in PATHOGENS if k not in spec]] = 0
    pres = [k for k in PATHOGENS if n[k] > 0]
    w = np.zeros((ND, 8)); w[:, [PATHOGENS.index(k) for k in pres]] = rng.dirichlet([n[k] + .5 for k in pres], ND)
    one = lambda key: 1 - r[key] if key in r else np.full(ND, np.nan)
    spn = np.ones(ND) if spn_hi else one(("SPN", "PEN"))
    sau = np.zeros(ND) if sau_zero else one(("SAU", "MRSA"))
    q = np.column_stack([one(("ECO", "3GC")), one(("KPN", "3GC")), np.zeros(ND), np.zeros(ND), sau, spn, np.zeros(ND), np.zeros(ND)])
    q = np.where(w > 0, q, np.nan_to_num(q, nan=0.0)) if spec is not None else q
    return w, q
def decomp(w1, w2, **kw):
    rows = []
    for c in sorted({c for c, _ in incl}):
        y1 = [y for y in range(w1[0], w1[1] + 1) if (c, y) in incl]; y2 = [y for y in range(w2[0], w2[1] + 1) if (c, y) in incl]
        if len(y1) < 2 or len(y2) < 2:
            continue
        Aa = [qw(c, y, **kw) for y in y1]; Bb = [qw(c, y, **kw) for y in y2]
        wa = np.mean([a[0] for a in Aa], 0); qa = np.mean([a[1] for a in Aa], 0)
        wb = np.mean([b[0] for b in Bb], 0); qb = np.mean([b[1] for b in Bb], 0)
        if np.isnan(qa).any() or np.isnan(qb).any():
            continue
        mix = (((qa + qb) / 2) * (wb - wa)).sum(1) * 100; rs = (((wa + wb) / 2) * (qb - qa)).sum(1) * 100
        rows.append(dict(country=c, mix=np.median(mix), res=np.median(rs), mix_excl0=(np.percentile(mix, 2.5) > 0) | (np.percentile(mix, 97.5) < 0),
                         res_excl0=(np.percentile(rs, 2.5) > 0) | (np.percentile(rs, 97.5) < 0)))
    k = pd.DataFrame(rows)
    return dict(n=len(k), mix_larger=int((k.mix.abs() > k.res.abs()).sum()), mix_abs_med=round(float(k.mix.abs().median()), 2),
                res_abs_med=round(float(k.res.abs().median()), 2), mix_ui_excl0=int(k.mix_excl0.sum()), res_ui_excl0=int(k.res_excl0.sum()))
B = {}
for nm, (w1, w2) in WINS.items():
    B[f"{nm}|primary"] = decomp(w1, w2)
P = WINS["12-14v23-25 (paper)"]
B["paper windows|SPN q=1 (upper end of interval)"] = decomp(*P, spn_hi=True)
B["paper windows|MSSA not covered by 3GC"] = decomp(*P, sau_zero=True)
B["paper windows|R1 spectrum (ECO,KPN,SAU,SPN) weights"] = decomp(*P, spec={"ECO", "KPN", "SAU", "SPN"})
B["pre-COVID|R1 spectrum weights"] = decomp(*WINS["12-14v17-19 (pre-COVID)"], spec={"ECO", "KPN", "SAU", "SPN"})
B["paper windows|Gram-negative ECO+KPN only"] = decomp(*P, spec={"ECO", "KPN"})
res["B_decomposition"] = B

# ---------------- C. spectrum alternatives x thresholds for rule agreement and 2025 decisions ----------------
SPECS = {"paper {ECO,KPN,SAU,SPN}": {"ECO", "KPN", "SAU", "SPN"}, "{ECO,KPN,SAU}": {"ECO", "KPN", "SAU"},
         "{ECO,KPN} (GN only)": {"ECO", "KPN"}, "{ECO,KPN,SAU,SPN,PAE,ACI}": {"ECO", "KPN", "SAU", "SPN", "PAE", "ACI"}}
C = {}
for sn, sp in SPECS.items():
    E.SPECTRUM["R1"] = sp
    st, inc2 = R.all_draws(t, Options(spectrum=True), ["R1"])
    obs = R.summarise(st, inc2)
    for thr in (0.85, 0.90, 0.95):
        f = R.flags(obs, t, thr_cov=thr)
        a = R.agreement(f, B=300)
        y25 = obs[obs.year == 2025]
        C[f"{sn}|{int(thr*100)}%"] = dict(share_below=round(float((obs.L < thr).mean()), 3), kappa=round(a["kappa"], 2),
                                         kappa_ci=[round(a["kappa_lo"], 2), round(a["kappa_hi"], 2)],
                                         discordance=round(a["discordance"], 3), cov_only=a["n_cov_only"], res_only=a["n_res_only"],
                                         n2025_ge_thr=int((y25.L >= thr).sum()), n2025=len(y25))
E.SPECTRUM.update(E_SPEC0)
res["C_spectrum_threshold"] = C
# common-denominator regimen comparison 2025: all regimens on the same 6-pathogen (GN6) or 8-pathogen base
C2 = {}
for nm, sp in {"own spectra (paper)": None, "common GN6": E._GN6, "common all-8": set(PATHOGENS)}.items():
    if sp is not None:
        for r in ["R1", "R2", "R3", "R4", "R5"]:
            E.SPECTRUM[r] = sp
    st, inc2 = R.all_draws(t, Options(spectrum=True), ["R1", "R2", "R3", "R4", "R5"], years=(2025, 2025))
    o = R.summarise(st, inc2).pivot(index="country", columns="regimen", values="L")
    for thr in (0.85, 0.90, 0.95):
        C2[f"{nm}|{int(thr*100)}%"] = dict(n=len(o), **{f"{r}_ge": int((o[r] >= thr).sum()) for r in o.columns},
                                          only_R5=int((~(o[["R1", "R2", "R3", "R4"]] >= thr).any(axis=1)).sum()))
    E.SPECTRUM.update(E_SPEC0)
res["C2_2025_regimen_counts"] = C2

# ---------------- D. independence vs bounds: large-count country-years and conservative m ----------------
base = pd.read_csv(ROOT / "results/release/A1_coverage_country_year.csv")
s8 = pd.read_csv(ROOT / "results/release/S_S8_independence.csv")
m = base[base.regimen == "R2"].merge(s8[s8.regimen == "R2"][["country", "year", "L"]], on=["country", "year"], suffixes=("", "_ind"))
nn = t[(t.group == "3GC") & t.pathogen.isin(["ECO", "KPN"])].pivot_table(index=["country", "year"], columns="pathogen", values="N").reset_index()
m = m.merge(nn, on=["country", "year"], how="left")
D = {}
def dsum(x):
    e = (x.L_ind - x.U) * 100
    return dict(n=len(x), above_U=round(float((x.L_ind > x.U).mean()), 3), above_U975=round(float((x.L_ind > x.U_hi).mean()), 3),
                median_excess_pp=round(float(e[e > 0].median()), 2) if (e > 0).any() else None)
D["all"] = dsum(m)
for thrE, thrK in ((1000, 300), (3000, 1000), (5000, 1500)):
    D[f"ECO N>={thrE} & KPN N>={thrK}"] = dsum(m[(m.ECO >= thrE) & (m.KPN >= thrK)])
D["top tertile total isolates"] = dsum(m[m.total_isolates >= m.total_isolates.quantile(2 / 3)])
D["bottom tertile total isolates"] = dsum(m[m.total_isolates < m.total_isolates.quantile(1 / 3)])
# conservative m: combined R over the largest of the three denominators, recompute R2 bounds
rows = []
for (c, y), cell in t[t.year.between(2012, 2025)].groupby(["country", "year"]):
    if (c, y) not in incl:
        continue
    cell = cell.copy()
    for p in ("ECO", "KPN"):
        sel = cell.pathogen == p
        Ns = cell[sel & cell.group.isin(["3GC", "AG", "COMB"])].N
        if (sel & (cell.group == "COMB")).any():
            cell.loc[sel & (cell.group == "COMB"), "N"] = Ns.max()
    rr, _, _ = E.coverage_draws(cell, cnt.loc[(c, y)].to_dict(), np.random.default_rng([3, y]), 1000, None, ("R2",))
    rows.append(dict(country=c, year=y, U_cons=np.median(rr["R2"][1]), U_cons_hi=np.percentile(rr["R2"][1], 97.5)))
mc = m.merge(pd.DataFrame(rows), on=["country", "year"])
D["conservative m (coverage level)"] = dict(above_U=round(float((mc.L_ind > mc.U_cons).mean()), 3),
                                            above_U975=round(float((mc.L_ind > mc.U_cons_hi).mean()), 3),
                                            median_excess_pp=round(float(((mc.L_ind - mc.U_cons) * 100)[mc.L_ind > mc.U_cons].median()), 2))
dep = pd.read_csv(ROOT / "results/revision2/U5_dependence_ratio.csv").merge(
    t[t.group == "3GC"][["country", "year", "pathogen", "N"]], on=["country", "year", "pathogen"])
D["dependence ratio by N tertile"] = {f"{p}|{lab}": dict(median=round(float(g.ratio.median()), 2), lo_gt1=round(float((g.lo > 1).mean()), 3), n=len(g))
                                      for p, gp in dep.groupby("pathogen") for lab, g in gp.groupby(pd.qcut(gp.N, 3, labels=["small", "mid", "large"]), observed=True)}
dep["period"] = np.where(dep.year <= 2018, "2012-18", "2019-25")
D["dependence ratio by period"] = {f"{p}|{per}": round(float(g.ratio.median()), 2) for (p, per), g in dep.groupby(["pathogen", "period"])}
res["D_independence"] = D

# ---------------- E. external-country draw (forecast test cases, R1) ----------------
fc = pd.read_csv(ROOT / "results/release/A5_forecast_cases.csv")
f1 = fc[(fc.regimen == "R1") & fc.model.isin(["P", "B1", "B5"])].pivot_table(index=["country", "origin", "h"], columns="model", values="crps").reset_index()
pc = f1.groupby("country")[["P", "B1", "B5"]].mean()
pc["dA"] = pc.P - pc.B5; pc["dB"] = pc.P - pc.B1
cs = list(pc.index); vals = []
for comb in itertools.combinations(range(len(cs)), 6):
    vals.append((pc.dA.values[list(comb)].mean(), pc.dB.values[list(comb)].mean()))
v = np.array(vals)
ext = ["BE", "DE", "ES", "FI", "IS", "IT"]
res["E_external_draw"] = dict(n_countries=len(cs), n_subsets=len(v), actual_P_minus_ARIMA=round(float(pc.loc[ext].dA.mean()), 3),
                              actual_P_minus_persist=round(float(pc.loc[ext].dB.mean()), 3),
                              share_subsets_P_worse_than_ARIMA=round(float((v[:, 0] > 0).mean()), 3),
                              share_subsets_P_worse_than_persist=round(float((v[:, 1] > 0).mean()), 3),
                              pct_rank_actual_vs_ARIMA=round(float((v[:, 0] < pc.loc[ext].dA.mean()).mean()), 3),
                              countries_P_worse_than_ARIMA=int((pc.dA > 0).sum()), countries_P_worse_than_persist=int((pc.dB > 0).sum()))

# ---------------- F. DRIAMS: bounds vs truth from published replicates ----------------
dr = pd.read_csv(ROOT / "results/revision2/U1_driams_replicates.csv")
dr["q_true"] = 1 - dr.J; dr["q_ind"] = 1 - dr.a * dr.b
dr["q_lo"] = 1 - np.minimum(dr.a, dr.b); dr["q_hi"] = 1 - np.minimum(np.maximum(np.maximum(0, dr.a + dr.b - 1), dr.m), np.minimum(dr.a, dr.b))
F = {}
for sp, g in dr.groupby("species"):
    F[sp] = dict(n_rep=len(g), err_L=round(float(((g.q_true - g.q_lo).abs() * 100).mean()), 2), err_U=round(float(((g.q_hi - g.q_true).abs() * 100).mean()), 2),
                 err_mid=round(float(((g.q_lo + g.q_hi) / 2 - g.q_true).abs().mean() * 100), 2), err_ind=round(float((g.q_ind - g.q_true).abs().mean() * 100), 2),
                 share_true_eq_U=round(float((abs(g.q_hi - g.q_true) < 1e-9).mean()), 3), share_m_eq_J=round(float((abs(g.m - g.J) < 1e-9).mean()), 3),
                 width_tight_med=round(float(g.width_tight.median()), 2), sd_a=round(float(g.a.std()), 4))
res["F_driams"] = F
(OUT / "controls.json").write_text(json.dumps(res, indent=1, default=float))
print(json.dumps(res, indent=1, default=float))
