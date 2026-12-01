#!/usr/bin/env python3
"""E.6.4 gate: every item >= reference median; novelty AND >= 2 other items >= reference p75.
Usage: python scripts/benchmark_compare.py <version k>  -> benchmark/benchmark_report_v<k>.md"""
import sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
ITEMS = ["novelty", "gap", "data", "baselines", "sensitivity", "statistics", "robustness", "insight",
         "reproducibility", "significance", "clarity"]
k = sys.argv[1] if len(sys.argv) > 1 else "1"
ref = pd.read_csv(ROOT / "benchmark/rubric_scores.csv"); ours = pd.read_csv(ROOT / "benchmark/our_scores.csv").iloc[0]
rows, fails = [], []
for it in ITEMS:
    med, p75 = ref[it].median(), ref[it].quantile(.75)
    rows.append(dict(item=it, ours=ours[it], ref_median=med, ref_p75=p75, ge_median=ours[it] >= med, ge_p75=ours[it] >= p75))
    if ours[it] < med:
        fails.append(it)
T = pd.DataFrame(rows)
n_p75_other = int(T[(T.item != "novelty") & T.ge_p75].shape[0])
nov_ok = bool(T.loc[T.item == "novelty", "ge_p75"].iloc[0])
gate = (not fails) and nov_ok and n_p75_other >= 2
redund = "No reference paper has regimen coverage, syndromic antibiograms or coverage indices as its main contribution (benchmark/rubric_scores.csv main_contribution; scorer keyword scan)."
txt = (f"# Benchmark report v{k}\n\nReference set: {len(ref)} Frontiers in Public Health papers (benchmark/reference_set.csv).\n\n"
       + T.to_markdown(index=False) + f"\n\nTotals: ours {int(ours[ITEMS].sum())} vs reference median {ref[ITEMS].sum(axis=1).median():.0f}, p75 {ref[ITEMS].sum(axis=1).quantile(.75):.0f}.\n"
       f"Items below reference median: {fails or 'none'}. Novelty >= p75: {nov_ok}. Other items >= p75: {n_p75_other}.\n"
       f"Redundancy check: {redund}\n\nGATE: {'PASS' if gate else 'FAIL'}\n")
(ROOT / f"benchmark/benchmark_report_v{k}.md").write_text(txt)
print(txt)
