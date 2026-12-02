# Bounded empiric antibiotic coverage of bloodstream infection pathogens in Europe (amr_3)

Code and results for: "Bounding empiric antibiotic coverage of bloodstream infection pathogens from national
surveillance data in 31 European countries, 2012-2025" (target: Frontiers in Public Health).

The study estimates, for each EU/EEA country and year 2012-2025, the share of invasive isolates of the eight
EARS-Net pathogens covered by five empiric regimens. Coverage of combination regimens is partially identified
(Frechet bounds tightened by EARS-Net combined-resistance indicators). It compares coverage-based and
single-pathogen threshold rules and evaluates forecasts on a locked 2023-2025 test period and six held-out countries.

## Reproduce
```bash
python3 -m pip install -r requirements.txt   # Python 3.13 tested; CPU only
python3 scripts/get_data.py                  # downloads EARS-Net (ECDC Atlas dataset 2080) + World Bank; verifies SHA-256
python3 -m pytest -q tests                   # unit, leakage and determinism tests
python3 run_all.py --mode quick --no-resume  # ~30 s smoke run of every code path (development data only); with the default --resume, cached runs are reloaded instead
python3 run_all.py --mode full               # development run (~1-2 h on 4 CPUs), tunes and freezes configs
python3 scripts/make_tables.py && python3 scripts/make_figures.py results/release figures
python3 scripts/render_manuscript.py         # fills manuscript numbers from results/numbers.json
```
Or `make all`. Release runs on the locked test set (`run_all.py --mode full --release --reason "..."`) are logged in
`results/test_access_log.csv`; the archived results in `results/release*` are those reported in the paper.

## Layout
- `src/amrproj/` data loading, estimand (`estimand.py`), forecasting models, evaluation
- `run_all.py`, `release.py`, `release2.py` experiment drivers; `experiments/PREREGISTRATION.md` protocol and deviations
- `results/` run outputs, statistics, test-access log; `tables/`, `figures/` generated only from `results/`
- `manuscript/` manuscript source with placeholders, verified references; `REVIEW/` review rounds
- `data/` dataset documentation, checksums, split files (no raw data committed)

## Data licence
EARS-Net data: ECDC, CC BY 4.0 (https://www.ecdc.europa.eu/en/copyright); this work derives indicators from them.
World Bank WDI: CC BY 4.0. Code: MIT licence (LICENSE).
