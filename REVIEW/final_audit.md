# Final consistency audit (K.1), 2026-12-09

Claim -> evidence -> analysis -> table/figure -> citation. All numbers enter the manuscript only via results/numbers.json (check_numbers: 426 numbers, 0 untraced; strict source mode).

| Claim (manuscript) | Evidence file | Analysis / script | Table / Figure | Key citations |
|---|---|---|---|---|
| Joint 3GC-AG resistance in E. coli is a median 3.8 times the independence value (lower 95% limit > 1 in 96.2%) | results/revision*/U5 outputs via numbers.json (U5.ECO.*) | dependence ratio m/(ab) (2.3) | 3.1 text | chang2015; lehtinen2019 |
| Independence exceeds U by a median of 2.0 percentage points; MC lower limit > 0 in 88.7% of country-years | results/release S8 and IE.* in numbers.json | S8 independence reference; paired Monte Carlo (2.4) | Figure 2; Table 5 (S8 row) | manski2003; fan2017 |
| Combined indicator narrows median bound width from 7.2 to 2.4 percentage points | U2.* | Fréchet vs tightened bounds (2.3) | Table 2 | manski2003; fan2017 |
| Decision consequences: 34 of 246 country-years falsely "meet" 90%; 118 rank flips vs carbapenem (exploratory, D9) | results/revision7 (DC.*) | D9 | 3.1 text | - |
| Isolate-level checks confirm dependence; midpoint more accurate than independence, L alone not (E. coli) | results/revision2 U1_driams*, results/revision8 | D5, D9 (driams_check.py) | Supplementary Table S3 | weis2022 |
| Result robust to AG I-as-R, annual breakdown, conservative m, LOO, size restriction | results/revision8, revision10, review_controls | revision8.py, revision10.py, r07_controls.py | Table 5; Supplementary Table S13 | - |
| Coverage levels (67.2% 3GC ... 97.1% carbapenem+vancomycin), rule-dependent (S13: 51.0%) | release A1, revision1 | A1 (2.2) | Table 2; Figure 3 | leclercq2013; wong2016 |
| Change and decomposition unstable across windows/spectra | revision5/6 DV.*, D3.* | Kitagawa (2.5) | Figures 4-5; Supplementary Tables S4-S5 | kitagawa1955 |
| Pre-registered rule hypothesis degenerate; spectrum agreement threshold/spectrum dependent; coverage rule adds no flags beyond a multi-pathogen rule | release H1, release2 A4s, revision8, revision9 | A4, D2, D7 | Table 3; Figure 6; Supplementary Tables S12, Figure S1 | auzin2022 |
| Forecasting: persistence nominally better than P; criterion not met | release A5, dev_fix, revision8 | 2.7 | Table 4; Figures 7-8 | gneiting2007; holm1979 |

Consistency checks performed:
- Title, abstract and conclusions were narrowed to the cephalosporin-aminoglycoside combination (R13-1).
- The abstract states the base of each number and labels exploratory results (R13-2).
- Methods equations (2.2-2.3) match src/amrproj/estimand.py (_union, pathogen_q), as checked by R04.
- Deviations D1-D9 are dated in SM1 and listed in 2.8.
- The test-access log has 3 entries, matching 2.8. Archived re-analyses are listed in results/archived_reanalysis_log.csv.
- Figure numbering follows the order of the text (Figures 1-8); legends state the base and n.

Reproducibility (K.2): an independent clean-clone reproduction (review_R08.md) regenerated every table, figure, numbers.json and the rendered manuscript identically; pytest 18/18; verify_state OK.
