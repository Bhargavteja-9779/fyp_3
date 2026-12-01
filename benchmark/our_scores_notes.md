# Independent assessment (journal-reader view)

1 Novelty = 3. Applying Frechet/Manski bounds to WISCA-style coverage from aggregate surveillance is a neat, modest idea; the bounds are textbook and the effective tightening only works for 3GC+AG. Decomposition (Kitagawa) and forecasting are routine.
2 Gap = 3. Gap (unobserved joint resistance; mix vs resistance) is clearly argued and cites Leclerc et al., but the practical need for national all-pathogen coverage is asserted rather than shown; clinicians use spectrum-specific rules.
3 Data = 2. One source (EARS-Net Atlas), 31 countries, 416 country-years. No isolate-level or second dataset; no validation of bounds against observed joint resistance; only held-out-country and temporal splits for forecasting.
4 Baselines = 3. Six forecast baselines, tuned budgets (30 configs) and Holm tests are good. But the main estimand has only the independence comparator, and the single-pathogen rule is a threshold, not a model. No recent forecasting methods (e.g. hierarchical Bayesian, foundation models).
5 Sensitivity = 4. Eight pre-specified sensitivity analyses, six ablations, alternative thresholds. Deductions: S6/S7 are not in Table 5, original erroneous S1 rows still shown, many null rows.
6 Statistics = 4. Monte Carlo UIs (Jeffreys/Dirichlet), cluster bootstrap, Holm, pre-registration with disclosed deviations and locked test count. Deductions: no multiplicity control across the many exploratory thresholds; no confounding/ecological discussion beyond a caveat; UI ignores non-sampling error in bounds; calibration slope 5.5 and AUROC 1.00 hint at trivial persistence.
7 Robustness = 3. Subgroups only by country; external countries and ablations present; no analysis by pathogen, onset setting, age, or laboratory-participation change (acknowledged confounder of mix signal, untested).
8 Insight = 3. Findings (independence overstated by ~5 pp; mix >= resistance in 19/28 countries) are interesting but not tied to causes; mix effect may be artefact of reporting; no mapping of regimen implications by country.
9 Reproducibility = 4. Pinned release id with checksum, scripts, tests, configs, locked-test log, numbers generated from files. Deductions: repository/DOI is a placeholder, no top-level README found, tooling dependence on proxy hosts.
10 Significance = 3. Useful for surveillance reporting, but no patient outcomes, restricted to 8 pathogens, no pip-tazo, no setting; main empirical decision results are null/degenerate.
11 Clarity = 3. Well structured, honest, readable figures (Figs 4, 5, 8 good). Deductions: Table 3 and Table 5 are raw dumps (column_names, nan, superseded erroneous rows); heavy pre-reg/deviation overhead; AI statement model name inconsistent with environment; placeholders remain.

Counts: 1 dataset; 31 countries; 6 baselines (+6 ablations); 8 pre-registered sensitivity analyses; bootstrap 4000 MC / 2000 cluster; 8 figures; 5 tables; 45 references; ~6000 words main text.

## Five weaknesses lowering scores most
1. Single aggregate dataset with no external validation of the bounds or coverage against isolate-level data or outcomes (data, significance, novelty).
2. Headline pre-registered rule-agreement and forecasting analyses failed or were degenerate (all 416 flagged; forecasts not better than persistence/ARIMA); salvage relies on post hoc spectrum-restricted exploratory definitions evaluated on the locked test twice (statistics, significance).
3. Estimand limited to eight pathogens, intrinsic-resistance rules assumed, S. pneumoniae and S. aureus handled via assumptions, no pip-tazo, no community/hospital onset; "coverage" is not clinically validated (significance, robustness).
4. Mix-vs-resistance decomposition is not checked against changes in laboratory participation or reporting; no subgroup/pathogen-level robustness (insight, robustness).
5. Presentation: raw-format Tables 3 and 5 including superseded erroneous results, placeholder repository/author fields, no clear top-level README, and strong-but-hollow forecast metrics (AUROC 1.00, slope 5.5) (clarity, reproducibility).
