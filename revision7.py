"""Deviation D9(a): decision consequence of the independence assumption for 3GC + aminoglycoside (R2).
Descriptive, all included country-years, no test data. Output results/revision7/statistics.json."""
import json, sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parent; sys.path.insert(0, str(ROOT / "src"))
import release as R  # noqa: E402
from amrproj.data import load_tidy, inclusion  # noqa: E402
from amrproj.estimand import Options  # noqa: E402
OUT = ROOT / "results" / "revision7"; OUT.mkdir(parents=True, exist_ok=True)
t = load_tidy(); inc = inclusion(t); st = {}
for lab, opt_b, opt_i, base_file in (("all", None, Options(independence=True), "results/release/A1_coverage_country_year.csv"),
                                      ("spectrum", Options(spectrum=True), Options(spectrum=True, independence=True), "results/release2/A1s_spectrum_coverage.csv")):
    b = pd.read_csv(ROOT / base_file)
    si, _ = R.all_draws(t, opt_i, ["R2"]); ind = R.summarise(si, inc)[["country", "year", "L"]].rename(columns={"L": "IND"})
    m = b[b.regimen == "R2"].merge(ind, on=["country", "year"])
    r3 = b[b.regimen == "R3"][["country", "year", "L"]].rename(columns={"L": "L_R3"})
    m = m.merge(r3, on=["country", "year"])
    res = {}
    for thr in (0.80, 0.85, 0.90):
        k = str(int(thr * 100))
        res[k] = dict(n_ind_meets=int((m.IND >= thr).sum()),
                      n_false_meet_medianU=int(((m.IND >= thr) & (m.U < thr)).sum()),
                      n_false_meet_U975=int(((m.IND >= thr) & (m.U_hi < thr)).sum()),
                      n_countries_false_meet=int(m[(m.IND >= thr) & (m.U < thr)].country.nunique()))
    res["n"] = len(m)
    res["rank_flip"] = int(((m.IND >= m.L_R3) & (m.U < m.L_R3)).sum())
    res["false_meet_2025_90"] = sorted(m[(m.year == 2025) & (m.IND >= .9) & (m.U < .9)].country.tolist())
    res["false_meet_2025_85"] = sorted(m[(m.year == 2025) & (m.IND >= .85) & (m.U < .85)].country.tolist())
    st[lab] = res
    m.to_csv(OUT / f"decision_{lab}.csv", index=False)
(OUT / "statistics.json").write_text(json.dumps(st, indent=1))
print(json.dumps(st, indent=1))
