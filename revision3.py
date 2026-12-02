"""Novelty iteration 2 (D-011, deviation D6): U6 population translation, U7 carbapenem-sparing margin.
Descriptive, all included country-years, no test access. Output results/revision3/."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))
OUT = ROOT / "results" / "revision3"; OUT.mkdir(parents=True, exist_ok=True)
ISO2 = {"AT": "AUT", "BE": "BEL", "BG": "BGR", "CY": "CYP", "CZ": "CZE", "DE": "DEU", "DK": "DNK", "EE": "EST", "EL": "GRC",
        "ES": "ESP", "FI": "FIN", "FR": "FRA", "HR": "HRV", "HU": "HUN", "IE": "IRL", "IS": "ISL", "IT": "ITA", "LI": "LIE",
        "LT": "LTU", "LU": "LUX", "LV": "LVA", "MT": "MLT", "NL": "NLD", "NO": "NOR", "PL": "POL", "PT": "PRT", "RO": "ROU",
        "SE": "SWE", "SI": "SVN", "SK": "SVK", "UK": "GBR"}
pop = json.loads((ROOT / "data/raw/worldbank_pop.json").read_text())[1]
P = {(r["countryiso3code"], int(r["date"])): r["value"] for r in pop if r["value"]}
def popv(c, y):
    for yy in (y, y - 1, y - 2, 2024, 2023):
        v = P.get((ISO2[c], yy))
        if v:
            return v
base = pd.read_csv(ROOT / "results/release/A1_coverage_country_year.csv")
sp = pd.read_csv(ROOT / "results/release2/A1s_spectrum_coverage.csv")
s8 = pd.read_csv(ROOT / "results/release/S_S8_independence.csv")
st = {}
# U6
rows = []
for d, lab in ((base, "all"), (sp, "spectrum")):
    for r in d[d.regimen.isin(["R1", "R2", "R3"])].itertuples():
        pp = popv(r.country, r.year)
        rows.append(dict(estimand=lab, country=r.country, year=r.year, regimen=r.regimen, isolates=r.total_isolates,
                         pop=pp, not_cov_per100k=(1 - r.L) * r.total_isolates / pp * 1e5, not_cov_n=(1 - r.L) * r.total_isolates))
u6 = pd.DataFrame(rows); u6.to_csv(OUT / "U6_not_covered.csv", index=False)
st["U6"] = {f"{e}_{g}": dict(median_per100k=float(x.not_cov_per100k.median()), q1=float(x.not_cov_per100k.quantile(.25)),
                              q3=float(x.not_cov_per100k.quantile(.75)), total_2025=float(x[x.year == 2025].not_cov_n.sum()))
            for (e, g), x in u6.groupby(["estimand", "regimen"])}
m = base[base.regimen == "R2"].merge(s8[s8.regimen == "R2"][["country", "year", "L"]], on=["country", "year"], suffixes=("", "_ind"))
m["misclass_n"] = (m.L_ind - m.U).clip(lower=0) * m.total_isolates
st["U6_independence_misclassified"] = dict(total_2025=float(m[m.year == 2025].misclass_n.sum()), total_2012_2025=float(m.misclass_n.sum()),
                                           isolates_2025=float(m[m.year == 2025].total_isolates.sum()))
# U7
w = sp[sp.regimen.isin(["R2", "R3"])].pivot_table(index=["country", "year"], columns="regimen", values="L").dropna()
w["margin_pp"] = (w.R3 - w.R2) * 100; w["near_equiv"] = w.margin_pp <= 2
w.reset_index().to_csv(OUT / "U7_carbapenem_sparing.csv", index=False)
by = w.reset_index().groupby("year").agg(share=("near_equiv", "mean"), n=("near_equiv", "size"), median_margin=("margin_pp", "median"))
st["U7"] = dict(share_2012=float(by.loc[2012, "share"]), share_2025=float(by.loc[2025, "share"]), n_2012=int(by.loc[2012, "n"]),
                n_2025=int(by.loc[2025, "n"]), median_margin_2012=float(by.loc[2012, "median_margin"]),
                median_margin_2025=float(by.loc[2025, "median_margin"]),
                countries_2025_near_equiv=sorted(w.reset_index().query("year == 2025 and near_equiv").country.tolist()),
                n_near_2025=int(w.reset_index().query("year == 2025").near_equiv.sum()))
(OUT / "statistics.json").write_text(json.dumps(st, indent=1))
print(json.dumps(st, indent=1))
