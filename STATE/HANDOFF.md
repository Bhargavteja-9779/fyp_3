# HANDOFF (updated 2026-12-01T17:23:11Z)

## Project in one paragraph
amr_3 targets Frontiers in Public Health (Infectious Diseases: Epidemiology and Prevention). Topic: national syndromic coverage of empiric antibiotic regimens for bloodstream infection in ~30 European countries 2012-2025 from EARS-Net aggregates, with partial-identification (Frechet) bounds for combination regimens, agreement with single-pathogen threshold rules (H1), and probabilistic early warning (forecasting lower bound of coverage; locked temporal test 2023-2025 + 6 external countries BE DE ES FI IS IT). Pre-registration: experiments/PREREGISTRATION.md (tag prereg-v1 local; tags listed in STATE/tags.md because tag push is blocked).

## Done
- Journal selection (Frontiers in Microbiology rejected on scope after reading section page; FPH chosen, median 69 d, n=60).
- Literature: search_log.csv, candidates.md (15), kill test, matrix.csv (54, Crossref-verified), novelty_map.md.
- Data: scripts/get_data.py (pinned Atlas dataset 2080 + World Bank), checksums, DATASETS.md, LEAKAGE_AUDIT.md.
- Code: src/amrproj (data, estimand, forecast, evaluate), run_all.py (dev lock, --release guard), release.py (A1-A6, S1-S8, rehearsal mode), 16 tests pass, quick mode passes (~1 min).
- Benchmark reference set: benchmark/reference_set.csv (22 FPH papers), RUBRIC.md.

## Running
- Full development run: python3 run_all.py --mode full (log results/dev_full_log.txt; resumable, runs with DONE are skipped). Writes results/dev_summary.csv and results/dev_selected_configs.json.
- Subagent scoring benchmark papers -> benchmark/rubric_scores.csv, rubric_notes.md (if missing, rerun scoring).

## Next three actions
1. When dev finishes: commit results/runs/dev, dev_summary.csv, dev_selected_configs.json; run rehearsal: python3 -c "import release; release.release_run('rehearsal', rehearsal=True)" and fix bugs (rehearsal uses only internal countries, years <= 2022).
2. E.6 gate pre-check: score planned study (benchmark/our_scores.csv) vs reference medians; then ONE release run: python3 run_all.py --mode full --release --reason "pre-registered release run 1".
3. Figures/tables (make_figures.py, make_tables.py), then manuscript.

## Known problems
- Session must use cloud environment "fyp_3" (hosts incl. frontiersin.org, amc.ecdc.europa.eu). eucast.org returns 403 to scripts (site-side).
- Git tag push returns HTTP 403 via proxy: tags kept locally and listed in STATE/tags.md.
- JCR quartile of FPH from mirrors only (human must verify).
- France 2023 has only 1 pathogen in EARS-Net export (excluded by inclusion rule); Liechtenstein 2022 excluded.
- Full dev run time: >30 min (ARIMA slow); quick mode ~1 min.

## HUMAN BLOCKERS
- none (human verification items accumulate for AUTHOR_VERIFICATION_CHECKLIST: JCR quartile, EUCAST intrinsic rules, EARS-Net dedup protocol, APC).
