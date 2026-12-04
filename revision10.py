"""Revision 10 (verifier round 2: R05-6, R05-8, V2-5): sensitivity re-analyses on EARS-Net aggregates with the
release procedure (same seeds and draws); no test forecasting, no access to locked predictions. Output results/revision10/."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT / "src"))
import release as R  # noqa: E402
from amrproj.estimand import Options  # noqa: E402
from amrproj.data import load_tidy, pathogen_counts  # noqa: E402
OUT = ROOT / "results" / "revision10"; OUT.mkdir(parents=True, exist_ok=True)
t = load_tidy(); st = {}
AG = (("ECO", "AG"), ("KPN", "AG")); SPN = (("SPN", "PEN"),)


def run(opt, regs=("R1", "R2", "R3", "R4", "R5")):
    s, inc = R.all_draws(t, opt, regs); return R.summarise(s, inc)


def cm(o, r):  # median across countries of country medians of L (as A1c)
    return float(o[o.regimen == r].groupby("country").L.median().median() * 100)


base = run(Options()); ind = run(Options(independence=True), ("R2",))
agI = run(Options(i_as_r_cells=AG), ("R2",)); agI_ind = run(Options(independence=True, i_as_r_cells=AG), ("R2",))
spn = run(Options(i_as_r_cells=SPN))


def excess(b, i):
    m = b[b.regimen == "R2"].merge(i, on=["country", "year"], suffixes=("", "_i"))
    m["ex"] = (m.L_i - m.U) * 100
    return m


e0, e1 = excess(base, ind), excess(agI, agI_ind)
st["S8"] = {lab: dict(median_excess=float(e.ex.median()), share_pos=float((e.ex > 0).mean()), n=len(e)) for lab, e in (("primary", e0), ("AG_I_as_R", e1))}
st["S8_by_year"] = {int(y): round(float(g.ex.median()), 2) for y, g in e0.groupby("year")}
st["S8_by_year_AG_I_as_R"] = {int(y): round(float(g.ex.median()), 2) for y, g in e1.groupby("year")}
st["S8_2019_2021_vs_other"] = [float(e0[e0.year.between(2019, 2021)].ex.median()), float(e0[~e0.year.between(2019, 2021)].ex.median())]
st["R2_median"] = dict(primary=cm(base, "R2"), AG_I_as_R=cm(agI, "R2"))
# dependence ratio by year (E. coli), primary definitions
rows = []
for (c, y), g in t[t.pathogen == "ECO"].groupby(["country", "year"]):
    d = {x.group: x for x in g.itertuples()}
    if {"3GC", "AG", "COMB"} <= set(d):
        a, b, m = d["3GC"].R / d["3GC"].N, d["AG"].R / d["AG"].N, d["COMB"].R / d["COMB"].N
        if a * b > 0 and (c, y) in set(zip(base.country, base.year)):
            rows.append(dict(year=y, ratio=m / (a * b)))
st["dep_ratio_ECO_by_year"] = {int(y): round(float(g.ratio.median()), 2) for y, g in pd.DataFrame(rows).groupby("year")}
pd.DataFrame(dict(year=list(st["S8_by_year"]), S8_excess_primary=list(st["S8_by_year"].values()),
                  S8_excess_AG_I_as_R=[st["S8_by_year_AG_I_as_R"].get(y) for y in st["S8_by_year"]],
                  dep_ratio_ECO=[st["dep_ratio_ECO_by_year"].get(y) for y in st["S8_by_year"]],
                  breakpoint_transition=[2019 <= y <= 2021 for y in st["S8_by_year"]])).to_csv(OUT / "annual_S8_dependence.csv", index=False)
# pneumococcal non-susceptible (R + I) as not covered
ms = base.merge(spn, on=["country", "year", "regimen"], suffixes=("", "_s"))
st["SPN_I_as_R"] = {r: dict(primary=cm(base, r), spn_nonsusceptible=cm(spn, r), median_diff=float(((g.L_s - g.L) * 100).median()),
                            max_abs_diff=float(((g.L_s - g.L) * 100).abs().max())) for r, g in ms.groupby("regimen")}
# R05-8 / V2-5: smallest tested count as weight, same procedure as the primary analysis
nongc = t[t.group != "COMB"]
wmin = nongc.groupby(["country", "year", "pathogen"]).N.min().unstack().reindex(columns=pathogen_counts(t).columns).fillna(0)
orig = R.pathogen_counts; R.pathogen_counts = lambda _t: wmin
wm = run(Options()); R.pathogen_counts = orig
m = base.merge(wm, on=["country", "year", "regimen"], suffixes=("", "_w"))
st["weights_min"] = {r: dict(primary=cm(base, r), min_count=cm(wm, r), abs_diff_median=float(((g.L_w - g.L).abs() * 100).median()),
                             median_diff=float(((g.L_w - g.L) * 100).median()), max_abs_diff=float(((g.L_w - g.L).abs() * 100).max()))
                     for r, g in m.groupby("regimen")}
(OUT / "statistics.json").write_text(json.dumps(st, indent=1))
print(json.dumps({k: v for k, v in st.items() if "by_year" not in k}, indent=1)); print(st["S8_by_year"], st["dep_ratio_ECO_by_year"])
