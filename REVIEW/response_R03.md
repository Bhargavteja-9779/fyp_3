# Response to R03 (author mode)

Changes are in commit a4a3689 and later (see git log). Status column is the authors' proposal; issues are closed only by the independent verifier.

| ID | Response | Location | Proposed status |
|---|---|---|---|
| R03-1 | Bug fixed: Kitagawa restricted to included country-years, with Monte Carlo UIs (revision1.py); Figure 4 regenerated. Mix dominant in 19/28 countries (unchanged count), FR corrected. | 3.3; Fig 4; results/revision1 | fixed |
| R03-2 | Corrected: excess over U median 2.1 pp, max 8.2; 95.4% above median U and 76.4% above the 97.5th percentile; 5 of 832 empty point sets reported. | 3.2; Abstract | fixed |
| R03-3 | Overdispersion-inflated intervals reported (phi 1.9; declines 13, rises 8); A2 for other regimens reported; limitation stated. | 2.4; 3.3 | fixed (new analysis) |
| R03-4 | D2 discordance stated as inconclusive under the prereg rule; kappa called substantial; 18 of 46 discordant country-years have UIs straddling 90%; 14 countries. | 3.4 | fixed |
| R03-5 | Probabilities smoothed; calibration-in-the-large and slope reported; CIs for Brier/AUROC differences; probabilistic persistence comparator (D4); AUROC shown with three decimals. | 2.7; 3.5 | fixed (new analysis) |
| R03-6 | All listed items now reported: early warning R2 and lead time (D4), all-pathogen A6 not estimable, region and size subgroups, missing-cell count (20), median of country medians, P_hist2012 ablation. | 3.1; 3.5 | fixed |
| R03-7 | "Stable" removed; S2/S4 by-construction behaviour stated; S1 period effect and S3 effect reported. | 2.9; 3.6 | fixed |
| R03-8 | Three test accesses disclosed; abstract no longer leads with exploratory kappa. | 2.8; Abstract | fixed |
| R03-9 | External comparisons described as descriptive with six clusters; bootstrap p floor stated. | 2.7 | fixed (limitation) |
| R03-10 | Built-in nature of the enterococcal correlation stated; ascertainment rho reported with p. | 3.3 | fixed |
| R03-11 | "Driven by" replaced by "contributed more/reflected"; decomposition called an accounting identity. | Abstract; Discussion | fixed |
| R03-12 | Incomplete-mix bias stated in limitations with S6 result. | Limitations | fixed |
| R03-13 | MAR assumption stated in 2.3, checked with denominator ratio and conservative variant in 3.2. | 2.3; 3.2 | fixed |
| R03-14 | UI described as conservative for the identified set. | 2.4 | fixed |
| R03-15 | Changing country set stated (2.1, Fig 3 legend). | 2.1; Fig 3 | fixed |
| R03-16 | AUROC reported to three decimals; Holm p floor stated. | 2.7; 3.5 | fixed |

## Round 2 changes (after verifier 2)
| ID | Change |
|---|---|
| R03-6 | A6 at 95% reported as not estimable (3.5); R2/R3 forecast metrics in Table S9(a); S6/S7 for all regimens in Table S10(a); SM1 map corrected. |
| R03-9 | Per-country external CRPS differences (Table S9(b)); P worse than ARIMA in 5 of 6; tuning-optimism sentence added (3.5). |
| R03-12 | Missing-weight bias bounded (best/worst reassignment: median 0.27, max 6.5 pp; Table S10(b)); S6/S7 for all regimens (max change 0.6 pp). |
