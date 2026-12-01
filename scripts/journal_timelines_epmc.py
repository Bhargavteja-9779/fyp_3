#!/usr/bin/env python3
"""D.3 fallback: received/accepted dates from Europe PMC full-text JATS <history> for
journals whose PubMed records lack History dates (open-access subset only)."""
import csv, sys, time
from datetime import date
from pathlib import Path
import requests
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "journal_selection" / "timeline_samples"
API = "https://www.ebi.ac.uk/europepmc/webservices/rest/"


def get(url, **kw):
    for i in range(4):
        try:
            r = requests.get(url, timeout=60, **kw)
            if r.status_code in (200, 404):
                return r
        except requests.RequestException:
            pass
        time.sleep(2 ** i)
    return None


def jd(n):
    try:
        return date(int(n.findtext("year")), int(n.findtext("month") or 1), int(n.findtext("day") or 1))
    except (TypeError, ValueError):
        return None


def run(key, issn, n_keep=60):
    q = f'ISSN:"{issn}" AND FIRST_PDATE:[2025-12-01 TO 2026-11-30] AND OPEN_ACCESS:y AND PUB_TYPE:"research-article"'
    res = get(API + "search", params={"query": q, "format": "json", "pageSize": 200, "resultType": "lite"}).json()
    rows = []
    for h in res.get("resultList", {}).get("result", []):
        pmcid = h.get("pmcid")
        if not pmcid:
            continue
        r = get(API + f"{pmcid}/fullTextXML")
        if r is None or r.status_code != 200:
            continue
        x = etree.fromstring(r.content)
        hist = {e.get("date-type"): jd(e) for e in x.findall(".//article-meta/history/date")}
        rec, acc = hist.get("received"), hist.get("accepted")
        atype = x.getroot().get("article-type") if hasattr(x, "getroot") else x.get("article-type")
        if rec and acc and acc >= rec:
            rows.append({"pmid": h.get("pmid", ""), "doi": h.get("doi", ""), "article_type": atype or "",
                         "received": rec.isoformat(), "revised": (hist.get("rev-recd") or "") and hist["rev-recd"].isoformat(),
                         "accepted": acc.isoformat(), "epublish": h.get("firstPublicationDate", ""),
                         "days_sub_to_acc": (acc - rec).days})
        if len(rows) >= n_keep:
            break
        time.sleep(0.2)
    with open(OUT / f"{key}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["pmid", "doi", "article_type", "received", "revised", "accepted", "epublish", "days_sub_to_acc"])
        w.writeheader(); w.writerows(rows)
    print(key, res.get("hitCount"), len(rows), flush=True)


if __name__ == "__main__":
    cands = {c["key"]: c["issn"] for c in csv.DictReader(open(ROOT / "journal_selection" / "candidates.csv"))}
    for k in sys.argv[1:]:
        run(k, cands[k])
