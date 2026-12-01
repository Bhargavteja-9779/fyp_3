# HANDOFF (updated 2026-12-01T17:45:46Z)

## Project
amr_3 -> Frontiers in Public Health (ID Epidemiology & Prevention). National syndromic coverage of empiric BSI regimens, EARS-Net 2012-2025, 31 countries (416 included country-years), partial-identification bounds, rule agreement, forecasting/early warning. Prereg: experiments/PREREGISTRATION.md (+ Deviations D1, D2).

## Results so far (machine-generated; see results/statistics.json, results/release2/statistics.json)
Release run 1 (pre-registered; access logged results/test_access_log.csv):
- A1: all-pathogen 3GC (R1) coverage lower bound median 68% (IQR 53-77); carbapenem+vancomycin median 98%. Bounds narrow: R2 median width 2.4 pp (1.4% of country-years >10 pp).
- S8 (pre-registered): independence assumption puts 3GC+aminoglycoside coverage ABOVE the data-implied upper bound in 95% of country-years (median +5.1 pp) -> key methodological finding.
- H1 degenerate: all 416 country-years have R1 < 90% (intrinsic resistance of P. aeruginosa/Acinetobacter/enterococci), kappa 0; A6 not estimable (all events).
- A2/A3: R1 coverage fell in 15/29 countries (UI excludes 0), rose in 8; pathogen-mix and within-pathogen resistance contributions of similar size.
- RQ4 FAILED (pre-registered criterion): P vs best dev baseline ARIMA, internal diff -0.05 CRPS pp (CI -0.38 to 0.25); external P worse than ARIMA (+0.31, CI 0.07-0.52). P beat linear trend, ETS, GBM, mean-3 internally. Persistence as good as P.
- S1 had a bug (fixed, D1): corrected S1 changes coverage by < 1.2 pp median.
Release run 2 (exploratory D2, spectrum-restricted coverage, frozen configs, logged):
- 3GC spectrum coverage < 90% in 66% of country-years. Agreement with E. coli 3GC-R >10% rule: kappa 0.75 (0.60-0.86), discordance 15% (8-26%), 23 each direction.
- Forecast P vs baselines on spectrum target: no difference vs persistence/ARIMA; better than trend/GBM.
- Early warning (spectrum R1 < 90%): P AUROC 0.997 internal / 0.946 external, Brier 0.035/0.107; deterministic last-value rule Brier 0.074/0.194; P net benefit higher at all thresholds. CAVEAT: comparator should be probabilistic persistence (reviewer R7 will demand; would be test access 3, must be logged).
Test accesses so far: 2.

## Next three actions
1. scripts/make_tables.py -> tables/*.csv|md and results/numbers.json (placeholders); extend make_figures.py (spectrum A4 scatter, S8 figure); run on results/release + release2.
2. Draft manuscript/manuscript.md (sections per FPH), numbers via {{placeholders}}; style_lint, check_numbers.
3. E.6 gate: fresh subagent scores our paper (benchmark/our_scores.csv) -> scripts/benchmark_compare.py; then review rounds R0-R13 (REVIEW/), real_reviewer_patterns.md being collected by subagent.

## Known problems / notes
- Env "fyp_3"; tag push blocked (STATE/tags.md); JCR quartile mirror-only; EUCAST site 403.
- Benchmark refs median total 26/55 (p75 29).

## HUMAN BLOCKERS
- none
