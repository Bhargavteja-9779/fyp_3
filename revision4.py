"""Revision 4 (verifier round on R00-R03): additional pre-specified-in-response analyses.
Descriptive or re-scoring of already-generated test predictions only; NO new test-set forecasting.
Output: results/revision4/*.csv and statistics.json"""
import itertools, json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT / "src"))
import release as R  # noqa: E402
from amrproj.data import load_tidy, pathogen_counts, inclusion  # noqa: E402
from amrproj.estimand import Options, PATHOGENS  # noqa: E402
OUT = ROOT / "results" / "revision4"; OUT.mkdir(parents=True, exist_ok=True)
t = load_tidy(); inc = inclusion(t); cnt = pathogen_counts(t); incl = set(inc[inc.included].index)
base = pd.read_csv(ROOT / "results/release/A1_coverage_country_year.csv")
st = {}

# (1) R01-5 / R02-2: pathogen-level mix contributions, decomposition without S. pneumoniae, mix-resistance correlation
def pt(c, y):
    g = t[(t.country == c) & (t.year == y)]
    d = {(a.pathogen, a.group): (a.R + .5) / (a.N + 1) for a in g.itertuples()}
    n = cnt.loc[(c, y)]; w = n / n.sum()
    q = pd.Series({"ECO": 1 - d.get(("ECO", "3GC"), np.nan), "KPN": 1 - d.get(("KPN", "3GC"), np.nan), "PAE": 0, "ACI": 0,
                   "SAU": 1 - d.get(("SAU", "MRSA"), np.nan), "SPN": 1 - d.get(("SPN", "PEN"), np.nan), "EFA": 0, "EFM": 0})
    return w.reindex(PATHOGENS), q.reindex(PATHOGENS)
rows, rows_nospn = [], []
for c in sorted({c for c, _ in incl}):
    y1 = [y for y in range(2012, 2015) if (c, y) in incl]; y2 = [y for y in range(2023, 2026) if (c, y) in incl]
    if len(y1) < 2 or len(y2) < 2:
        continue
    A = [pt(c, y) for y in y1]; B = [pt(c, y) for y in y2]
    wa = sum(a[0] for a in A) / len(A); qa = sum(a[1] for a in A) / len(A)
    wb = sum(b[0] for b in B) / len(B); qb = sum(b[1] for b in B) / len(B)
    if qa.isna().any() or qb.isna().any():
        continue
    mixk = ((qa + qb) / 2) * (wb - wa) * 100
    rows.append(dict(country=c, **{f"mix_{k}": mixk[k] for k in PATHOGENS}, mix=mixk.sum(), res=(((wa + wb) / 2) * (qb - qa)).sum() * 100))
    keep = [k for k in PATHOGENS if k != "SPN"]
    wa2, wb2 = wa[keep] / wa[keep].sum(), wb[keep] / wb[keep].sum()
    rows_nospn.append(dict(country=c, mix=(((qa[keep] + qb[keep]) / 2) * (wb2 - wa2)).sum() * 100,
                           res=(((wa2 + wb2) / 2) * (qb[keep] - qa[keep])).sum() * 100))
pk = pd.DataFrame(rows); pk.to_csv(OUT / "mix_by_pathogen.csv", index=False)
ns = pd.DataFrame(rows_nospn); ns.to_csv(OUT / "decomposition_without_SPN.csv", index=False)
from scipy.stats import spearmanr
st["mix_by_pathogen_median_pp"] = {k: float(pk[f"mix_{k}"].median()) for k in PATHOGENS}
st["mix_largest_abs_pathogen_counts"] = pk[[f"mix_{k}" for k in PATHOGENS]].abs().idxmax(axis=1).str[4:].value_counts().to_dict()
st["no_SPN"] = dict(n=len(ns), mix_dominant=int((ns.mix.abs() > ns.res.abs()).sum()))
r = spearmanr(pk.mix, pk.res); st["mix_res_spearman"] = dict(rho=float(r.statistic), p=float(r.pvalue), n=len(pk))
st["EL_excluded_reason"] = "no S. pneumoniae results reported 2012-2014 (first year 2022), so q undefined in early window"

# (2) S10 aminoglycoside never adequate alone (R2 -> only 3GC counts): R2 - R1 = aminoglycoside-only contribution
w2 = base[base.regimen.isin(["R1", "R2"])].pivot_table(index=["country", "year"], columns="regimen", values="L")
st["S10_AG_only_contribution_pp"] = dict(median=float(((w2.R2 - w2.R1) * 100).median()), max=float(((w2.R2 - w2.R1) * 100).max()))

# (3) S11 pneumococcal lower limit 1-(R+I) ; S1 by pathogen
spn = t[(t.pathogen == "SPN") & (t.group == "PEN")].copy()
spn["drop_pp"] = np.where(spn.I.notna(), spn.I / spn.N, np.nan)
rows = []
for r_ in base[base.regimen.isin(["R1", "R3"])].itertuples():
    g = spn[(spn.country == r_.country) & (spn.year == r_.year)]
    n = cnt.loc[(r_.country, r_.year)]
    if len(g) and pd.notna(g.drop_pp.iloc[0]):
        rows.append(dict(regimen=r_.regimen, loss_pp=n["SPN"] / n.sum() * g.drop_pp.iloc[0] * 100))
s11 = pd.DataFrame(rows)
st["S11_SPN_RplusI"] = {g: dict(median=float(x.loss_pp.median()), max=float(x.loss_pp.max())) for g, x in s11.groupby("regimen")}
ib = t[t.I.notna() & t.group.isin(["3GC", "AG", "CARB"])].groupby(["pathogen", "group"]).apply(
    lambda g: pd.Series({"I_share_2012_2019": g[g.year <= 2019].I.sum() / g[g.year <= 2019].N.sum(),
                         "I_share_2020_2025": g[g.year >= 2020].I.sum() / g[g.year >= 2020].N.sum()}), include_groups=False)
ib.reset_index().to_csv(OUT / "S1_I_share_by_pathogen.csv", index=False)
st["S1_I_share_by_pathogen"] = {f"{p}|{g}": {k: float(v) for k, v in r_.items()} for (p, g), r_ in ib.iterrows()}
eag = t[(t.pathogen == "ECO") & (t.group == "AG") & t.I.notna()].groupby("year").apply(lambda g: g.I.sum() / g.N.sum(), include_groups=False)
st["ECO_AG_I_share"] = {int(k): float(v) for k, v in eag.items()}

# (4) S6 on L itself (exclude incomplete-mix country-years) and S7
for name, mask in {"S6": ~base.incomplete_mix, "S7": base.total_isolates >= 100}.items():
    st[f"{name}_median_L"] = {r_: float(base[mask & (base.regimen == r_)].L.median()) for r_ in ["R1", "R2", "R3", "R4", "R5"]}
st["primary_median_L_country_years"] = {r_: float(base[base.regimen == r_].L.median()) for r_ in ["R1", "R2", "R3", "R4", "R5"]}

# (5) S2 / S4 effects on U and on R4-R6 (Table 5 completeness)
ss = {}
for v in ["S_S2_ACI_3GC_unknown", "S_S4_SAU_van099"]:
    s = pd.read_csv(ROOT / f"results/release/{v}.csv").merge(base, on=["country", "year", "regimen"], suffixes=("_s", ""))
    ss[v] = {r_: dict(dL=float(((g.L_s - g.L) * 100).median()), dU=float(((g.U_s - g.U) * 100).median()),
                      dU_max=float(((g.U_s - g.U) * 100).abs().max())) for r_, g in s.groupby("regimen")}
st["S2_S4_L_and_U"] = ss

# (6) exact sign-flip test on external countries (6 clusters) for P vs ARIMA / persistence
fc = pd.read_csv(ROOT / "results/release/A5_forecast_cases.csv")
ext = fc[(fc.set == "external") & (fc.regimen == "R1")]
sf = {}
for b in ["B1", "B5"]:
    x = ext[ext.model == "P"].set_index(["country", "origin", "h"]).crps
    y = ext[ext.model == b].set_index(["country", "origin", "h"]).crps
    d = (x - y.reindex(x.index)).groupby("country").mean()
    obs = d.mean(); flips = [np.mean(d.values * np.array(s)) for s in itertools.product([1, -1], repeat=len(d))]
    sf[b] = dict(mean_country_diff=float(obs), p_exact=float(np.mean(np.abs(flips) >= abs(obs) - 1e-12)), n_countries=len(d))
st["external_signflip"] = sf

# (7) R01-15 transition-only evaluation of existing early-warning predictions (release run 3, no new access)
e = pd.read_csv(ROOT / "results/release3/A6_spectrum_R1.csv")
sp = pd.read_csv(ROOT / "results/release2/A1s_spectrum_coverage.csv").query("regimen == 'R1'").set_index(["country", "year"]).L
e["origin_event"] = [int(sp.get((c, o), np.nan) < .9) for c, o in zip(e.country, e.origin)]
tr = e[e.origin_event != e.event]
st["transitions"] = dict(n_cases=int(len(e)), n_transitions=int(len(tr)),
                         n_new_crossings_below=int(((tr.origin_event == 0) & (tr.event == 1)).sum()),
                         n_recoveries=int(((tr.origin_event == 1) & (tr.event == 0)).sum()),
                         brier_P=float(np.mean((tr.pP - tr.event) ** 2)) if len(tr) else None,
                         brier_B1=float(np.mean((tr.pB1 - tr.event) ** 2)) if len(tr) else None,
                         mean_pP_new_crossings=float(tr[(tr.origin_event == 0)].pP.mean()) if len(tr) else None)
# (8) R01-16: which group supplies each pathogen weight
g = t[t.group != "COMB"]; idx = g.groupby(["country", "year", "pathogen"]).N.idxmax()
st["weight_group_mode"] = g.loc[idx].groupby("pathogen").group.agg(lambda s: s.value_counts().index[0]).to_dict()
# (9) R03-4 E. coli-side uncertainty for discordant country-years
fl = pd.read_csv(ROOT / "results/release2/A4s_flags_R1s_cov90_ECO10.csv")
e3 = t[(t.pathogen == "ECO") & (t.group == "3GC")].set_index(["country", "year"])
from scipy.stats import beta
dd = fl[fl.cov_flag ^ fl.res_flag]
st["A4s_ecoli_side_straddle"] = int(sum(beta.ppf(.025, e3.loc[(c, y)].R + .5, e3.loc[(c, y)].N - e3.loc[(c, y)].R + .5) <= .10 <=
                                         beta.ppf(.975, e3.loc[(c, y)].R + .5, e3.loc[(c, y)].N - e3.loc[(c, y)].R + .5)
                                         for c, y in zip(dd.country, dd.year)))
# (10) R03-3 A2 all regimens table
ch = pd.read_csv(ROOT / "results/release/A2_change_2012_14_vs_2023_25.csv"); ch.round(2).to_csv(OUT / "A2_all_regimens.csv", index=False)
(OUT / "statistics.json").write_text(json.dumps(st, indent=1, default=float))
print(json.dumps(st, indent=1, default=float)[:4000])
