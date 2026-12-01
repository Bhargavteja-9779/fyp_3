"""Novelty iteration 1 (D-010), EARS-Net side: U2 tightening value, U5 co-resistance dependence indicator,
U3 worked 2025 decision table. Descriptive, all years, no test access. Output results/revision2/."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT / "src"))
from amrproj.data import load_tidy, pathogen_counts, inclusion  # noqa: E402
import amrproj.estimand as E  # noqa: E402
OUT = ROOT / "results" / "revision2"; OUT.mkdir(parents=True, exist_ok=True)
t = load_tidy(); inc = inclusion(t); cnt = pathogen_counts(t); incl = set(inc[inc.included].index)
st = {}
# U2: widths without the combined-resistance tightening (drop COMB rows) vs with
rows = []
for (c, y), cell in t[t.year.between(2012, 2025)].groupby(["country", "year"]):
    if (c, y) not in incl:
        continue
    counts = cnt.loc[(c, y)].to_dict()
    a, _, _ = E.coverage_draws(cell, counts, np.random.default_rng([1, y]), 2000, None, ("R2", "R6"))
    b, _, _ = E.coverage_draws(cell[cell.group != "COMB"], counts, np.random.default_rng([1, y]), 2000, None, ("R2", "R6"))
    for r in ("R2", "R6"):
        rows.append(dict(country=c, year=y, regimen=r, width_tight=np.median(a[r][1]) - np.median(a[r][0]),
                         width_untight=np.median(b[r][1]) - np.median(b[r][0])))
w = pd.DataFrame(rows); w.to_csv(OUT / "U2_widths.csv", index=False)
st["U2"] = {r: dict(median_tight_pp=float(g.width_tight.median() * 100), median_untight_pp=float(g.width_untight.median() * 100),
                    share_untight_gt10=float((g.width_untight > .1).mean()), share_tight_gt10=float((g.width_tight > .1).mean()))
            for r, g in w.groupby("regimen")}
# U5: dependence ratio m / (a*b) for 3GC & AG (lower bound of joint / independence joint)
rng = np.random.default_rng(20261201); rows = []
for (c, y), g in t[t.pathogen.isin(["ECO", "KPN"]) & t.year.between(2012, 2025)].groupby(["country", "year"]):
    if (c, y) not in incl:
        continue
    for p in ("ECO", "KPN"):
        d = {a.group: a for a in g[g.pathogen == p].itertuples()}
        if not {"3GC", "AG", "COMB"} <= set(d):
            continue
        dr = lambda x: rng.beta(x.R + .5, x.N - x.R + .5, 2000)  # noqa: E731
        ratio = dr(d["COMB"]) / (dr(d["3GC"]) * dr(d["AG"]))
        rows.append(dict(country=c, year=y, pathogen=p, ratio=np.median(ratio), lo=np.percentile(ratio, 2.5), hi=np.percentile(ratio, 97.5)))
dep = pd.DataFrame(rows); dep.to_csv(OUT / "U5_dependence_ratio.csv", index=False)
tr = dep.groupby(["pathogen", "year"]).ratio.median().unstack(0)
st["U5"] = {p: dict(median_ratio=float(g.ratio.median()), q1=float(g.ratio.quantile(.25)), q3=float(g.ratio.quantile(.75)),
                    share_lo_gt1=float((g.lo > 1).mean()), n=len(g),
                    median_2012=float(tr.loc[2012, p]), median_2025=float(tr.loc[2025, p])) for p, g in dep.groupby("pathogen")}
# U3: 2025 decision table (spectrum-restricted lower bounds)
sp = pd.read_csv(ROOT / "results/release2/A1s_spectrum_coverage.csv")
d25 = sp[sp.year == 2025].pivot(index="country", columns="regimen", values="L")[["R1", "R2", "R3", "R4", "R5"]]
eco = t[(t.pathogen == "ECO") & (t.group == "3GC") & (t.year == 2025)].set_index("country")
d25["ECO_3GC_R_pct"] = (eco.R / eco.N * 100).reindex(d25.index)
d25["coverage_rule_3GC_ok"] = d25.R1 >= .90
d25["ecoli_rule_3GC_ok"] = d25.ECO_3GC_R_pct <= 10
d25["regimens_ge90"] = d25[["R1", "R2", "R3", "R4", "R5"]].apply(lambda r: ",".join(k for k, v in r.items() if v >= .9), axis=1)
d25.round(3).to_csv(OUT / "U3_decision_2025.csv")
st["U3"] = dict(n_countries=int(len(d25)), n_3GC_ok_coverage=int(d25.coverage_rule_3GC_ok.sum()),
                n_3GC_ok_ecoli=int(d25.ecoli_rule_3GC_ok.sum()),
                n_disagree=int((d25.coverage_rule_3GC_ok != d25.ecoli_rule_3GC_ok).sum()),
                n_no_regimen_ge90_except_R5=int((~(d25[["R1", "R2", "R3", "R4"]] >= .9).any(axis=1)).sum()),
                n_R3_ge90=int((d25.R3 >= .9).sum()), n_R2_ge90=int((d25.R2 >= .9).sum()))
(OUT / "statistics.json").write_text(json.dumps(st, indent=1))
print(json.dumps(st, indent=1))
