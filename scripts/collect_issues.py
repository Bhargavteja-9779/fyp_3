#!/usr/bin/env python3
"""Parse issues tables from REVIEW/review_R*.md into REVIEW/issues.csv (union by ID, keeps existing status)."""
import csv, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; P = ROOT / "REVIEW" / "issues.csv"
old = {r["id"]: r for r in csv.DictReader(open(P))} if P.exists() else {}
rows = dict(old)
for f in sorted((ROOT / "REVIEW").glob("review_R*.md")):
    rnd = re.search(r"R(\d+)", f.name).group(1)
    for line in f.read_text().splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 6 and re.match(r"\**R\d+-\d+", cells[0]):
            iid = cells[0].strip("*")
            sev = next((s for s in ("FATAL", "MAJOR", "MODERATE", "MINOR") if s in cells[1].upper()), "?")
            if iid not in rows:
                rows[iid] = dict(id=iid, round=rnd, severity=sev, summary=(cells[2] + ": " + cells[3])[:300].replace("\n", " "),
                                 status="open", fix_commit="", evidence_file=f.name)
with open(P, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=["id", "round", "severity", "summary", "status", "fix_commit", "evidence_file"])
    w.writeheader(); w.writerows(sorted(rows.values(), key=lambda r: (int(r["round"]), r["id"])))
from collections import Counter
print(Counter((r["severity"], r["status"]) for r in rows.values()))
