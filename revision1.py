"""Revision 1 (review rounds R00-R03): descriptive corrections and pre-registered items not yet reported.
No locked-test forecasting is run here (descriptive analyses use all years by design).
Outputs: results/revision1/*.csv and results/revision1/statistics.json"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT / "src"))
import release as R  # noqa: E402
from amrproj.data import load_tidy, pathogen_counts, inclusion  # noqa: E402
from amrproj.estimand import Options, PATHOGENS  # noqa: E402

OUT = ROOT / "results" / "revision1"; OUT.mkdir(parents=True, exist_ok=True)
t = load_tidy(); inc = inclusion(t); cnt = pathogen_counts(t)
base = pd.read_csv(ROOT / "results/release/A1_coverage_country_year.csv")
st = {}

# ---- R03-1: Kitagawa on included country-years only, with Monte Carlo UIs
incl = set(inc[inc.included].index)
rng = np.random.default_rng(20261201)
ND = 4000


def qw_draws(c, y):
    rng = np.random.default_rng([20261201, sum((i + 1) * ord(ch) for i, ch in enumerate(c)) % 100003, y])  # R04-17 per-cy seed
    g = t[(t.country == c) & (t.year == y)]
    r = {(a.pathogen, a.group): rng.beta(a.R + .5, a.N - a.R + .5, ND) for a in g.itertuples()}
    n = cnt.loc[(c, y)]; pres = [k for k in PATHOGENS if n[k] > 0]
    w = np.zeros((ND, len(PATHOGENS))); w[:, [PATHOGENS.index(k) for k in pres]] = rng.dirichlet([n[k] + .5 for k in pres], ND)
    one = lambda key: 1 - r[key] if key in r else np.full(ND, np.nan)  # noqa: E731
    q = np.column_stack([one(("ECO", "3GC")), one(("KPN", "3GC")), np.zeros(ND), np.zeros(ND), one(("SAU", "MRSA")),
                         one(("SPN", "PEN")), np.zeros(ND), np.zeros(ND)])
    return w, q


rows = []
for c in sorted({c for c, _ in incl}):
    y1 = [y for y in range(2012, 2015) if (c, y) in incl]; y2 = [y for y in range(2023, 2026) if (c, y) in incl]
    if len(y1) < 2 or len(y2) < 2:
        continue
    A = [qw_draws(c, y) for y in y1]; B = [qw_draws(c, y) for y in y2]
    wa = np.mean([a[0] for a in A], axis=0); qa = np.mean([a[1] for a in A], axis=0)
    wb = np.mean([b[0] for b in B], axis=0); qb = np.mean([b[1] for b in B], axis=0)
    if np.isnan(qa).any() or np.isnan(qb).any():
        continue
    mix = (((qa + qb) / 2) * (wb - wa)).sum(axis=1) * 100; res = (((wa + wb) / 2) * (qb - qa)).sum(axis=1) * 100
    rows.append(dict(country=c, total_pp=np.median(mix + res), mix_pp=np.median(mix), mix_lo=np.percentile(mix, 2.5),
                     mix_hi=np.percentile(mix, 97.5), resistance_pp=np.median(res), res_lo=np.percentile(res, 2.5),
                     res_hi=np.percentile(res, 97.5), years_early=len(y1), years_late=len(y2)))
kg = pd.DataFrame(rows); kg.to_csv(OUT / "A3_decomposition_R1_corrected.csv", index=False)
old = pd.read_csv(ROOT / "results/release/A3_decomposition_R1.csv").set_index("country")
st["A3_corrected"] = dict(n=len(kg), mix_dominant=int((kg.mix_pp.abs() > kg.resistance_pp.abs()).sum()),
                          mix_abs_median=float(kg.mix_pp.abs().median()), res_abs_median=float(kg.resistance_pp.abs().median()),
                          mix_ui_excl0=int(((kg.mix_lo > 0) | (kg.mix_hi < 0)).sum()),
                          res_ui_excl0=int(((kg.res_lo > 0) | (kg.res_hi < 0)).sum()),
                          countries_missing_vs_v1=sorted(set(old.index) ^ set(kg.country)),
                          max_abs_change_vs_v1=float((kg.set_index("country").mix_pp - old.mix_pp).abs().max()))

# ---- R03-2: independence excess over the upper bound
s8 = pd.read_csv(ROOT / "results/release/S_S8_independence.csv")
m = base[base.regimen == "R2"].merge(s8[s8.regimen == "R2"][["country", "year", "L"]], on=["country", "year"], suffixes=("", "_ind"))
exc = (m.L_ind - m.U) * 100
st["S8_corrected"] = dict(n=len(m), share_above_U_median=float((m.L_ind > m.U).mean()),
                          share_above_U975=float((m.L_ind > m.U_hi).mean()),
                          excess_over_U_median_pp=float(exc[exc > 0].median()), excess_over_U_max_pp=float(exc.max()),
                          independence_minus_L_median_pp=float(((m.L_ind - m.L) * 100).median()))
# empty identified sets: point estimate of combined indicator above min(a, b)
emp = []
for (c, y), g in t[t.pathogen.isin(["ECO", "KPN"])].groupby(["country", "year"]):
    if (c, y) not in incl:
        continue
    for p in ("ECO", "KPN"):
        d = {a.group: (a.R + .5) / (a.N + 1) for a in g[g.pathogen == p].itertuples()}
        if {"3GC", "AG", "COMB"} <= set(d):
            emp.append(d["COMB"] > min(d["3GC"], d["AG"]))
st["empty_identified_sets_point"] = dict(n_cells=len(emp), n_empty=int(sum(emp)))
# R03-13 conservative tightening: combined count over the larger denominator
cons = []
for (c, y), g in t[t.pathogen.isin(["ECO", "KPN"])].groupby(["country", "year"]):
    if (c, y) not in incl:
        continue
    for p in ("ECO", "KPN"):
        d = {a.group: a for a in g[g.pathogen == p].itertuples()}
        if {"3GC", "AG", "COMB"} <= set(d):
            a3, ag, cm = d["3GC"], d["AG"], d["COMB"]
            m_cons = cm.R / max(a3.N, ag.N, cm.N)
            cons.append(dict(pathogen=p, indep_joint=(a3.R / a3.N) * (ag.R / ag.N), m_cons=m_cons, ratio_N=cm.N / min(a3.N, ag.N)))
cons = pd.DataFrame(cons)
st["combined_conservative"] = {p: dict(share_m_cons_gt_indep=float((g.m_cons > g.indep_joint).mean()),
                                       median_N_ratio=float(g.ratio_N.median())) for p, g in cons.groupby("pathogen")}

# ---- R03-3: overdispersion-inflated UIs for A2 (dispersion from year-to-year residuals around a local linear fit)
disp = []
for (c, p, g), d in t[t.group.isin(["3GC", "MRSA", "PEN"]) & t.year.between(2012, 2025)].groupby(["country", "pathogen", "group"]):
    d = d.sort_values("year")
    if len(d) < 6:
        continue
    phat = d.R / d.N; x = d.year.values
    fit = np.polyval(np.polyfit(x, phat, 2), x)
    var_b = np.clip(fit * (1 - fit), 1e-6, None) / d.N
    disp.append(np.sum((phat - fit) ** 2 / var_b) / (len(d) - 3))  # R04-10: df-corrected (quadratic fit, 3 parameters)
phi = float(np.median(disp))
ch = pd.read_csv(ROOT / "results/release/A2_change_2012_14_vs_2023_25.csv")
c1 = ch[ch.regimen == "R1"].copy()
half = (c1.diff_hi - c1.diff_lo) / 2 * np.sqrt(max(phi, 1))
c1["lo_inf"], c1["hi_inf"] = c1.diff_pp - half, c1.diff_pp + half
c1.to_csv(OUT / "A2_R1_overdispersion.csv", index=False)
st["A2_overdispersion"] = dict(phi_median=phi, ci_multiplier=float(np.sqrt(max(phi, 1))), n=len(c1), decline=int((c1.hi_inf < 0).sum()), rise=int((c1.lo_inf > 0).sum()))
st["A2_all_regimens"] = {r: dict(n=len(g), decline=int((g.diff_hi < 0).sum()), rise=int((g.diff_lo > 0).sum()),
                                 median=float(g.diff_pp.median())) for r, g in ch.groupby("regimen")}

# ---- R01-6: S1 (corrected) effect by period
s1 = pd.read_csv(ROOT / "results/release2/S1_corrected.csv")
mm = base.merge(s1, on=["country", "year", "regimen"], suffixes=("", "_s"))
mm["diff"] = (mm.L_s - mm.L) * 100
st["S1_by_period"] = {r: {per: float(g[g.year.between(*yy)]["diff"].median()) for per, yy in
                          {"2012_2019": (2012, 2019), "2020_2025": (2020, 2025)}.items()} for r, g in mm.groupby("regimen")}
pi = t[(t.pathogen == "PAE") & (t.group == "CARB") & t.I.notna()].groupby("year").apply(lambda g: g.I.sum() / g.N.sum())
st["PAE_carb_I_share"] = {str(k): float(v) for k, v in pi.items()}

# ---- R01-3: S9 aminoglycoside not adequate alone for P. aeruginosa / Acinetobacter in R2
store9, _ = R.all_draws(t, Options(), ["R2"])
# recompute by removing PAE/ACI aminoglycoside coverage: L_s9 = L - w_PAE*q_AG_PAE - w_ACI*q_AG_ACI (point estimates)
rows = []
for (c, y) in store9:
    n = cnt.loc[(c, y)]; g = t[(t.country == c) & (t.year == y)]
    d = {(a.pathogen, a.group): (a.R + .5) / (a.N + 1) for a in g.itertuples()}
    tot = n.sum()
    loss = sum(n[p] / tot * (1 - d[(p, "AG")]) for p in ("PAE", "ACI") if (p, "AG") in d)
    rows.append(dict(country=c, year=y, L_loss_pp=loss * 100))
s9 = pd.DataFrame(rows)
st["S9_AG_not_alone"] = dict(median_loss_pp=float(s9.L_loss_pp.median()), max_loss_pp=float(s9.L_loss_pp.max()))

# ---- R03-6: pre-registered items not yet reported
st["missing_cells"] = int(sum(1 for (c, y) in incl for p, gs in
                              {"ECO": ["3GC", "AG", "CARB"], "KPN": ["3GC", "AG", "CARB"], "PAE": ["AG", "CARB"],
                               "ACI": ["AG", "CARB"], "SAU": ["MRSA"], "SPN": ["PEN"], "EFA": ["VAN"], "EFM": ["VAN"]}.items()
                              for gname in gs if cnt.loc[(c, y)][p] > 0 and
                              t[(t.country == c) & (t.year == y) & (t.pathogen == p) & (t.group == gname)].empty))
size = base[base.regimen == "R1"].groupby("country").total_isolates.mean()
terc = pd.qcut(size, 3, labels=["small", "medium", "large"])
b1 = base[base.regimen == "R1"].assign(size_tertile=lambda d: d.country.map(terc))
st["subgroup_size_tertile_R1_median_L"] = {k: float(v) for k, v in b1.groupby("size_tertile", observed=True).L.median().items()}
st["subgroup_region_R1_median_L"] = {k: float(v) for k, v in b1.groupby("region").L.median().items()}
eu = pd.read_csv(ROOT / "results/release/A1_eu_median_by_year.csv")
st["A1_median_of_country_medians"] = {r: float(base[base.regimen == r].groupby("country").L.median().median()) for r in R.REGS}
st["A1_countries_per_year"] = {int(k): int(v) for k, v in eu[eu.regimen == "R1"].set_index("year").n_countries.items()}
# D2 threshold straddling (R03-4)
fl = pd.read_csv(ROOT / "results/release2/A4s_flags_R1s_cov90_ECO10.csv")
sp = pd.read_csv(ROOT / "results/release2/A1s_spectrum_coverage.csv")
import amrproj.estimand as E_
from amrproj.forecast import stable_id as sid_
disc = fl[fl.cov_flag ^ fl.res_flag]
lint = []
for c_, y_ in zip(disc.country, disc.year):  # R04-12: L's own sampling interval
    cell = t[(t.country == c_) & (t.year == y_)]
    r_, _, _ = E_.coverage_draws(cell, cnt.loc[(c_, y_)].to_dict(), np.random.default_rng([20261201, sid_(c_), y_]), 4000, E_.Options(spectrum=True), ("R1",))
    lint.append((np.percentile(r_["R1"][0], 2.5), np.percentile(r_["R1"][0], 97.5)))
disc = disc.assign(Llo=[a for a, b in lint], Lhi=[b for a, b in lint])
st["A4s_discordant_straddling_90"] = dict(n_discordant=len(disc), n_ui_straddles=int(((disc.Llo < .9) & (disc.Lhi >= .9)).sum()),
                                          n_countries=int(disc.country.nunique()))
(OUT / "statistics.json").write_text(json.dumps(st, indent=1, default=float))
print(json.dumps(st, indent=1, default=float)[:3500])
