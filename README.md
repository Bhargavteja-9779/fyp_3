# Bounded empiric antibiotic coverage of bloodstream infection pathogens in Europe (amr_3)

Code and results for: "Bounding empiric antibiotic coverage of bloodstream infection pathogens from national
surveillance data in 31 European countries, 2012-2025" (target: Frontiers in Public Health).

The study estimates, for each EU/EEA country and year 2012-2025, the share of invasive isolates of the eight
EARS-Net pathogens covered by five empiric regimens. Coverage of combination regimens is partially identified
(Frechet bounds tightened by EARS-Net combined-resistance indicators). It compares coverage-based and
single-pathogen threshold rules and evaluates forecasts on a locked 2023-2025 test period and six held-out countries.

## Reproduce
Use a fresh virtual environment (`python3 -m venv .venv && . .venv/bin/activate`); Python 3.13 tested, CPU only.
```bash
python3 -m pip install -r requirements.txt   # pinned direct dependencies
python3 scripts/get_data.py                  # downloads EARS-Net (ECDC Atlas dataset 2080) + World Bank; verifies SHA-256
python3 -m pytest -q tests                   # unit, leakage and determinism tests
python3 run_all.py --mode quick --no-resume  # ~30 s smoke run of every code path (development data only)
python3 scripts/make_tables.py && python3 scripts/make_figures.py results/release figures
python3 scripts/render_manuscript.py && python3 scripts/check_numbers.py manuscript/manuscript_rendered.md
python3 scripts/build_docx.py                # Final_Manuscript.docx and Supplementary_Material.docx
```
Tables, figures and the manuscript are generated only from archived files in `results/`; regenerating them needs neither the
full run nor the locked test data. The quick run overwrites its own run records in
`results/runs/dev_quick/` and `results/dev_quick_summary.csv` (environment, runtime, metrics), so `git diff` shows changed timings and last-digit float differences there; this is expected.

Optional: `python3 run_all.py --mode full` repeats the development run (~1-2 h on 4 CPUs; 30 configurations per tuned model,
10 seeds for gradient boosting, 2 in quick mode; all seeds are fixed in the code and the protocol). It rewrites the
frozen development configuration (`results/dev_selected_configs.json`); compare it with the committed copy rather than
using it for a new release. Release runs on the locked test set (`run_all.py --mode full --release --reason "..."`)
are logged in `results/test_access_log.csv` (3 runs); do not run them to reproduce the paper.

### Order of analyses behind the archived results
1. `run_all.py --mode full` (development), then `release.py` (pre-registered release run 1), `release2.py` (D1/D2),
   `release3.py` (D4) - the three logged test accesses.
2. Re-analyses of archived outputs added during review, run in this order: `revision1.py` ... `revision9.py`, `dev_fix.py` (D8),
   `scripts/ascertainment.py` (D3), `scripts/driams_check.py` (D5/D9; `python3 scripts/get_data.py --driams` first),
   `scripts/rescore_ew.py`, `scripts/worked_example.py`; reviewer controls `scripts/r05_controls.py`, `scripts/r07_controls.py`.
   None of these refits models on, or makes new predictions for, the test period; scripts that read archived test
   predictions are listed in `results/archived_reanalysis_log.csv`.
3. `scripts/make_tables.py`, `scripts/make_figures.py`, `scripts/render_manuscript.py`, `scripts/build_docx.py`.

The ECDC Atlas export is the primary data source; if dataset 2080 is withdrawn, the archived derived files in `data/` and the
checksums in `data/DATASETS.md` identify the release used (an archival copy is planned with the Zenodo code deposit).

## Layout
- `src/amrproj/` data loading, estimand (`estimand.py`), forecasting models, evaluation
- `run_all.py`, `release.py`, `release2.py` experiment drivers; `experiments/PREREGISTRATION.md` protocol and deviations
- `results/` run outputs, statistics, test-access log; `tables/`, `figures/` generated only from `results/`
- `manuscript/` manuscript source with placeholders, verified references; `REVIEW/` review rounds
- `data/` dataset documentation, checksums, split files (no raw data committed)

## Data licence
EARS-Net data: ECDC, CC BY 4.0 (https://www.ecdc.europa.eu/en/copyright); this work derives indicators from them.
World Bank WDI: CC BY 4.0. Code: MIT licence (LICENSE).
