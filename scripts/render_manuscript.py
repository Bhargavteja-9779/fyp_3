#!/usr/bin/env python3
"""Render manuscript.md -> manuscript_rendered.md: numbered Vancouver citations in order of first
appearance, {{placeholders}} from results/numbers.json, references and tables inserted."""
import json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
M = ROOT / "manuscript"


def main():
    txt = (M / "manuscript.md").read_text()
    nums = json.loads((ROOT / "results" / "numbers.json").read_text())
    refs = json.loads((M / "references" / "refs_formatted.json").read_text())
    missing = sorted(set(re.findall(r"\{\{(.*?)\}\}", txt)) - set(nums))
    if missing:
        raise SystemExit(f"missing numbers: {missing}")
    txt = re.sub(r"\{\{(.*?)\}\}", lambda m: str(nums[m.group(1)]), txt)
    order = []

    def cite(m):
        keys = [k.strip().lstrip("@") for k in m.group(1).split(";")]
        for k in keys:
            if k not in refs:
                raise SystemExit(f"unverified/unknown reference key {k}")
            if k not in order:
                order.append(k)
        n = sorted(order.index(k) + 1 for k in keys)
        parts, i = [], 0
        while i < len(n):  # compress ranges 3,4,5 -> 3-5
            j = i
            while j + 1 < len(n) and n[j + 1] == n[j] + 1:
                j += 1
            parts.append(f"{n[i]}-{n[j]}" if j - i >= 2 else ",".join(map(str, n[i:j + 1])))
            i = j + 1
        return "(" + ",".join(parts) + ")"
    txt = re.sub(r"\[(@[^\]]+)\]", cite, txt)
    txt = txt.replace("[[REFERENCES]]", "\n".join(f"{i + 1}. {refs[k]}" for i, k in enumerate(order)))
    tabs = "\n\n".join((ROOT / "tables" / f).read_text() for f in sorted(p.name for p in (ROOT / "tables").glob("Table*.md")))
    txt = txt.replace("[[TABLES]]", tabs)
    (M / "manuscript_rendered.md").write_text(txt)
    body = txt.split("## 1 Introduction")[1].split("## Data availability")[0]
    print(f"refs cited {len(order)}/{len(refs)}; main text words {len(body.split())}; abstract words "
          f"{len(txt.split('## Abstract')[1].split('**Keywords')[0].split())}")
    unused = [k for k in refs if k not in order]
    if unused:
        print("uncited verified refs:", unused)


if __name__ == "__main__":
    main()
