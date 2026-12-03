#!/usr/bin/env python3
"""I.3: every number in the final manuscript must come from results/.
Manuscript source uses {{key}} placeholders resolved from results/numbers.json (built by
scripts/make_tables.py from results files). This script (1) fails if unresolved placeholders remain in
the rendered manuscript; (2) extracts every decimal number / percentage in the rendered text and checks it
appears in the set of rendered placeholder values or in an allow-list of non-result numbers (years,
counts of regimens, section numbers, thresholds fixed in the pre-registration).
Usage: python scripts/check_numbers.py manuscript/manuscript_rendered.md"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ALLOW = ROOT / "manuscript" / "number_allowlist.txt"


def main(path):
    txt = Path(path).read_text()
    if "{{" in txt:
        print("UNRESOLVED placeholders:", set(re.findall(r"\{\{(.*?)\}\}", txt)))
        return 1
    vals = json.loads((ROOT / "results" / "numbers.json").read_text())
    rendered = {str(v) for v in vals.values()} | {tok for v in vals.values() for tok in re.findall(r"-?\d+(?:\.\d+)?", str(v))}
    allow = set(w for line in ALLOW.read_text().splitlines() if not line.startswith("#") for w in line.split()) if ALLOW.exists() else set()
    # strip reference list and DOIs
    body = txt.split("## References")[0].split("## Tables")[0]
    body = re.sub(r"10\.\d{4,9}/\S+", "", body)
    body = re.sub(r"^#+ [\d.]+ ", "# ", body, flags=re.M)                 # section numbers
    body = re.sub(r"\((\d+(?:[-,]\d+)*)\)", "", body)                    # numbered citations
    body = re.sub(r"\b(Figure|Figures|Table|Tables|Section|Sections|S|R|B|D)\s?\d+(?:\.\d+)?(?:-\d+(?:\.\d+)?)?", "", body)
    nums = re.findall(r"(?<![\w.])-?\d{1,3}(?:,\d{3})+(?![\d])|(?<![\w.])-?\d+(?:\.\d+)?", body)
    bad = sorted({n for n in nums if n not in rendered and n not in allow and n.lstrip("-") not in allow})
    # R04-16 strict mode: in the SOURCE (manuscript.md), every digit outside {{placeholders}} and citations must be allowlisted
    src = (ROOT / "manuscript" / "manuscript.md").read_text().split("## References")[0]
    src = re.sub(r"\{\{.*?\}\}", " ", src); src = re.sub(r"\[@[^\]]+\]", " ", src)
    src = re.sub(r"10\.\d{4,9}/\S+", " ", src)
    src = re.sub(r"^#+ [\d.]+ ", "# ", src, flags=re.M)
    src = re.sub(r"\b(Figure|Figures|Table|Tables|Section|Sections|S|R|B|D)\s?\d+(?:\.\d+)?(?:-\d+(?:\.\d+)?)?", "", src)
    raw = re.findall(r"(?<![\w.])-?\d{1,3}(?:,\d{3})+(?![\d])|(?<![\w.])-?\d+(?:\.\d+)?", src)
    hand = sorted({n for n in raw if n not in allow and n.lstrip("-") not in allow})
    for h in hand:
        print("HAND-TYPED number in source (not from results):", h)
    bad = sorted(set(bad) | set(hand))
    for b in bad:
        print("UNTRACED number:", b)
    print(f"{len(nums)} numbers, {len(bad)} untraced")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
