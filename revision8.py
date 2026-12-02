"""Revision 8 (verifier on R04-R07): descriptive analyses and re-analyses of archived outputs; no new test forecasting.
Output results/revision8/*.csv and statistics.json"""
import itertools, json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT / "src"))
import release as R  # noqa: E402
import amrproj.estimand as E  # noqa: E402
from amrproj.data import load_tidy, pathogen_counts, inclusion  # noqa: E402
from amrproj.forecast import stable_id  # noqa: E402
from scipy.stats import spearmanr  # noqa: E402
OUT = ROOT / "results" / "revision8"; OUT.mkdir(parents=True, exist_ok=True)
t = load_tidy(); inc = inclusion(t); cnt = pathogen_counts(t); incl = set(inc[inc.included].index); st = {}

# (1) R06-4 / R07-4: 2025 common six-pathogen base with uncertainty-based categories at 85/90/95%
orig = {k: set(v) for k, v in E.SPECTRUM.items()}; GN6 = E.SPECTRUM["R2"]
for k in E.SPECTRUM:
    E.SPECTRUM[k] = GN6
rows = []
for (c, y), cell in t[t.year == 2025].groupby(["country", "year"]):
    if (c, y) not in incl:
        continue
    r, _, _ = E.coverage_draws(cell, cnt.loc[(c, y)].to_dict(), np.random.default_rng([20261201, stable_id(c), y]), 4000,
                               E.Options(spectrum=True), ("R1", "R2", "R3", "R4", "R5"))
    row = dict(country=c, isolates=int(cnt.loc[(c, y)].sum()))
    for reg, (L, U) in r.items():
        lo, hi = np.percentile(L, 2.5), np.percentile(U, 97.5)
        row[f"{reg}_L"] = round(float(np.median(L)) * 100, 1)
        for th in (85, 90, 95):
            row[f"{reg}_{th}"] = "meets" if lo >= th / 100 else ("does not meet" if hi < th / 100 else "uncertain")
    rows.append(row)
for k, v in orig.items():
    E.SPECTRUM[k] = v
s2 = pd.DataFrame(rows); s2["small (<100 isolates)"] = s2.isolates < 100
s2.to_csv(OUT / "TableS2_common_base_2025.csv", index=False)
st["S2"] = {f"{reg}_{th}": s2[f"{reg}_{th}"].value_counts().to_dict() for reg in ["R1", "R2", "R3", "R5"] for th in (85, 90, 95)}
st["S2_small"] = s2[s2["small (<100 isolates)"]].country.tolist()

# (2) R07-3: E. coli weight share within the 3GC spectrum and correlation of spectrum coverage with E. coli resistance
sp = pd.read_csv(ROOT / "results/release2/A1s_spectrum_coverage.csv").query("regimen == 'R1'")
sh = [cnt.loc[(c, y)][["ECO"]].sum() / cnt.loc[(c, y)][["ECO", "KPN", "SAU", "SPN"]].sum() for c, y in zip(sp.country, sp.year)]
e3 = t[(t.pathogen == "ECO") & (t.group == "3GC")].set_index(["country", "year"])
er = [e3.loc[(c, y)].R / e3.loc[(c, y)].N for c, y in zip(sp.country, sp.year)]
st["ecoli_share_spectrum_median"] = float(np.median(sh)); st["spearman_spectrumcov_vs_ecoliR"] = float(spearmanr(sp.L, er).statistic)
# S13 effect on spectrum-restricted 3GC coverage: MSSA not covered -> share of country-years below 90%
st["S13_spectrum_note"] = "with MSSA not covered by 3GC, S. aureus contributes 0 to spectrum R1; coverage <= 1 - S. aureus share"
sau_share = [cnt.loc[(c, y)]["SAU"] / cnt.loc[(c, y)][["ECO", "KPN", "SAU", "SPN"]].sum() for c, y in zip(sp.country, sp.year)]
st["S13_spectrum_share_below90"] = float(np.mean([(1 - s) < .9 for s in sau_share]))

# (3) R06-6: incremental value vs a multi-pathogen rule (E. coli or K. pneumoniae 3GC-R > 10% or MRSA > 10%)
fl = R.flags(sp.assign(regimen="R1"), t)
mr = t[(t.pathogen == "SAU") & (t.group == "MRSA")].set_index(["country", "year"])
k3 = t[(t.pathogen == "KPN") & (t.group == "3GC")].set_index(["country", "year"])
multi = []
for c, y in zip(fl.country, fl.year):
    v = (e3.loc[(c, y)].R / e3.loc[(c, y)].N > .1) or ((c, y) in k3.index and k3.loc[(c, y)].R / k3.loc[(c, y)].N > .1) or \
        ((c, y) in mr.index and mr.loc[(c, y)].R / mr.loc[(c, y)].N > .1)
    multi.append(bool(v))
fl["res_flag"] = multi
a = R.agreement(fl, B=1000)
st["multi_rule_agreement"] = dict(kappa=a["kappa"], discordance=a["discordance"], n_cov_only=a["n_cov_only"], n_res_only=a["n_res_only"])

# (4) R05-6: dependence ratio with aminoglycoside I counted as resistant
rows = []
for (c, y), g in t[t.pathogen.isin(["ECO", "KPN"])].groupby(["country", "year"]):
    if (c, y) not in incl:
        continue
    for p in ("ECO", "KPN"):
        d = {x.group: x for x in g[g.pathogen == p].itertuples()}
        if {"3GC", "AG", "COMB"} <= set(d) and pd.notna(d["AG"].I):
            a3 = d["3GC"].R / d["3GC"].N; ag = (d["AG"].R + d["AG"].I) / d["AG"].N; m = d["COMB"].R / d["COMB"].N
            if a3 * ag > 0:
                rows.append(dict(p=p, ratio=m / (a3 * ag)))
dr = pd.DataFrame(rows); st["dependence_ratio_AG_IasR"] = {p: float(g.ratio.median()) for p, g in dr.groupby("p")}

# (5) R07-6: distribution over all 6-country subsets of internal+external test countries, P vs ARIMA (archived predictions)
fc = pd.read_csv(ROOT / "results/release/A5_forecast_cases.csv"); f1 = fc[fc.regimen == "R1"]
dd = (f1[f1.model == "P"].set_index(["country", "origin", "h"]).crps - f1[f1.model == "B5"].set_index(["country", "origin", "h"]).crps).groupby("country").mean()
subs = list(itertools.combinations(dd.index, 6))
st["six_country_subsets"] = dict(n_subsets=len(subs), share_P_worse_than_ARIMA=float(np.mean([dd[list(s)].mean() > 0 for s in subs])),
                                 n_countries=len(dd))
# (6) R05-4: leave-one-country-out and per-horizon P - persistence (internal, archived)
fi = f1[f1.set == "internal"]
x = fi[fi.model == "P"].set_index(["country", "origin", "h"]).crps; yb = fi[fi.model == "B1"].set_index(["country", "origin", "h"]).crps
diff = (x - yb.reindex(x.index)).reset_index()
st["P_minus_persistence_by_h"] = diff.groupby("h").crps.mean().round(3).to_dict()
loo = [diff[diff.country != c].crps.mean() for c in diff.country.unique()]
st["P_minus_persistence_loo_range"] = [float(min(loo)), float(max(loo))]
st["external_cov95"] = fc[(fc.set == "external") & (fc.regimen == "R1")].groupby("model").cov95.mean().round(2).to_dict()
# (7) R05-8: weight definition variant (smallest instead of largest tested count) for mix dominance (point decomposition)
st["weight_variant_note"] = "see results/review_controls (R05 controls reported 18/28 with minimum tested count)"
# (8) R04-11 tested fractions; R05-10 FR 2023
u = json.loads((ROOT / "results/revision2/U1_driams.json").read_text()); uc = json.loads((ROOT / "results/revision2/U1_driams_C.json").read_text())
st["driams_tested_fraction"] = {"B_ECO": [u["ECO"]["n_both"], u["ECO"]["n_species"]], "B_KPN": [u["KPN"]["n_both"], u["KPN"]["n_species"]],
                                "C_ECO": [uc["ECO"]["n_both"], uc["ECO"]["n_species"]], "C_KPN": [uc["KPN"]["n_both"], uc["KPN"]["n_species"]]}
fr = t[(t.country == "FR") & (t.year == 2023)]
st["FR2023"] = dict(pathogens=sorted(fr.pathogen.unique().tolist()), isolates=int(cnt.loc[("FR", 2023)].sum()))
# (9) R07-5: error of the lower bound itself (DRIAMS)
for tag, f in (("B", "U1_driams_replicates.csv"), ("C", "U1_driams_C_replicates.csv")):
    r = pd.read_csv(ROOT / "results/revision2" / f)
    qlo = 1 - np.minimum(r.a, r.b)
    st[f"driams_{tag}_err_L"] = {p: float((abs(qlo - (1 - r.J)) * 100)[r.species == p].mean()) for p in ("ECO", "KPN")}
    st[f"driams_{tag}_err_ind"] = {p: float((abs(1 - r.a * r.b - (1 - r.J)) * 100)[r.species == p].mean()) for p in ("ECO", "KPN")}
(OUT / "statistics.json").write_text(json.dumps(st, indent=1, default=float))
print(json.dumps({k: v for k, v in st.items() if k != "S2"}, indent=1, default=float))
