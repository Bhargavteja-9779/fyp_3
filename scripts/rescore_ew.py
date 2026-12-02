#!/usr/bin/env python3
"""R04-8 / R04-5 / R04-19: re-score archived release-3 early-warning predictions (no new forecasts):
net benefit for P and probabilistic persistence, calibration slope bootstrap CI, lead time for NEW crossings only;
plus R04-15 draw-level clamp frequency of the combined-indicator tightening."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "src"))
out = {}
e = pd.read_csv(ROOT / "results/release3/A6_spectrum_R1.csv")
sp = pd.read_csv(ROOT / "results/release2/A1s_spectrum_coverage.csv").query("regimen == 'R1'").set_index(["country", "year"]).L
for s, g in e.groupby("set"):
    nb = {}
    for pt in (0.1, 0.2, 0.3, 0.4, 0.5):
        r = {}
        for m in ("pP", "pB1"):
            pred = g[m] >= pt; tp = (pred & (g.event == 1)).sum(); fp = (pred & (g.event == 0)).sum(); n = len(g)
            r[m] = float(tp / n - fp / n * pt / (1 - pt))
        r["all"] = float(g.event.mean() - (1 - g.event.mean()) * pt / (1 - pt)); nb[str(pt)] = r
    import statsmodels.api as sm
    rng = np.random.default_rng(20261201); groups = {c: x for c, x in g.groupby("country")}; cs = list(groups); sl = []
    for _ in range(1000):
        b = pd.concat([groups[c] for c in rng.choice(cs, len(cs))])
        if b.event.nunique() < 2:
            continue
        lp = np.log(b.pP / (1 - b.pP))
        try:
            sl.append(sm.GLM(b.event, sm.add_constant(lp), family=sm.families.Binomial()).fit().params.iloc[1])
        except Exception:
            pass
    sl = np.array(sl); sl = sl[np.isfinite(sl)]
    out[s] = dict(net_benefit=nb, cal_slope_ci=[float(np.percentile(sl, 2.5)), float(np.percentile(sl, 97.5))] if len(sl) > 50 else None)
# lead time for new crossings: countries above 90% at origin 2022 that later fell below
new = []
for c, g in e.groupby("country"):
    if sp.get((c, 2022), 1) >= 0.9 and (g.event == 1).any():
        fe = g[g.event == 1].target.min(); al = g[(g.pP >= .5) & (g.origin < fe)].origin
        new.append(dict(country=c, first_event=int(fe), lead=int(fe - al.min()) if len(al) else None))
out["lead_new_crossings"] = new
(ROOT / "results/release3/rescore.json").write_text(json.dumps(out, indent=1))
# R04-15 draw-level clamp frequency
from amrproj.data import load_tidy, inclusion
t = load_tidy(); inc = set(inclusion(t).query("included").index); rng = np.random.default_rng(1); fr = []
for (c, y), g in t[t.pathogen.isin(["ECO", "KPN"])].groupby(["country", "year"]):
    if (c, y) not in inc:
        continue
    for p in ("ECO", "KPN"):
        d = {a.group: a for a in g[g.pathogen == p].itertuples()}
        if {"3GC", "AG", "COMB"} <= set(d):
            b = lambda x: rng.beta(x.R + .5, x.N - x.R + .5, 4000)  # noqa: E731
            fr.append(float((b(d["COMB"]) > np.minimum(b(d["3GC"]), b(d["AG"]))).mean()))
fr = np.array(fr)
json.dump(dict(cells=len(fr), median_clamp_freq=float(np.median(fr)), share_cells_gt5pct=float((fr > .05).mean()), max=float(fr.max())),
          open(ROOT / "results/revision6/clamp.json", "w"), indent=1)
print(json.dumps(out["lead_new_crossings"]), out["internal"]["cal_slope_ci"], open(ROOT / "results/revision6/clamp.json").read())
