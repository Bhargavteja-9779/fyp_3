"""Revision 9 (round-2 responses R05-8, R07-3): descriptive re-analyses of development-era EARS-Net aggregates;
no test forecasting, no new access to locked predictions. Output results/revision9/."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT / "src"))
import release as R  # noqa: E402
import amrproj.estimand as E  # noqa: E402
from amrproj.data import load_tidy, pathogen_counts, inclusion  # noqa: E402
from amrproj.forecast import stable_id  # noqa: E402
OUT = ROOT / "results" / "revision9"; OUT.mkdir(parents=True, exist_ok=True)
t = load_tidy(); inc = inclusion(t); cnt = pathogen_counts(t); incl = sorted(inc[inc.included].index); st = {}

# (1) R07-3: threshold x spectrum grid for the coverage rule vs the E. coli 10% rule (R1, spectrum-restricted L)
SPECTRA = {"ECO+KPN+SAU+SPN (D2)": ["ECO", "KPN", "SAU", "SPN"], "ECO+KPN+SAU": ["ECO", "KPN", "SAU"],
           "ECO+KPN": ["ECO", "KPN"], "six-pathogen base": ["ECO", "KPN", "PAE", "ACI", "SAU", "SPN"]}
orig = E.SPECTRUM["R1"]; rows = []
for name, sp in SPECTRA.items():
    E.SPECTRUM["R1"] = sp; obs = []
    for c, y in incl:
        cell = t[(t.country == c) & (t.year == y)]
        r, _, _ = E.coverage_draws(cell, cnt.loc[(c, y)].to_dict(), np.random.default_rng([20261203, stable_id(c), y]), 4000,
                                   E.Options(spectrum=True), ("R1",))
        obs.append(dict(country=c, year=y, regimen="R1", L=float(np.median(r["R1"][0]))))
    obs = pd.DataFrame(obs)
    for th in (85, 90, 95):
        a = R.agreement(R.flags(obs, t, thr_cov=th / 100), B=1000)
        rows.append(dict(spectrum=name, threshold=th, below=round(float((obs.L < th / 100).mean()) * 100, 1),
                         kappa=round(float(a["kappa"]), 2), discordance=round(float(a["discordance"]) * 100, 1)))
E.SPECTRUM["R1"] = orig
g = pd.DataFrame(rows); g.to_csv(OUT / "rule_grid.csv", index=False)
st["grid_kappa_range"] = [float(g.kappa.min()), float(g.kappa.max())]

# (2) R05-8: pathogen weights from the smallest instead of the largest tested count (point L, all-pathogen R1 and R3)
nongc = t[t.group != "COMB"]
wmin = nongc.groupby(["country", "year", "pathogen"]).N.min().unstack().fillna(0)
res = {}
for reg in ("R1", "R3"):
    d = []
    for c, y in incl:
        cell = t[(t.country == c) & (t.year == y)]
        for kind, w in (("max", cnt.loc[(c, y)].to_dict()), ("min", wmin.loc[(c, y)].reindex(cnt.columns).fillna(0).to_dict())):
            r, _, _ = E.coverage_draws(cell, w, np.random.default_rng([20261203, stable_id(c), y]), 1000, E.Options(), (reg,))
            d.append(dict(country=c, year=y, kind=kind, L=float(np.median(r[reg][0]))))
    d = pd.DataFrame(d).pivot_table(index=["country", "year"], columns="kind", values="L")
    diff = (d["min"] - d["max"]) * 100
    res[reg] = dict(median_max=float(d["max"].groupby("country").median().median() * 100),
                    median_min=float(d["min"].groupby("country").median().median() * 100),
                    abs_diff_median=float(diff.abs().median()), abs_diff_p95=float(diff.abs().quantile(.95)))
st["weights_min"] = res
st["weights_min_decomp_mixdom"] = "18 of 28 (scripts/r05_controls.py, 'weights=min N across groups')"
(OUT / "statistics.json").write_text(json.dumps(st, indent=1))
print(g.to_string(index=False)); print(json.dumps(res, indent=1))
