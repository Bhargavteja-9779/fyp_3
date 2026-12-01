#!/usr/bin/env python3
"""Part I.2 style linter. Usage: python scripts/style_lint.py manuscript/manuscript.md
Exit 1 if any banned phrase or ration is exceeded."""
import re, sys, statistics
from pathlib import Path

BANNED = [r"\bdelve", r"\btapestry", r"\brealm", r"\blandscape\b", r"\bintricate", r"\bmeticulous", r"\bpivotal",
          r"\bparamount", r"\bseamless", r"cutting-edge", r"groundbreaking", r"revolutionary", r"unprecedented",
          r"game-changer", r"\bharness", r"\bunlock", r"shed light on", r"pave the way", r"a testament to",
          r"plays? a (crucial|vital) role", r"in today's world", r"in the era of", r"it is worth noting",
          r"it is important to note", r"silent pandemic", r"hidden pandemic", r"\bleverag"]
RATION = {r"\bnovel\b": 2, r"not only\b.*?\bbut also": 1}
OPENERS_BANNED = [r"^Notably\b", r"^In conclusion,"]


def main(path):
    txt = Path(path).read_text().split("## References")[0]
    body = re.sub(r"```.*?```", "", txt, flags=re.S)
    issues = []
    for b in BANNED:
        for m in re.finditer(b, body, flags=re.I):
            issues.append(f"BANNED '{m.group(0)}' at char {m.start()}")
    for r, mx in RATION.items():
        n = len(re.findall(r, body, flags=re.I | re.S))
        if n > mx:
            issues.append(f"RATION '{r}' used {n} > {mx}")
    words = len(body.split())
    em = body.count("—")
    if em > max(1, words // 500):
        issues.append(f"EM DASH count {em} > {max(1, words // 500)} (1 per ~500 words)")
    if re.search(r"\brobust(ly|ness)?\b", body, flags=re.I):
        issues.append(f"CHECK 'robust' used {len(re.findall(r'robust', body, flags=re.I))}x: only for measured robustness")
    if re.search(r"\bsignifican", body, flags=re.I):
        issues.append(f"CHECK 'significant' used {len(re.findall(r'significan', body, flags=re.I))}x: statistical meaning only")
    paras = [p.strip() for p in body.split("\n\n") if p.strip() and not p.strip().startswith("#")]
    for p in paras:
        for o in OPENERS_BANNED:
            if re.search(o, p):
                issues.append(f"OPENER '{p[:40]}...'")
        if "?" in p and not p.startswith("|"):
            issues.append(f"QUESTION MARK (rhetorical?) in '{p[:50]}...'")
    chain = re.findall(r"(Moreover|Furthermore|Additionally),[^.]*\.\s*(Moreover|Furthermore|Additionally),", body)
    if chain:
        issues.append(f"CHAIN of connectives x{len(chain)}")
    sents = [s for s in re.split(r"(?<=[.!?])\s+", " ".join(paras)) if len(s.split()) > 2]
    lens = [len(s.split()) for s in sents]
    openers = {}
    for s in sents:
        w = " ".join(s.split()[:2]).lower(); openers[w] = openers.get(w, 0) + 1
    rep = {k: v for k, v in openers.items() if v >= 5}
    print(f"words={words} sentences={len(sents)} mean_len={statistics.mean(lens) if lens else 0:.1f} "
          f"sd_len={statistics.pstdev(lens) if lens else 0:.1f} em_dashes={em}")
    if rep:
        print("repeated openers (>=5):", rep)
    # Results/Discussion paragraphs without a number or citation
    sec = None
    for line in body.split("\n\n"):
        s = line.strip()
        if s.startswith("#"):
            sec = s.lower()
            continue
        if sec and ("result" in sec or "discussion" in sec) and s and not s.startswith("|"):
            if not re.search(r"\d", s) and not re.search(r"\(\w+.*?\d{4}", s) and not re.search(r"\[\d", s):
                issues.append(f"NO NUMBER/CITATION in {sec[:20]} paragraph '{s[:50]}...'")
    for i in issues:
        print(i)
    hard = [i for i in issues if not i.startswith("CHECK")]
    print(f"{len(hard)} hard issues, {len(issues) - len(hard)} checks")
    return 1 if hard else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1]))
