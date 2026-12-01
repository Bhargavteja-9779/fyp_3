#!/usr/bin/env python3
"""E.1 logged literature search: PubMed esearch + esummary; appends to literature/search_log.csv.
Usage: python scripts/lit_search.py "<label>" "<pubmed query>" [n_top]"""
import csv, sys, time, datetime
from pathlib import Path
import requests
ROOT = Path(__file__).resolve().parents[1]
EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
LOG = ROOT / "literature" / "search_log.csv"


def get(url, params):
    for i in range(5):
        try:
            j = requests.get(url, params=params, timeout=60).json()
            if "error" not in j:
                return j
        except Exception:
            pass
        time.sleep(2 + 2 * i)
    raise RuntimeError(url)


def main():
    label, q = sys.argv[1], sys.argv[2]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 15
    r = get(EU + "esearch.fcgi", {"db": "pubmed", "term": q, "retmax": n, "retmode": "json", "sort": "relevance"})["esearchresult"]
    ids = r["idlist"]; hits = []
    if ids:
        time.sleep(0.5)
        s = get(EU + "esummary.fcgi", {"db": "pubmed", "id": ",".join(ids), "retmode": "json"})["result"]
        for i in ids:
            d = s[i]; doi = next((a["value"] for a in d.get("articleids", []) if a["idtype"] == "doi"), "")
            hits.append(f"{i}|{d.get('pubdate','')[:4]}|{d.get('source','')}|{doi}|{d.get('title','')}")
    new = not LOG.exists()
    with open(LOG, "a", newline="") as f:
        w = csv.writer(f)
        if new:
            w.writerow(["date_utc", "label", "database", "query", "n_hits", "top_hits"])
        w.writerow([datetime.datetime.now(datetime.UTC).strftime("%FT%TZ"), label, "PubMed", q, r["count"], " || ".join(hits)])
    print(f"[{label}] n={r['count']}")
    for h in hits:
        print("  ", h[:230])


if __name__ == "__main__":
    main()
