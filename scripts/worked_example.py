#!/usr/bin/env python3
"""R06-7: Supplementary Material 3, a worked numeric example of the bounds for one country-year (point estimates)
and a CSV template. Values are read from the EARS-Net export; nothing is typed by hand."""
import sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT / "src"))
from amrproj.data import load_tidy, pathogen_counts
C, Y = "AT", 2025
t = load_tidy(); g = t[(t.country == C) & (t.year == Y)]; n = pathogen_counts(t).loc[(C, Y)]
d = {(r.pathogen, r.group): r for r in g.itertuples()}
w = n / n.sum()
lines = [f"# Supplementary Material 3. Worked example: 3GC plus aminoglycoside (R2), {C} {Y} (point estimates)", "",
         "Step 1. Pathogen shares w_k = n_k / sum n (largest tested count per pathogen):", "",
         "| Pathogen | n_k | w_k |", "|---|---|---|"] + [f"| {k} | {int(n[k])} | {w[k]:.4f} |" for k in n.index] + [""]
def r(p, grp):
    x = d[(p, grp)]; return x.R / x.N, int(x.R), int(x.N)
lines += ["Step 2. Resistance proportions (R/N) for the agents of R2:", "", "| Pathogen | 3GC R/N | AG R/N | combined (3GC+FQ+AG) R/N |", "|---|---|---|---|"]
cov_lo = cov_hi = 0.0; detail = []
for p in ("ECO", "KPN"):
    a, ra, na = r(p, "3GC"); b, rb, nb = r(p, "AG"); m, rm, nm = r(p, "COMB")
    lines.append(f"| {p} | {ra}/{na} = {a:.4f} | {rb}/{nb} = {b:.4f} | {rm}/{nm} = {m:.4f} |")
    jlo = max(0, a + b - 1, m); jhi = min(a, b)
    detail.append(f"- {p}: joint resistance in [max(0, a+b-1, m), min(a, b)] = [{jlo:.4f}, {jhi:.4f}]; coverage q in [{1 - jhi:.4f}, {1 - jlo:.4f}]; independence gives 1 - ab = {1 - a * b:.4f}")
    cov_lo += w[p] * (1 - jhi); cov_hi += w[p] * (1 - jlo)
for p in ("PAE", "ACI"):
    b, rb, nb = r(p, "AG"); detail.append(f"- {p}: 3GC intrinsically inactive, so q = 1 - R(AG) = {1 - b:.4f}"); cov_lo += w[p] * (1 - b); cov_hi += w[p] * (1 - b)
a, ra, na = r("SAU", "MRSA"); detail.append(f"- SAU: q = 1 - R(MRSA) = {1 - a:.4f} (aminoglycoside not counted)"); cov_lo += w["SAU"] * (1 - a); cov_hi += w["SAU"] * (1 - a)
a, ra, na = r("SPN", "PEN"); detail.append(f"- SPN: q in [1 - R(penicillin), 1] = [{1 - a:.4f}, 1]"); cov_lo += w["SPN"] * (1 - a); cov_hi += w["SPN"]
detail.append("- EFA, EFM: not covered by 3GC or aminoglycoside (q = 0)")
lines += ["", "Step 3. Pathogen-level coverage:", ""] + detail + ["", f"Step 4. Coverage bounds: L = sum w_k q_k(lower) = {cov_lo:.4f}; U = {cov_hi:.4f}.",
          "The published estimates use posterior medians of 4,000 Monte Carlo draws and differ slightly from these point values.", "",
          "A template for any country-year is provided as supplementary/SM3_template.csv (one row per pathogen; columns as in Step 2)."]
(ROOT / "supplementary" / "SM3_worked_example.md").write_text("\n".join(lines) + "\n")
pd.DataFrame({"pathogen": list(n.index), "n_isolates": "", "R_3GC": "", "N_3GC": "", "R_AG": "", "N_AG": "", "R_combined_3GC_FQ_AG": "",
              "N_combined": "", "R_carbapenem": "", "N_carbapenem": "", "R_MRSA": "", "N_MRSA": "", "R_penicillin": "", "N_penicillin": "",
              "R_vancomycin": "", "N_vancomycin": ""}).to_csv(ROOT / "supplementary" / "SM3_template.csv", index=False)
print("\n".join(lines[-6:]))
