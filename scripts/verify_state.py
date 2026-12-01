#!/usr/bin/env python3
"""Check that every step listed as completed in STATE/state.json has its outputs.

Exit code 0 if consistent, 1 otherwise. Prints mismatches.
"""
import glob
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# step id -> list of glob patterns that must each match at least one file
REQUIRED = {
    "C.1": ["MASTER_PROMPT.md", "CLAUDE.md", "STATE/project.json", "STATE/HANDOFF.md",
            "STATE/LOG.md", "STATE/DECISIONS.md", "STATE/NEGATIVE_RESULTS.md"],
    "0.1": ["journal_selection/candidates.csv"],
    "0.2": ["journal_selection/timeline_samples/*.csv", "journal_selection/timeline_summary.csv"],
    "0.3": ["journal_selection/journal_verification.md"],
    "0.4": ["journal_selection/journal_comparison.md", "journal_selection/selected_journal.md"],
    "1": ["journal_selection/author_guidelines.md"],
    "2": ["literature/search_log.csv"],
    "3": ["literature/candidates.md", "STATE/siblings.md"],
    "4.1": ["literature/matrix.csv"],
    "4.2": ["literature/novelty_map.md"],
    "4.3": ["benchmark/reference_set.csv", "benchmark/rubric_scores.csv"],
    "5.1": ["data/DATASETS.md", "scripts/get_data.py"],
    "5.2": ["experiments/PREREGISTRATION.md"],
    "5.3": ["data/LEAKAGE_AUDIT.md"],
    "6.1": ["results/raw_results.csv", "results/statistics.json"],
    "6.2": ["figures/*", "tables/*"],
    "7.1": ["manuscript/*.md"],
}


def main() -> int:
    state = json.loads((ROOT / "STATE/state.json").read_text())
    bad = []
    for step in state.get("completed_steps", []):
        for pat in REQUIRED.get(step, []):
            if not glob.glob(str(ROOT / pat)):
                bad.append(f"step {step}: missing {pat}")
    for b in bad:
        print("MISMATCH", b)
    if not bad:
        print(f"OK: {len(state.get('completed_steps', []))} completed steps verified")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
