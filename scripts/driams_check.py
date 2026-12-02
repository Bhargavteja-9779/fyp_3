#!/usr/bin/env python3
"""Deviation D5 (exploratory): isolate-level check of the Frechet/combined-indicator bounds and of independence
on DRIAMS-B (CC0; phenotypic S/I/R categories only). Input path: argv[1] = 2018_clean.csv (not committed)."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[1]
d = pd.read_csv(sys.argv[1], low_memory=False)
R = lambda s: s.eq("R")  # noqa: E731  (I counted as covered, as in the primary analysis)
rng = np.random.default_rng(20261201); out = {"source": f"DRIAMS{(sys.argv[2] if len(sys.argv) > 2 else '_B')} 2018 (Zenodo 5640517, CC0)"}; rows = []
for sp, key in (("Escherichia coli", "ECO"), ("Klebsiella pneumoniae", "KPN")):
    g = d[d.species == sp]
    both = g[g.Ceftriaxone.notna() & g.Gentamicin.notna()].reset_index(drop=True)
    all3 = both[both.Ciprofloxacin.notna()]
    a_all, b_all = R(g.Ceftriaxone[g.Ceftriaxone.notna()]).mean(), R(g.Gentamicin[g.Gentamicin.notna()]).mean()
    a3, b3 = R(all3.Ceftriaxone).mean(), R(all3.Gentamicin).mean()
    J = (R(both.Ceftriaxone) & R(both.Gentamicin)).mean(); a, b = R(both.Ceftriaxone).mean(), R(both.Gentamicin).mean()
    out[key] = dict(n_species=len(g), n_both=len(both), n_all3=len(all3), a=a, b=b, joint=J,
                    ratio_joint_indep=J / (a * b) if a * b > 0 else None,
                    mar_diff_pp=max(abs(a3 - a_all), abs(b3 - b_all)) * 100)
    n = min(100, len(both))
    for i in range(500):
        s = both.sample(n=n, random_state=int(rng.integers(1e9)))
        a, b = R(s.Ceftriaxone).mean(), R(s.Gentamicin).mean()
        J = (R(s.Ceftriaxone) & R(s.Gentamicin)).mean()
        s3 = s[s.Ciprofloxacin.notna()]
        m = (R(s3.Ceftriaxone) & R(s3.Gentamicin) & R(s3.Ciprofloxacin)).mean() if len(s3) else 0.0
        lo_u, hi_u = max(0, a + b - 1), min(a, b)
        lo_t = min(max(lo_u, m), hi_u)
        q_true = 1 - J; q_ind = 1 - a * b
        q_lo, q_hi = 1 - hi_u, 1 - lo_t
        rows.append(dict(species=key, rep=i, n=n, n_all3=len(s3), a=a, b=b, J=J, m=m, inside=(q_lo - 1e-12 <= q_true <= q_hi + 1e-12),
                         width_tight=(q_hi - q_lo) * 100, width_untight=((1 - lo_u) - q_lo) * 100,
                         err_ind=abs(q_ind - q_true) * 100, err_mid=abs((q_lo + q_hi) / 2 - q_true) * 100,
                         ind_above_U=q_ind > q_hi + 1e-12))
r = pd.DataFrame(rows)
tag = sys.argv[2] if len(sys.argv) > 2 else ""
odir = ROOT / "results" / "revision2"; r.to_csv(odir / f"U1_driams{tag}_replicates.csv", index=False)
for key, g in r.groupby("species"):
    out[key].update(inside_pct=float(g.inside.mean() * 100), width_tight_median=float(g.width_tight.median()),
                    width_untight_median=float(g.width_untight.median()), err_ind_mean=float(g.err_ind.mean()),
                    err_mid_mean=float(g.err_mid.mean()), ind_above_U_pct=float(g.ind_above_U.mean() * 100))
out["pooled"] = dict(err_ind_mean=float(r.err_ind.mean()), err_mid_mean=float(r.err_mid.mean()),
                     width_tight_median=float(r.width_tight.median()), width_untight_median=float(r.width_untight.median()),
                     inside_pct=float(r.inside.mean() * 100), n_units=int(len(r)))
(odir / f"U1_driams{tag}.json").write_text(json.dumps(out, indent=1, default=float))
print(json.dumps(out, indent=1, default=float))
