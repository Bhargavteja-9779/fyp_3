"""Revision 6 (deviation D7, review-driven, exploratory). Descriptive; no test data.
(a) decomposition: spectrum R1 + window sensitivity; (b) pre-COVID change, constant-country trend; (c) spectrum
agreement at 85/90/95%; (d) independence error in pp with Monte Carlo intervals; (e) 2025 common 6-pathogen base;
(f) S12 pneumococcal non-wild-type; (g) S13 MSSA not covered by 3GC. Output results/revision6/."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT / "src"))
import release as R  # noqa: E402
import amrproj.estimand as E  # noqa: E402
from amrproj.data import load_tidy, pathogen_counts, inclusion  # noqa: E402
from amrproj.forecast import stable_id  # noqa: E402
OUT = ROOT / "results" / "revision6"; OUT.mkdir(parents=True, exist_ok=True)
t = load_tidy(); inc = inclusion(t); cnt = pathogen_counts(t); incl = set(inc[inc.included].index)
P8 = E.PATHOGENS
st = {}


# ---------- (a) decomposition variants (point estimates, included years)
def qvec(c, y, spectrum):
    g = t[(t.country == c) & (t.year == y)]
    d = {(a.pathogen, a.group): (a.R + .5) / (a.N + 1) for a in g.itertuples()}
    n = cnt.loc[(c, y)].reindex(P8).fillna(0)
    q = pd.Series({"ECO": 1 - d.get(("ECO", "3GC"), np.nan), "KPN": 1 - d.get(("KPN", "3GC"), np.nan), "PAE": 0., "ACI": 0.,
                   "SAU": 1 - d.get(("SAU", "MRSA"), np.nan), "SPN": 1 - d.get(("SPN", "PEN"), np.nan), "EFA": 0., "EFM": 0.})
    keep = ["ECO", "KPN", "SAU", "SPN"] if spectrum else P8
    n = n[keep]; return n / n.sum(), q[keep]


def decomp(w1, w2, spectrum):
    rows = []
    for c in sorted({c for c, _ in incl}):
        y1 = [y for y in range(w1[0], w1[1] + 1) if (c, y) in incl]; y2 = [y for y in range(w2[0], w2[1] + 1) if (c, y) in incl]
        if len(y1) < 2 or len(y2) < 2:
            continue
        A = [qvec(c, y, spectrum) for y in y1]; B = [qvec(c, y, spectrum) for y in y2]
        wa = sum(a[0] for a in A) / len(A); qa = sum(a[1] for a in A) / len(A)
        wb = sum(b[0] for b in B) / len(B); qb = sum(b[1] for b in B) / len(B)
        if qa.isna().any() or qb.isna().any():
            continue
        mix = (((qa + qb) / 2) * (wb - wa)).sum() * 100; res = (((wa + wb) / 2) * (qb - qa)).sum() * 100
        rows.append(dict(country=c, mix=mix, res=res, total=mix + res))
    d = pd.DataFrame(rows)
    return dict(n=len(d), mix_dominant=int((d.mix.abs() > d.res.abs()).sum()), mix_abs_median=float(d.mix.abs().median()),
                res_abs_median=float(d.res.abs().median()), total_median=float(d.total.median()),
                n_decline=int((d.total < 0).sum()))
var = {"all_2012_14_vs_2023_25": ((2012, 2014), (2023, 2025), False), "spectrum_2012_14_vs_2023_25": ((2012, 2014), (2023, 2025), True),
       "all_2012_15_vs_2022_25": ((2012, 2015), (2022, 2025), False), "all_2016_18_vs_2023_25": ((2016, 2018), (2023, 2025), False),
       "all_2012_14_vs_2017_19_preCOVID": ((2012, 2014), (2017, 2019), False), "spectrum_2012_14_vs_2017_19_preCOVID": ((2012, 2014), (2017, 2019), True)}
st["decomposition_variants"] = {k: decomp(*v) for k, v in var.items()}
pd.DataFrame(st["decomposition_variants"]).T.to_csv(OUT / "decomposition_variants.csv")

# ---------- (b) constant-country trend (countries included every year 2012-2025)
base = pd.read_csv(ROOT / "results/release/A1_coverage_country_year.csv")
yrs = base[base.regimen == "R1"].groupby("country").year.nunique(); const = yrs[yrs == 14].index
b1 = base[(base.regimen == "R1") & base.country.isin(const)].groupby("year").L.median()
ball = base[base.regimen == "R1"].groupby("year").L.median()
st["trend_constant_countries"] = dict(n_countries=int(len(const)), med_2012=float(b1.loc[2012]), med_2025=float(b1.loc[2025]),
                                      all_med_2012=float(ball.loc[2012]), all_med_2025=float(ball.loc[2025]))

# ---------- (c) spectrum agreement thresholds
sp = pd.read_csv(ROOT / "results/release2/A1s_spectrum_coverage.csv")
st["spectrum_agreement_thresholds"] = {}
for thr in (0.85, 0.90, 0.95):
    f = R.flags(sp, t, thr_cov=thr)
    a = R.agreement(f, B=1000)
    st["spectrum_agreement_thresholds"][str(thr)] = dict(kappa=a["kappa"], kappa_lo=a["kappa_lo"], kappa_hi=a["kappa_hi"],
                                                         discordance=a["discordance"], n_either=a["n_flagged_either"])

# ---------- (d) independence error in pp with paired Monte Carlo draws (R2)
rows = []
for (c, y), cell in t[t.year.between(2012, 2025)].groupby(["country", "year"]):
    if (c, y) not in incl:
        continue
    counts = cnt.loc[(c, y)].to_dict()
    a, _, _ = E.coverage_draws(cell, counts, np.random.default_rng([20261201, stable_id(c), y]), 4000, None, ("R2",))
    b, _, _ = E.coverage_draws(cell, counts, np.random.default_rng([20261201, stable_id(c), y]), 4000, E.Options(independence=True), ("R2",))
    exc = (b["R2"][0] - a["R2"][1]) * 100
    rows.append(dict(country=c, year=y, excess_median=np.median(exc), lo=np.percentile(exc, 2.5), hi=np.percentile(exc, 97.5)))
ex = pd.DataFrame(rows); ex.to_csv(OUT / "independence_excess_pp.csv", index=False)
st["independence_excess"] = dict(n=len(ex), median_of_medians=float(ex.excess_median.median()), share_lo_gt0=float((ex.lo > 0).mean()),
                                 share_median_gt0=float((ex.excess_median > 0).mean()), max_median=float(ex.excess_median.max()))

# ---------- (e) 2025 common base: all regimens over the six-pathogen R2/R3 spectrum
orig = {k: set(v) for k, v in E.SPECTRUM.items()}
GN6 = E.SPECTRUM["R2"]
for k in E.SPECTRUM:
    E.SPECTRUM[k] = GN6
rows = []
for (c, y), cell in t[t.year == 2025].groupby(["country", "year"]):
    if (c, y) not in incl:
        continue
    r, _, _ = E.coverage_draws(cell, cnt.loc[(c, y)].to_dict(), np.random.default_rng([20261201, stable_id(c), y]), 2000,
                               E.Options(spectrum=True), ("R1", "R2", "R3", "R4", "R5"))
    rows.append(dict(country=c, **{k: float(np.median(v[0])) for k, v in r.items()}, isolates=float(cnt.loc[(c, y)].sum())))
for k, v in orig.items():
    E.SPECTRUM[k] = v
c25 = pd.DataFrame(rows); c25.round(3).to_csv(OUT / "common_base_2025.csv", index=False)
st["common_base_2025"] = {k: dict(n_ge90=int((c25[k] >= .9).sum()), median=float(c25[k].median())) for k in ["R1", "R2", "R3", "R4", "R5"]}
st["common_base_2025"]["n_countries"] = len(c25)
st["common_base_2025"]["n_none_ge90"] = int((~(c25[["R1", "R2", "R3", "R4", "R5"]] >= .9).any(axis=1)).sum())

# ---------- (f) S12 pneumococcal lower limit from penicillin non-wild-type percentage
raw = pd.read_csv(ROOT / "data/raw/earsnet_2080.csv", encoding="utf-8-sig")
raw["Indicator"] = raw.Indicator.str.strip()
nwt = raw[(raw.Population == "Streptococcus pneumoniae|Penicillins") & raw.Indicator.str.startswith("Penicillin non-wild-type")]
nwt = nwt.assign(v=pd.to_numeric(nwt.NumValue, errors="coerce") / 100).set_index(["RegionCode", "Time"]).v
t12 = t.copy()
m = (t12.pathogen == "SPN") & (t12.group == "PEN")
idx = list(zip(t12.loc[m, "country"], t12.loc[m, "year"]))
newR = [nwt.get(k, np.nan) for k in idx]
t12.loc[m, "R"] = [round(r * n) if pd.notna(r) else rr for r, n, rr in zip(newR, t12.loc[m, "N"], t12.loc[m, "R"])]
s12, _ = R.all_draws(t12, None, ["R1", "R3"])
o12 = R.summarise(s12, inc)
mm = base.merge(o12, on=["country", "year", "regimen"], suffixes=("", "_s"))
st["S12_SPN_nonwildtype"] = {r: dict(median_diff_pp=float(((g.L_s - g.L) * 100).median()), max_abs_pp=float(((g.L_s - g.L) * 100).abs().max()))
                             for r, g in mm.groupby("regimen")}
st["S12_n_cells_with_nwt"] = int(sum(pd.notna(x) for x in newR))

# ---------- (g) S13 MSSA not covered by 3GC
_orig_q = E.pathogen_q
def q13(p, reg, rd, nd, opt):
    if p == "SAU" and reg in ("R1", "R2"):
        z = np.zeros(nd); return (z, z)
    return _orig_q(p, reg, rd, nd, opt)
E.pathogen_q = q13
s13, _ = R.all_draws(t, None, ["R1", "R2"])
E.pathogen_q = _orig_q
o13 = R.summarise(s13, inc)
mm = base.merge(o13, on=["country", "year", "regimen"], suffixes=("", "_s"))
st["S13_MSSA_not_3GC"] = {r: dict(median_L=float(g.L_s.median()), median_diff_pp=float(((g.L_s - g.L) * 100).median())) for r, g in mm.groupby("regimen")}
(OUT / "statistics.json").write_text(json.dumps(st, indent=1, default=float))
print(json.dumps(st, indent=1, default=float))
