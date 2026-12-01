#!/usr/bin/env python3
"""D.3 summary statistics from timeline_samples/*.csv -> timeline_summary.csv."""
import csv
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / "journal_selection" / "timeline_samples"
rows = []
for c in csv.DictReader(open(ROOT / "journal_selection" / "candidates.csv")):
    f = S / f"{c['key']}.csv"
    days = [int(r["days_sub_to_acc"]) for r in csv.DictReader(open(f))] if f.exists() else []
    if len(days) == 0:
        rows.append({"key": c["key"], "journal": c["journal"], "n": 0, "median": "unmeasurable"})
        continue
    a = np.array(days)
    rows.append({"key": c["key"], "journal": c["journal"], "n": len(a),
                 "median": float(np.median(a)), "q1": float(np.percentile(a, 25)), "q3": float(np.percentile(a, 75)),
                 "p10": float(np.percentile(a, 10)), "p90": float(np.percentile(a, 90)),
                 "share_le60": round(float((a <= 60).mean()), 3), "share_le90": round(float((a <= 90).mean()), 3),
                 "n_ge14": int((a >= 14).sum()), "median_ge14": float(np.median(a[a >= 14])) if (a >= 14).any() else "",
                 "share_lt14": round(float((a < 14).mean()), 3)})
fields = ["key", "journal", "n", "median", "q1", "q3", "p10", "p90", "share_le60", "share_le90", "n_ge14", "median_ge14", "share_lt14"]
with open(ROOT / "journal_selection" / "timeline_summary.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
for r in sorted(rows, key=lambda r: (r["median"] == "unmeasurable", r["median"] if r["median"] != "unmeasurable" else 0)):
    print(*[r.get(k, "") for k in fields], sep="\t")
