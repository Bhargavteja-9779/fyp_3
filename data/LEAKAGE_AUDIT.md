# Leakage and bias audit (F.4)

Evidence is code-generated (tests in tests/, guards in run_all.py); re-run with `python -m pytest -q tests`.

| Risk | Status in this design | Evidence |
|---|---|---|
| Duplicate isolates / repeat cultures | Data are aggregates deduplicated by EARS-Net protocol (first isolate per patient, pathogen and year); no patient-level data exist in this study, so further deduplication is impossible and unnecessary. Residual: patients with infections in two calendar years counted twice (protocol property). | data/DATASETS.md |
| Duplicate rows in export | none | tests/test_pipeline.py::test_loader_no_duplicates (also checks R <= N) |
| Patient/site leakage across splits | not applicable at patient level; the analogous risk is country leakage: external countries are disjoint from internal and excluded from tuning/pooling | data/splits/*, test_splits_disjoint_and_complete; run_all.py asserts dev data contain only internal countries |
| Temporal leakage (future data in features) | all models fit with data year <= forecast origin; P tested by corrupting post-origin data and checking identical forecasts | test_P_ignores_future_data; run_gbm builds training rows with target year <= origin |
| Test-set peeking during development | development code filters to internal countries and years <= 2022 before any computation (assert in run_all.development); release only via --release --reason with access log | run_all.py; results/test_access_log.csv |
| Preprocessing fitted on test data | no learned preprocessing; pooled statistics in P/B1-B3 error sd computed from pool countries with years <= origin | forecast.ComponentForecaster.fit(T), evaluate._pooled_error_sd |
| Label leakage (treatment given because results known) | not applicable (no treatment data) | - |
| Breakpoint changes over time | country-specific EUCAST/CLSI adoption and 2019 "I" redefinition not observable per country-year in export; sensitivity S1 (I counted as not covered); stated limitation | PREREGISTRATION S1 |
| Surveillance and testing bias | laboratory participation and blood-culturing intensity vary; isolates per 100,000 population reported descriptively; country-years < 100 isolates excluded in S7 | PREREGISTRATION S7 |
| Pretrained model contamination | none used | - |
| Release vintages | single pinned release (dataset 2080); no mixing of vintages | scripts/get_data.py, data/checksums.json |
| Selection of external countries | random with fixed seed among complete-inclusion countries, using availability flags only | scripts/make_splits.py, data/splits/README.md |
| Analysis design informed by test results | D2 (spectrum restriction) and D4 (probabilistic persistence comparator) were designed after release run 1; review-time re-analyses of archived test predictions (sign-flip tests, per-country differences, transitions, decision curves) were added after the test results were known; all are labelled exploratory | experiments/PREREGISTRATION.md Deviations; results/test_access_log.csv |
