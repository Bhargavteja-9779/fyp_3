# Response to R04

Changes in commits after the review (manuscript v4). Proposed status for the verifier: fixed unless stated.

| ID | Response and location |
|---|---|
| R04-1 | Fixed fallback; development re-scored for B1-B3 (dev_fix.py, results/dev_fix_summary.csv); best development baseline now B2; success criterion re-evaluated against B2 from archived test comparisons (still not met); deviation D8; 3.5. |
| R04-2 | Model P documented as implemented (heuristic shrinkage, 1/4 factor, pooled sigma, double counting of noise, kappa=4 = full pooling, grid edges) in Supplementary Material 2; relabelled in 2.7. |
| R04-3 | 3.5 now says persistence was nominally more accurate than P, with CI and Holm p. |
| R04-4 | Replaced by a common six-pathogen base for 2025 (revision6.py, results/revision6/common_base_2025.csv); 3.1. |
| R04-5 | Lead time restricted to new crossings: alerts preceded the fall in 2 of 5 countries (scripts/rescore_ew.py); 3.5. |
| R04-6 | Bug fixed (average share over years in which the pathogen was reported): median 0.67, max 13.0 pp; 3.6; Table S10. |
| R04-7 | Per-100,000 translation removed from the main text (D6 kept only in SM1 with caveats). |
| R04-8 | Figure 7 rebuilt from release-3 predictions (P vs probabilistic persistence, smoothed probabilities). |
| R04-9 | GBM feature deviation and sampling with replacement disclosed in Supplementary Material 2. |
| R04-10 | Overdispersion factor df-corrected (2.40); intervals widened by sqrt (1.55); counts 13/7; 2.4, 3.3. |
| R04-11 | "500 overlapping sub-samples of 100 isolates per species"; overlap and few K. pneumoniae joint-resistant isolates stated; 3.2. |
| R04-12 | Straddle recomputed with L sampling interval (18 of 46 unchanged); 3.4 now reports the E. coli-side count. |
| R04-13 | Abstract: "a median of at least"; independence result reported as pp excess with Monte Carlo limit. |
| R04-14 | Key collision fixed; Cyprus reported; size gradient noted as confounded by region. |
| R04-15 | Draw-level clamp frequency reported (median 0.15%, >5% of draws in 29% of cells); 2.3, 3.2. |
| R04-16 | Table 2 caption numbers now generated from variables; tables are generated from result files by make_tables.py. |
| R04-17 | Kitagawa intervals recomputed with 4,000 draws and per-country-year seeds. |
| R04-18 | Review-time analyses of archived test predictions labelled in 2.8 and the leakage audit. |
| R04-19 | Calibration slope no longer reported in the text (bootstrap CI 2.0 to 261 under near-separation; results/release3/rescore.json). |
