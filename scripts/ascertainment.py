#!/usr/bin/env python3
"""Deviation D3 (exploratory): does the pathogen-mix component track ascertainment (isolates per population)?"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from scipy.stats import spearmanr
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "src"))
from amrproj.data import load_tidy, pathogen_counts, inclusion
ISO2 = {"AT": "AUT", "BE": "BEL", "BG": "BGR", "CY": "CYP", "CZ": "CZE", "DE": "DEU", "DK": "DNK", "EE": "EST", "EL": "GRC",
        "ES": "ESP", "FI": "FIN", "FR": "FRA", "HR": "HRV", "HU": "HUN", "IE": "IRL", "IS": "ISL", "IT": "ITA", "LI": "LIE",
        "LT": "LTU", "LU": "LUX", "LV": "LVA", "MT": "MLT", "NL": "NLD", "NO": "NOR", "PL": "POL", "PT": "PRT", "RO": "ROU",
        "SE": "SWE", "SI": "SVN", "SK": "SVK", "UK": "GBR"}
pop = json.loads((ROOT / "data/raw/worldbank_pop.json").read_text())[1]
P = {(r["countryiso3code"], int(r["date"])): r["value"] for r in pop if r["value"]}
t = load_tidy(); inc = inclusion(t); cnt = pathogen_counts(t)
cnt = cnt[inc.reindex(cnt.index).included.fillna(False).astype(bool)]
kg = pd.read_csv(ROOT / "results/revision1/A3_decomposition_R1_corrected.csv").set_index("country")  # R03-1/R03-10 fix
rows = []
for c in kg.index:
    def win(y0, y1):
        g = cnt.loc[c]; g = g[(g.index >= y0) & (g.index <= y1)]
        pops = [P.get((ISO2[c], y)) or P.get((ISO2[c], 2024)) for y in g.index]
        rate = (g.sum(axis=1).values / np.array(pops, float) * 1e5).mean()
        ent = ((g.EFA + g.EFM) / g.sum(axis=1)).mean()
        return rate, ent
    (r1, e1), (r2, e2) = win(2012, 2014), win(2023, 2025)
    rows.append(dict(country=c, isolates_per_100k_early=r1, isolates_per_100k_late=r2, log_ratio=np.log(r2 / r1),
                     enterococcal_share_change_pp=(e2 - e1) * 100, mix_pp=kg.loc[c, "mix_pp"]))
d = pd.DataFrame(rows)
out = ROOT / "results/extra"; out.mkdir(parents=True, exist_ok=True)
d.to_csv(out / "D3_ascertainment.csv", index=False)
r_asc = spearmanr(d.log_ratio, d.mix_pp); r_ent = spearmanr(d.enterococcal_share_change_pp, d.mix_pp)
def fisher_ci(r, n):
    z = np.arctanh(r); se = 1.06 / np.sqrt(n - 3)  # Spearman variance approximation (Fieller et al. 1957)
    return [float(np.tanh(z - 1.96 * se)), float(np.tanh(z + 1.96 * se))]
res = dict(n=len(d), spearman_mix_vs_ascertainment=r_asc.statistic, p_asc=r_asc.pvalue,
           ci_asc=fisher_ci(r_asc.statistic, len(d)), ci_ent=fisher_ci(r_ent.statistic, len(d)),
           spearman_mix_vs_enterococcal_change=r_ent.statistic, p_ent=r_ent.pvalue,
           median_log_ratio=float(d.log_ratio.median()), share_countries_increase=float((d.log_ratio > 0).mean()))
(out / "D3_ascertainment.json").write_text(json.dumps(res, indent=1))
print(json.dumps(res, indent=1))
