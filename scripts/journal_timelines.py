#!/usr/bin/env python3
"""D.3: sample received/revised/accepted dates for recent research articles from PubMed.

For each candidate journal (journal_selection/candidates.csv), search PubMed for
research-type articles published in the last 12 months, fetch XML, read History
dates (received, revised, accepted, epublish), and keep the most recent N with
both received and accepted dates. Writes timeline_samples/<key>.csv and
timeline_summary.csv. Publisher-deposited dates only; no marketing figures.
"""
import csv, sys, time
from datetime import date
from pathlib import Path
import requests
from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "journal_selection" / "timeline_samples"
EU = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
START, END = "2025/12/01", "2026/11/30"
N_KEEP = 60
EXCL = ("Review", "Editorial", "Letter", "Comment", "News", "Published Erratum",
        "Systematic Review", "Meta-Analysis", "Case Reports", "Retraction of Publication",
        "Practice Guideline", "Guideline", "Congress", "Retracted Publication")


def get(url, params, tries=5):
    for i in range(tries):
        try:
            r = requests.get(url, params=params, timeout=60)
            if r.status_code == 200:
                return r
        except requests.RequestException:
            pass
        time.sleep(2 ** i)
    raise RuntimeError(f"failed {url} {params}")


def d(node):
    if node is None:
        return None
    try:
        y = int(node.findtext("Year")); m = int(node.findtext("Month") or 1); dd = int(node.findtext("Day") or 1)
        return date(y, m, dd)
    except (TypeError, ValueError):
        return None


def sample(issn):
    term = (f'"{issn}"[IS] AND ("{START}"[dp] : "{END}"[dp]) AND journal article[pt]')
    ids = get(EU + "esearch.fcgi", {"db": "pubmed", "term": term, "retmax": 400,
                                    "sort": "pub_date", "retmode": "json"}).json()["esearchresult"]["idlist"]
    rows = []
    for i in range(0, len(ids), 100):
        time.sleep(0.4)
        x = etree.fromstring(get(EU + "efetch.fcgi", {"db": "pubmed", "id": ",".join(ids[i:i+100]), "retmode": "xml"}).content)
        for art in x.findall("PubmedArticle"):
            pts = [p.text for p in art.findall(".//PublicationTypeList/PublicationType")]
            if any(p in EXCL for p in pts):
                continue
            hist = {p.get("PubStatus"): d(p) for p in art.findall(".//History/PubMedPubDate")}
            rec, acc = hist.get("received"), hist.get("accepted")
            if not (rec and acc) or acc < rec:
                continue
            doi = next((a.text for a in art.findall(".//ArticleIdList/ArticleId") if a.get("IdType") == "doi"), "")
            rows.append({"pmid": art.findtext(".//PMID"), "doi": doi, "article_type": ";".join(pts),
                         "received": rec.isoformat(), "revised": (hist.get("revised") or "") and hist["revised"].isoformat(),
                         "accepted": acc.isoformat(), "epublish": (hist.get("pubmed") or "") and hist["pubmed"].isoformat(),
                         "days_sub_to_acc": (acc - rec).days})
    rows.sort(key=lambda r: r["accepted"], reverse=True)
    return len(ids), rows[:N_KEEP]


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    keys = sys.argv[1:]
    for c in csv.DictReader(open(ROOT / "journal_selection" / "candidates.csv")):
        if keys and c["key"] not in keys:
            continue
        n_found, rows = sample(c["issn"])
        with open(OUT / f"{c['key']}.csv", "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["pmid", "doi", "article_type", "received", "revised", "accepted", "epublish", "days_sub_to_acc"])
            w.writeheader(); w.writerows(rows)
        print(c["key"], n_found, len(rows), flush=True)


if __name__ == "__main__":
    main()
