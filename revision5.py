"""Revision 5 (verifier round 2): stable-ascertainment decomposition (R02-2), missing-weight bias bounds (R03-12),
S6/S7 all regimens, per-country external differences (R03-9), A6 0.95 / R2-R3 forecast summaries (R03-6).
Descriptive / re-tabulation of existing outputs; no new test-set forecasting."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT / "src"))
from amrproj.data import load_tidy, pathogen_counts, inclusion  # noqa: E402
OUT = ROOT / "results" / "revision5"; OUT.mkdir(parents=True, exist_ok=True)
st = {}
# R02-2: decomposition restricted to countries with stable ascertainment (|log ratio of isolates per 100k| below median)
d3 = pd.read_csv(ROOT / "results/extra/D3_ascertainment.csv")
kg = pd.read_csv(ROOT / "results/revision1/A3_decomposition_R1_corrected.csv").set_index("country")
cut = d3.log_ratio.abs().median()
stable = d3[d3.log_ratio.abs() <= cut].country
k = kg.loc[kg.index.intersection(stable)]
st["stable_subset"] = dict(cut_log_ratio=float(cut), cut_fold=float(np.exp(cut)), n=len(k), mix_dominant=int((k.mix_pp.abs() > k.resistance_pp.abs()).sum()),
                           mix_abs_median=float(k.mix_pp.abs().median()), res_abs_median=float(k.resistance_pp.abs().median()))
# R03-12: incomplete-mix bias bounds for R1: reassign the missing pathogen's average share with q=0 (worst) or q=1 (best)
t = load_tidy(); cnt = pathogen_counts(t); inc = inclusion(t)
base = pd.read_csv(ROOT / "results/release/A1_coverage_country_year.csv")
sh = cnt[cnt.sum(axis=1) > 0].div(cnt.sum(axis=1), axis=0)
avg = sh.where(sh > 0).groupby(level=0).mean()  # R04-6: average over years in which the pathogen was reported
rows = []
for r in base[(base.regimen == "R1") & base.incomplete_mix].itertuples():
    n = cnt.loc[(r.country, r.year)]; miss = [p for p in n.index if n[p] == 0]
    s = float(avg.loc[r.country, miss].sum()) if miss else 0.0
    rows.append(dict(country=r.country, year=r.year, missing=",".join(miss), share_missing=s,
                     L_worst=r.L * (1 - s), L_best=r.L * (1 - s) + s))
mb = pd.DataFrame(rows); mb.to_csv(OUT / "incomplete_mix_bounds.csv", index=False)
st["incomplete_mix"] = dict(n=len(mb), median_share_missing_pp=float(mb.share_missing.median() * 100), max_shift_pp=float(mb.share_missing.max() * 100))
# S6 / S7 all regimens (from revision4)
v4 = json.loads((ROOT / "results/revision4/statistics.json").read_text())
st["S6S7_table"] = {r: dict(primary=v4["primary_median_L_country_years"][r], S6=v4["S6_median_L"][r], S7=v4["S7_median_L"][r]) for r in ["R1", "R2", "R3", "R4", "R5"]}
# R03-9 per-country external differences
fc = pd.read_csv(ROOT / "results/release/A5_forecast_cases.csv")
ext = fc[(fc.set == "external") & (fc.regimen == "R1")]
pc = {}
for b in ["B1", "B5"]:
    x = ext[ext.model == "P"].set_index(["country", "origin", "h"]).crps; y = ext[ext.model == b].set_index(["country", "origin", "h"]).crps
    pc[b] = (x - y.reindex(x.index)).groupby("country").mean().round(3).to_dict()
pd.DataFrame(pc).to_csv(OUT / "external_per_country_crps_diff.csv")
st["external_per_country"] = pc
# R03-6: A6 0.95 threshold (pre-registered, all-pathogen) and R2/R3 forecast metrics
S = json.loads((ROOT / "results/statistics.json").read_text())
st["A6_thr95"] = {k: {kk: vv for kk, vv in v.items() if kk != "net_benefit"} for k, v in S["A6_thr95"].items()}
fs = pd.read_csv(ROOT / "results/release/A5_forecast_summary.csv")
fs[fs.regimen.isin(["R2", "R3"])].round(3).to_csv(OUT / "forecast_R2_R3.csv", index=False)
(OUT / "statistics.json").write_text(json.dumps(st, indent=1, default=float))
print(json.dumps({k: v for k, v in st.items() if k not in ("external_per_country",)}, indent=1, default=float)[:2500]); print(st["external_per_country"])
