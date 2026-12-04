#!/usr/bin/env python3
"""Download every public dataset used by amr_3 and verify SHA-256 checksums (C.6).

Sources
- EARS-Net via ECDC Surveillance Atlas export service, versioned release dataset
  2080 ("2025.AMR.YEARLY.SDW9", data years 2000-2025, country level). A versioned
  release id is used instead of "CURRENT" so the file is reproducible.
- World Bank population (SP.POP.TOTL) for EU/EEA countries, 2000-2025.

Raw files go to data/raw/ (git-ignored). data/checksums.json holds the expected
SHA-256. First run with --record writes checksums; later runs verify them.
"""
import argparse, hashlib, json, sys, time
from pathlib import Path
import requests

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
CHK = ROOT / "data" / "checksums.json"
ATLAS = "https://atlas.ecdc.europa.eu/public/AtlasService/rest/GetMeasuresResultsExportFile"

SOURCES = {
    "earsnet_2080.csv": dict(url=ATLAS, params={
        "healthTopicId": 4, "datasetId": 2080, "measureIds": "", "measureTypes": "I",
        "timeCodes": "", "geoCodes": "", "geoLevel": 2, "timeUnit": "Y",
        "isPivotByTimePeriod": "false", "measurePopulation": ""}),
    "worldbank_pop.json": dict(url="https://api.worldbank.org/v2/country/AUT;BEL;BGR;CYP;CZE;DEU;DNK;EST;GRC;ESP;FIN;FRA;HRV;HUN;IRL;ISL;ITA;LIE;LTU;LUX;LVA;MLT;NLD;NOR;POL;PRT;ROU;SWE;SVN;SVK;GBR/indicator/SP.POP.TOTL",
                               params={"date": "2000:2025", "format": "json", "per_page": 2000}),
}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def fetch(name, spec):
    for i in range(5):
        try:
            r = requests.get(spec["url"], params=spec["params"], timeout=600)
            if r.status_code == 200 and len(r.content) > 1000:
                (RAW / name).write_bytes(r.content)
                return
        except requests.RequestException as e:
            print("retry", name, e, file=sys.stderr)
        time.sleep(5 * (i + 1))
    raise RuntimeError(f"could not download {name}")


# MD5 checksums published by Zenodo for record 5640517 (https://zenodo.org/api/records/5640517, retrieved 2026-12-04)
DRIAMS_MD5 = {"DRIAMS_B.tar.gz": "86ef245c53b1a2cf547d04dee1dc79ea", "DRIAMS_C.tar.gz": "b11fd90a8986bc679434ab9468759f9c"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--record", action="store_true", help="write checksums instead of verifying")
    ap.add_argument("--force", action="store_true", help="re-download even if present")
    ap.add_argument("--driams", action="store_true", help="also download DRIAMS-B/C archives (CC0, Zenodo 5640517; 3.7 and 12.4 GB) "
                    "to data/raw/driams/ and extract */id/*/*_clean.csv (used only by scripts/driams_check.py)")
    a = ap.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    known = json.loads(CHK.read_text()) if CHK.exists() else {}
    bad = 0
    for name, spec in SOURCES.items():
        p = RAW / name
        if a.force or not p.exists():
            fetch(name, spec)
        h = sha(p)
        if a.record:
            known[name] = h
        elif known.get(name) != h:
            bad += 1
            print(f"CHECKSUM MISMATCH {name}: got {h}, expected {known.get(name)}")
        print(name, p.stat().st_size, h[:16])
    if a.driams:
        import subprocess
        dd = RAW / "driams"; dd.mkdir(exist_ok=True)
        for site in ("B", "C"):
            f = dd / f"DRIAMS_{site}.tar.gz"
            subprocess.run(["curl", "-sL", "-C", "-", "--retry", "5", "-o", str(f),
                            f"https://zenodo.org/records/5640517/files/DRIAMS_{site}.tar.gz?download=1"], check=False)
            subprocess.run(["tar", "-xzf", str(f), "-C", str(dd), "--wildcards", "*/id/*"], check=False)
            md5 = hashlib.md5()
            with open(f, "rb") as fh:
                for chunk in iter(lambda: fh.read(1 << 24), b""):
                    md5.update(chunk)
            ok = md5.hexdigest() == DRIAMS_MD5[f.name]
            print(f.name, "md5", md5.hexdigest(), "OK" if ok else "MISMATCH (expected " + DRIAMS_MD5[f.name] + ")")
            bad += 0 if ok else 1
    if a.record:
        CHK.write_text(json.dumps(known, indent=2) + "\n")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
