#!/usr/bin/env python3
"""B.8: verify every reference DOI against Crossref; write verification.csv and refs_formatted.json (Vancouver)."""
import csv, datetime, json, time
from pathlib import Path
import requests, yaml
ROOT = Path(__file__).resolve().parents[1]
REF = ROOT / "manuscript" / "references"


ISO_ABBR = {"Journal of the American Statistical Association": "J Am Stat Assoc", "Journal of Econometrics": "J Econom",
            "Eurosurveillance": "Euro Surveill", "Euro Surveillance": "Euro Surveill"}
BOOK_CITY = {"10.1007/b97478": "New York"}  # Springer-Verlag New York (Manski 2003, Springer Series in Statistics)


def nlm_abbrev(doi):
    """NLM journal abbreviation from PubMed (esummary 'source') for a DOI, or None."""
    try:
        eu = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
        ids = requests.get(eu + "esearch.fcgi", params={"db": "pubmed", "term": f"{doi}[doi]", "retmode": "json"}, timeout=30).json()["esearchresult"]["idlist"]
        time.sleep(0.4)
        if len(ids) == 1:
            return requests.get(eu + "esummary.fcgi", params={"db": "pubmed", "id": ids[0], "retmode": "json"}, timeout=30).json()["result"][ids[0]]["source"]
    except Exception:
        return None
    return None


def vancouver(m):
    au = m.get("author", [])
    names = [f"{a.get('family','')} {''.join(x[0] for x in a.get('given','').replace('-', ' ').split() if x)}".strip() for a in au]
    if not names and m.get("editor"):
        names = [f"{a.get('family','')} {''.join(x[0] for x in a.get('given','').split() if x)}" for a in m["editor"]]
    if not names:
        try:
            w = requests.get(f"https://api.openalex.org/works/doi:{m['DOI']}", timeout=30).json()
            names = [x["author"]["display_name"].split()[-1] + " " + "".join(p[0] for p in x["author"]["display_name"].split()[:-1])
                     for x in w.get("authorships", [])]
        except Exception:
            pass
    names = [n for n in names if n.strip() and "*" not in n]
    a = ", ".join(names[:6]) + (", et al" if len(names) > 6 else "")
    y = (m.get("published-print") or m.get("published-online") or m.get("issued"))["date-parts"][0][0]
    j = (nlm_abbrev(m["DOI"]) or (m.get("short-container-title") or m.get("container-title") or [""])[0]).replace(".", "")
    j = ISO_ABBR.get(j, j)  # R09-18: ISO/NLM abbreviations for journals without a PubMed record
    t = m["title"][0].rstrip(".*").replace("*", "")
    vol, iss, pg = m.get("volume", ""), m.get("issue", ""), m.get("page", "") or m.get("article-number", "")
    if m.get("type") == "book":
        loc = (m.get("publisher-location") or BOOK_CITY.get(m["DOI"].lower(), ""))
        return f"{a}. {t}. {loc + ': ' if loc else ''}{m.get('publisher','')}; {y}. doi: {m['DOI']}"
    tail = f"{y}" + (f";{vol}" if vol else "") + (f"({iss})" if iss else "") + (f":{pg}" if pg else "")
    return f"{a}. {t}. {j}. {tail}. doi: {m['DOI']}"


def main():
    refs = yaml.safe_load((REF / "refs.yaml").read_text())
    out, fmt = [], {}
    for k, doi in refs.items():
        m = None
        if str(doi).startswith("openalex:"):
            w = requests.get(f"https://api.openalex.org/works/{doi.split(':', 1)[1]}", timeout=30).json()
            b = w["biblio"]; au = [a["author"]["display_name"] for a in w["authorships"]]
            last = [x.split()[-1] + " " + "".join(p[0] for p in x.split()[:-1]) for x in au]
            src = w["primary_location"]["source"]
            try:
                abbr = requests.get(f"https://api.openalex.org/sources/{src['id'].split('/')[-1]}", timeout=30).json().get("abbreviated_title")
            except Exception:
                abbr = None
            fmt[k] = (f"{', '.join(last)}. {w['title'].rstrip('.')}. {(abbr or src['display_name']).replace('.', '')}. "
                      f"{w['publication_year']};{b['volume']}:{b['first_page']}-{b['last_page']}.")
            out.append(dict(key=k, doi=doi, verified=True, source="OpenAlex (no DOI registered)", title=w["title"],
                            first_author=last[0].split()[0] if last else "", year=w["publication_year"], retracted=False,
                            checked_utc=datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds")))
            continue
        for i in range(4):
            try:
                r = requests.get(f"https://api.crossref.org/works/{doi}", timeout=30)
                if r.status_code == 200:
                    m = r.json()["message"]; break
                if r.status_code == 404:
                    break
            except requests.RequestException:
                pass
            time.sleep(2 * (i + 1))
        ok = m is not None
        out.append(dict(key=k, doi=doi, verified=ok, source="Crossref api.crossref.org/works",
                        title=m["title"][0] if ok else "", first_author=(m.get("author") or [{}])[0].get("family", "") if ok else "",
                        year=(m.get("issued") or {}).get("date-parts", [[None]])[0][0] if ok else "",
                        retracted=bool(ok and any("retract" in (u.get("update-type") or "") for u in m.get("update-to", []))),
                        checked_utc=datetime.datetime.now(datetime.UTC).isoformat(timespec="seconds")))
        if ok:
            fmt[k] = vancouver(m)
        time.sleep(0.2)
    with open(REF / "verification.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
    (REF / "refs_formatted.json").write_text(json.dumps(fmt, indent=1))
    bad = [o["key"] for o in out if not o["verified"]]
    print(len(out), "refs;", len(bad), "unverified", bad)


if __name__ == "__main__":
    main()
