"""R04-1: re-score development for B1-B3 with the corrected error-sd estimator (development data only:
internal countries, years <= 2022). Writes results/dev_fix_summary.csv and results/dev_fix_best.json."""
import json, sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT / "src"))
from amrproj.data import load_tidy  # noqa: E402
from amrproj import evaluate as ev  # noqa: E402
internal = (ROOT / "data/splits/internal_countries.txt").read_text().split()
t = load_tidy(); t = t[t.country.isin(internal) & (t.year <= 2022)]
assert t.year.max() <= 2022
obs = pd.read_csv(ROOT / "results/dev_observed.csv")
series = {r: ev.l_series(obs, r) for r in ["R1", "R2", "R3"]}
cl = {r: ev.cases(series[r], internal, [2016, 2017, 2018, 2019], (1, 2, 3), 2022) for r in series}
rows = []
for m, cfgs in (("B1", [{}]), ("B2", [{}]), ("B3", [{"window": w} for w in (4, 5, 6)])):
    for cfg in cfgs:
        df = ev.run_direct(m, series, cl, internal, cfg)
        for reg, g in df.groupby("regimen"):
            rows.append(dict(model=m, cfg=json.dumps(cfg), regimen=reg, n=len(g), crps=g.crps.mean(), cov95=g.cov95.mean()))
fx = pd.DataFrame(rows); fx.to_csv(ROOT / "results/dev_fix_summary.csv", index=False)
old = pd.read_csv(ROOT / "results/dev_summary.csv")
oth = old[old.model.isin(["B4", "B5", "B6", "P"]) & (old.regimen == "R1")].sort_values("crps").groupby("model").head(1)
allr1 = pd.concat([fx[fx.regimen == "R1"].sort_values("crps").groupby("model").head(1), oth[["model", "cfg", "regimen", "n", "crps", "cov95"]]])
allr1 = allr1.sort_values("crps"); print(allr1.to_string(index=False))
best = allr1[allr1.model.isin(["B1", "B2", "B3", "B4", "B5", "B6"])].iloc[0]
json.dump(dict(best_dev_baseline=best.model, best_dev_crps=float(best.crps), table=allr1.to_dict(orient="records")),
          open(ROOT / "results/dev_fix_best.json", "w"), indent=1, default=str)
