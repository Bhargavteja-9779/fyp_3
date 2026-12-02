# OURS_v4 assessment (Frontiers in Public Health standard, strict)
Reproducibility check: pytest 18 passed; scripts/make_tables.py ran ("619 numbers; tables written").

1 Novelty = 3. Fréchet/partial-identification applied to regimen coverage with a tightening indicator is a neat, specific idea, but the maths is elementary and the finding (co-resistance clusters, independence overstates) is expected. Forecast model P is a heuristic reducing to full pooling.
2 Gap = 3. Argument that aggregate indices ignore joint resistance is clear, but evidence that prior work "did not address it" rests on abstracts; practical importance of a ~2 pp shift is not argued.
3 Data = 3. One source (EARS-Net, 31 countries, 14 years, 4.57M isolates) plus one-hospital DRIAMS-B check (1 year, 213/152 isolates). Temporal/external forecast splits exist, but no independent isolate-level multi-country validation.
4 Baselines = 3. Primary comparator is only independence (S8) and Fréchet-only bounds; forecasting has 6 sound baselines (persistence, mean, LLT, ETS, ARIMA, LightGBM) with tuning, but secondary and P loses to simple ones. Existing indices (Leclerc, WISCA) not compared.
5 Sensitivity = 4. S1-S13, alternative windows, thresholds, leave-one-country-out, size restriction, spectrum restriction, conservative denominator variant; documented deviations D1-D8.
6 Statistics = 4. Monte Carlo (4,000 draws) Jeffreys/Dirichlet, cluster bootstrap (2,000), Holm, sign-flip test, overdispersion widening, Kitagawa; honest about locked-test access. Gaps: intervals ignore laboratory clustering, no formal model of dependence, exploratory analyses uncorrected.
7 Robustness = 4. Error/clamping analysis, leave-one-out, subgroup by region/size, window sensitivity, honest report of unstable decomposition. Limited subgroup by pathogen/onset.
8 Insight = 3. Dependence ratio (E. coli 3.8, K. pneumoniae 2.9), I-category/EUCAST 2020 breakpoint effect, intrinsic-resistance driven mix effect are useful; no mechanistic or clinical interpretation.
9 Reproducibility = 4. Pinned release with checksum, scripts, config, tests passing, numbers inserted by script, STROBE/RECORD. Deductions: repository URL/DOI placeholder, review control scripts only "archived", reliance on AI-run pipeline.
10 Significance = 2. Median 2.0 pp (max 8.2) correction to combination coverage for one pair of classes; secondary results (trends, rule agreement, forecasts) are null/fragile and primary pre-registered rule comparison degenerate. Value to guideline decisions is limited.
11 Clarity = 4. Clean structure, honest hedging, 8 readable figures (Fig 8 and Fig 4 checked: clear, no overlap; Fig 4 lacks country labels on right panel). Dense, long Methods/deviations; abstract overloaded; many placeholders.

Total 37/55.

Five weaknesses
1. Narrow, modest primary effect: one drug pair (3GC+AG), ~2 pp median overstatement; clinical/public-health consequence not translated into decisions.
2. Single data source and weak external validation: only one Swiss hospital-year with ~200 isolates, where bounds contain the truth by construction; no multi-country isolate-level validation.
3. Tightening relies on an untestable representativeness assumption (3GC+FQ+AG indicator) and clamping/point-set in many small cells; intervals ignore laboratory clustering and changing participation.
4. Secondary analyses are post hoc or null: degenerate pre-registered rule comparison, spectrum-restricted coverage defined after seeing results, forecast model fails pre-registered criterion, decomposition unstable; they dilute the paper. Locked test accessed 3 times.
5. Estimand and reporting limits: coverage based on EARS-Net pathogen shares not syndrome incidence, class-level labels, assumption-driven pneumococcal/S. aureus rules shifting levels by up to ~16 pp; no comparison with existing coverage indices; unfilled authorship/repository/AI-verification placeholders.
