# Supplementary Material 1. Time-stamped protocol, deviations and pre-registration-to-results map

The protocol below was committed to the project repository before any coverage value or forecast was computed (repository time stamp, not a registry). Deviations D1-D6 are dated at the end of the protocol.

## Pre-registration to results map

| Pre-registered item | Where reported | Status |
|---|---|---|
| H1 discordance >= 20% (A4) | Results 3.4; Table 3 | Done; formally met but degenerate (coverage rule flags all country-years); not interpreted as support |
| A1 coverage levels, bounds, widths (R1-R6) | 3.1-3.2; Table 2; Figs 2-3; Table S6 | Done as planned; summary unit = country (median of country medians) |
| A2 change 2012-14 vs 2023-25 | 3.3; Fig 4; Table S4 | Done; overdispersion-inflated intervals added in review |
| A3 Kitagawa decomposition | 3.3; Fig 4; Table S5 | Done; implementation bug (excluded country-years) fixed in review; Greece not computable |
| A4 secondary thresholds and R3 rule | Table 3 | Done |
| A5 forecasting B1-B6, P, ablations; success criterion | 3.5; Table 4; Fig 6 | Done; success criterion not met |
| A5 secondary regimens R2, R3 metrics | Supplementary Table S9(a) | Done |
| A6 early warning R1 (primary), thresholds 0.90/0.95, R2, lead time | 3.5; Table S7 | All-pathogen: not estimable at 0.90 and 0.95 (all events; 3.5); R2 and lead time completed in D4 (3.5, Table S7); spectrum versions exploratory |
| S1-S8 sensitivity analyses | 3.6; Table 5 | Done; S1 implementation corrected (D1); S9-S11 added in review |
| Subgroups: region, size tertile | 3.1 | Done (reported in review revision) |
| Missing-cell count | 3.1 | Done (20 cells) |
| Development scoring of B1-B3 (D8) | 3.5; Supplementary Material 2 | Fallback fixed; best development baseline B2 |
| Test-set lock, 1 planned release run | 2.8; results/test_access_log.csv | Deviated: 3 logged accesses (pre-registered, D2, D4) |

## Protocol (verbatim, including all deviations D1-D9)

# Pre-registration (prereg-v1)

Project amr_3. Written 2026-12-01 before any coverage value, trend, agreement statistic or forecast score was computed. Data inspected before this point: availability of tested-isolate counts by pathogen, antimicrobial group, country and year (no resistance proportions summarised), and a revision check between two releases (STATE/NEGATIVE_RESULTS.md N-001, unrelated to the estimands below). Changes after this commit go in the "Deviations" section with date and reason.

## 1. Title (working)
National syndromic coverage of empiric antibiotic regimens for bloodstream infection in Europe, 2012-2025: partially identified estimates, agreement with single-pathogen resistance thresholds, and probabilistic early warning.

## 2. Hypothesis (primary, H1)
Classifying country-years as "third-generation cephalosporin (3GC) monotherapy inadequate" with the conventional single-pathogen rule (3GC-resistant E. coli > 10% of invasive isolates) disagrees with classification by syndromic coverage (lower bound of 3GC coverage of the eight EARS-Net pathogens < 90%) in at least 20% of the country-years flagged by either rule.
Failure of H1: discordance proportion < 20% with the upper limit of its 95% CI below 20%.

## 3. Research questions and analyses
- RQ1 (estimation). What is the national coverage of five pre-specified empiric regimens for bloodstream infections caused by the eight EARS-Net pathogens, by country and year 2012-2025, and how wide are the identification bounds? Analysis A1.
- RQ2 (change and decomposition). How did coverage change between 2012-2014 and 2023-2025, and how much of the change is attributable to pathogen-mix change versus within-pathogen resistance change? Analyses A2, A3.
- RQ3 (decision agreement). How often do coverage-based flags and single-pathogen threshold flags disagree (H1)? Analysis A4.
- RQ4 (forecasting). Can the lower bound of coverage be forecast 1-3 years ahead with calibrated uncertainty, and does a component-wise, partially pooled model outperform direct baselines? Analysis A5 (locked temporal test, external countries).
- RQ5 (early warning). For the event "coverage lower bound < 90%", what discrimination, calibration and net benefit do probabilistic forecasts achieve, and with what lead time? Analysis A6.

## 4. Data
- EARS-Net via ECDC Surveillance Atlas, dataset id 2080 ("2025.AMR.YEARLY.SDW9"), SHA-256 in data/checksums.json. Unit: country x year x pathogen-antimicrobial group. Counts tested (N), resistant (R), "susceptible, increased exposure" (I), susceptible (S).
- World Bank population SP.POP.TOTL (descriptive only).
- Antimicrobial consumption is NOT used (decision D-005: avoids overlap with sibling project fyp_2; forecasting uses surveillance history only).

## 5. Inclusion and exclusion
- Years 2012-2025 (first year with all eight pathogens incl. Acinetobacter spp.).
- Countries: all reporting EARS-Net countries. A country-year is included if E. coli, K. pneumoniae and S. aureus each have >= 1 tested isolate and >= 6 of the 8 pathogens have >= 1 tested isolate. A pathogen with no isolates in an included country-year gets weight 0 and the country-year is flagged "incomplete mix"; sensitivity S6 excludes flagged country-years.
- UK contributes 2012-2019 only; Liechtenstein 2022-2025 (expected to fail inclusion due to small numbers; reported if included).

## 6. Estimand
For country c, year t, regimen r:
C(c,t,r) = sum_k w(c,t,k) * q(c,t,k,r), k over the eight pathogens.
- w(c,t,k): share of pathogen k among invasive isolates of the eight pathogens, n_k / sum n_k, where n_k is the maximum tested count over all antimicrobial groups reported for pathogen k in that country-year (combined-resistance indicators excluded).
- q(c,t,k,r): probability that an isolate of pathogen k is covered by regimen r, i.e. not resistant (S or I) to at least one regimen agent considered clinically adequate for that pathogen.
- Because only marginal resistance proportions are published, q for combinations is partially identified. For two agents A, B with resistance proportions a, b: P(R to both) lies in [max(0, a+b-1, m), min(a, b)], where m is a published combined-resistance proportion that implies resistance to both (E. coli and K. pneumoniae: 3GC+FQ+AG combined resistance implies 3GC and AG resistance). Coverage bounds follow as 1 minus these.
- Primary reported quantities: lower bound L, upper bound U, and width U-L. The lower bound L is the decision quantity (coverage guaranteed by the data).

### 6.1 Regimens (pre-specified)
- R1: 3GC monotherapy (cefotaxime/ceftriaxone).
- R2: 3GC + aminoglycoside (gentamicin).
- R3: carbapenem monotherapy (meropenem).
- R4: 3GC + vancomycin.
- R5: carbapenem + vancomycin.
Piperacillin-tazobactam is not analysed (not reported for Enterobacterales in EARS-Net; logged as a limitation). Aminopenicillin + aminoglycoside is an exploratory secondary regimen (R6) reported with its bounds only.

### 6.2 Pathogen-agent rules (primary)
| Pathogen | 3GC | Aminoglycoside | Carbapenem | Vancomycin |
|---|---|---|---|---|
| E. coli | 1 - R(3GC) | 1 - R(AG) | 1 - R(carb) | intrinsic R (0) |
| K. pneumoniae | 1 - R(3GC) | 1 - R(AG) | 1 - R(carb) | intrinsic R (0) |
| P. aeruginosa | intrinsic R (0) | 1 - R(AG) | 1 - R(carb) | intrinsic R (0) |
| Acinetobacter spp. | not covered (0), A. baumannii complex intrinsic | 1 - R(AG) | 1 - R(carb) | intrinsic R (0) |
| S. aureus | 1 - R(MRSA) | not counted (not adequate alone) | 1 - R(MRSA) | covered (1) |
| S. pneumoniae | bounds [1 - R(penicillin), 1] | not counted | bounds [1 - R(penicillin), 1] | covered (1) |
| E. faecalis | intrinsic R (0) | not counted | not covered (0) | 1 - R(vancomycin) |
| E. faecium | intrinsic R (0) | not counted | not covered (0) | 1 - R(vancomycin) |
R6 (exploratory): aminopenicillin coverage from aminopenicillin R for E. coli, E. faecalis, E. faecium; intrinsic R for K. pneumoniae, P. aeruginosa, Acinetobacter; S. aureus not covered by aminopenicillin; S. pneumoniae bounds [1 - R(penicillin), 1]; joint with AG for E. coli by Frechet bounds without combined-indicator tightening.
Intrinsic-resistance rules follow EUCAST expert rules (Leclercq et al., Clin Microbiol Infect 2013) and are listed for human verification.

### 6.3 Sampling uncertainty
Each resistance proportion gets a Jeffreys Beta(R + 0.5, N - R + 0.5) posterior; pathogen weights get a Dirichlet(n_k + 0.5) posterior. 4,000 Monte Carlo draws per country-year (seed 20261201). For each draw, L and U are computed; the reported 95% uncertainty interval for the identified set is [2.5th percentile of L, 97.5th percentile of U]; L and U medians are point estimates.

## 7. Analyses
- A1 Coverage levels: L, U, width for R1-R6, every included country-year; EU/EEA summary as the unweighted median across countries per year (countries are the unit; no population weighting, because EARS-Net coverage is not population-representative in all countries).
- A2 Change: difference in L between the mean of 2012-2014 and of 2023-2025 per country and regimen, Monte Carlo 95% intervals; countries with < 2 years in either window excluded from A2.
- A3 Decomposition: Kitagawa decomposition of the change in R1 coverage (point-identified part; pneumococcal term at its lower bound) into mix (weights) and resistance (q) components, symmetric version.
- A4 Decision agreement (H1): flags per country-year: coverage rule = L(R1) < 0.90 (point estimate); conventional rules: E. coli 3GC-R > 10% (primary), > 20% (secondary), and "E. coli or K. pneumoniae 3GC-R > 10%" (secondary). Discordance proportion among country-years flagged by either rule, with 95% CI by country-cluster bootstrap (2,000 resamples of countries); Cohen's kappa; listing of discordant country-years. Secondary thresholds 80% and 95%. Same analysis for R3 (carbapenem) versus "K. pneumoniae carbapenem-R > 10%" (secondary).
- A5 Forecasting: see section 8.
- A6 Early warning: event E(c,t) = L(R1) < 0.90 (primary; secondary 0.95 and regimen R2). Predicted probability = share of predictive draws below threshold. Metrics: Brier score, AUROC (only if >= 10 events and >= 10 non-events in the evaluation set; otherwise reported as not estimable), calibration intercept and slope, decision curve (net benefit over threshold probabilities 0.1-0.5), lead time = years between first forecast with p >= 0.5 and first observed event.

## 8. Forecasting protocol (A5)
### 8.1 Target
Lower bound L(c,t,r) of coverage, regimens R1 (primary), R2, R3 (secondary). Horizons h = 1, 2, 3 years after the forecast origin T (data up to and including year T). Note: year-T data are published about November T+1, so h = 1 is a nowcast of the current year.

### 8.2 Splits (fixed now)
- External countries: 6 countries drawn at random (numpy default_rng(20261201), among countries with complete inclusion 2012-2025) are excluded from all development, tuning and pooling. Their IDs are written to data/splits/external_countries.txt by scripts/make_splits.py and never read by development code.
- Development: internal countries, origins T = 2016, 2017, 2018, 2019; targets T+h <= 2022 only.
- Locked test: internal countries, origins T = 2022 (h = 1, 2, 3), 2023 (h = 1, 2), 2024 (h = 1); targets 2023-2025. Models may refit on all data up to T (which includes 2020-2022) at test time with hyperparameters frozen from development.
- External test: the same origins/targets as the locked test, applied to the external countries using only their own history up to T plus parameters learned on internal countries.
- Locked-test and external evaluations only run via run_all.py --release --reason "<text>"; every access is logged to results/test_access_log.csv. Planned number of release runs: 1 (any additional run is a deviation and reported).

### 8.3 Models
Baselines (direct models on the coverage series L; logit scale where relevant):
- B1 persistence (last observed value).
- B2 mean of the last 3 observed years.
- B3 local linear trend: OLS on the last w years (w tuned in {4, 5, 6}).
- B4 damped-trend exponential smoothing (statsmodels ETS, additive damped trend; damping estimated).
- B5 ARIMA, order chosen by AICc among p, q in {0, 1}, d in {0, 1}.
- B6 gradient boosting (LightGBM) pooled across internal countries, features: last 3 values of L and of each component proportion and weight, horizon, year; quantile objective for 5%, 50%, 95% plus a Gaussian predictive distribution from the 5-95% range for scoring; tuning budget 30 random configurations, 10 seeds.
Proposed:
- P component-wise partially pooled forecaster: each component (each pathogen-drug resistance proportion and the pathogen-mix log-ratios) is modelled on the logit/log-ratio scale as a local linear trend with damped drift, where the drift of each country is shrunk towards the internal-country mean drift for that component (empirical-Bayes normal-normal shrinkage), with binomial measurement error from the Jeffreys posterior; predictive draws of every component are recombined into L by the exact estimand code (section 6), so forecasts respect the identification bounds. Tuning budget: 30 configurations (shrinkage strength, damping, drift window) chosen by development CRPS.
Ablations of P (A5b): no pooling (shrinkage 0); full pooling (common drift); no damping; no measurement-error layer; direct forecasting of L with the same pooled trend model (removes the component recomposition); P with component history restricted to years >= 2012 (same history length as the direct baselines; added 2026-12-01 before any forecast was run, see Deviations).

### 8.4 Metrics
Primary: CRPS of the predictive distribution of L (percentage points), averaged over country x origin x horizon, R1, internal locked test. Secondary: MAE of the median, 80% and 95% interval coverage, interval width, metrics by horizon and regimen, runtime.

### 8.5 Statistical tests
- Unit of analysis: country (clustered over origins/horizons).
- Primary comparison: mean CRPS difference P minus each baseline (B1-B6), 95% CI by country-cluster bootstrap (2,000 resamples), p-values from the bootstrap, Holm correction across the 6 comparisons.
- Success criterion for RQ4: P better than the best development baseline with Holm-adjusted p < 0.05 on the internal locked test, and not worse than that baseline on the external test (CI for the difference includes or lies below 0).
- No significance claims for secondary metrics; they are reported with CIs.

## 9. Sensitivity analyses (pre-specified)
- S1 "I" counted as not covered (S only), 2012-2025 where I counts are reported.
- S2 Acinetobacter 3GC coverage unknown (bounds [0, 1]).
- S3 E. faecalis counted as covered by carbapenem when aminopenicillin-susceptible (imipenem assumption).
- S4 S. aureus vancomycin coverage set to 0.99 (allowance for non-susceptibility not captured).
- S5 Pathogen weights fixed at the country's 2012-2025 average mix (removes mix change).
- S6 Exclude "incomplete mix" country-years.
- S7 Exclude country-years with < 100 isolates across the eight pathogens.
- S8 Independence assumption (P(R to both) = a*b) shown only as a reference to quantify what an independence-based WISCA would report relative to the bounds.
Subgroups: country (all results by country), region (Northern, Western, Southern, Eastern Europe, UN geoscheme), country size by isolate volume (tertiles).

## 10. Missing data
Missing (not reported) pathogen-drug cells: component treated as unknown, contributing bounds [0, 1] for that pathogen's q; the number of such cells is reported. Missing country-years are not imputed; forecasting origins require at least 4 observed years of L before T.

## 11. Leakage and bias controls
- Forecast features and model fits use only data with year <= T.
- External countries never used in development or pooling estimates.
- Tuning only on development origins/targets.
- Biases discussed and, where possible, analysed: ascertainment (isolates per 100,000 population as descriptive covariate), laboratory participation changes, breakpoint changes (EUCAST 2019 "I" redefinition, S1), deduplication by EARS-Net protocol.

## 12. Stopping rules and what counts as failure
- H1 failure defined in section 2; reported as a null result.
- RQ4 failure: success criterion in 8.5 not met; the paper then reports that partial pooling did not improve on the best simple baseline and the forecasting section is framed accordingly.
- If identification bounds for R2 are wider than 10 percentage points in more than half of country-years, R2 conclusions are restricted to bounds and this is reported.
- No additional regimens, thresholds, countries, years or models will be added after results without a dated deviation entry.

## 13. Reporting
RECORD/STROBE checklist (observational, routinely collected surveillance data) completed as supplementary file; forecasting reported following general forecast-evaluation good practice (proper scoring rules, explicit origins/horizons).

## Deviations
- 2026-12-01 (procedural clarification, stricter than v1; no analysis changed): descriptive analyses A1-A4 are computed for all years only in the release run, after the forecasting pipeline is frozen. Until then, development code runs only on internal countries and years <= 2022, so that no 2023-2025 coverage value or external-country value is seen during development. Split result: external = BE, DE, ES, FI, IS, IT (data/splits).
- 2026-12-01 (before any model was fitted): added ablation "P restricted to 2012+ history" so that any advantage of P cannot be attributed only to longer component histories (2005+) unavailable to direct baselines.
- 2026-12-01, after release run 1 (results seen): **Deviation D1 (implementation fix, S1).** EARS-Net reports MRSA and high-level gentamicin as R only (no I/S counts). S1 code treated these cells as missing (bounds [0,1]), which contradicts the pre-registered wording "where I counts are reported". Fix: groups without I/S reporting keep R in S1. S1 re-run after the fix; both versions reported.
- 2026-12-01, after release run 1: **Deviation D2 (exploratory amendment, post hoc).** Finding: the pre-registered coverage rule (L(R1) < 90%) flagged all 416 country-years because intrinsic resistance of P. aeruginosa, Acinetobacter spp. and enterococci to 3GC alone keeps all-pathogen 3GC coverage below 90%; H1 is therefore technically met but degenerate (kappa 0), and A6 events occurred in every test case (not estimable). Amendment, specified here BEFORE computing it: spectrum-restricted coverage C_spec(r) = sum over k in spectrum(r) of w_k q_k / sum over k in spectrum(r) of w_k, with spectra fixed as: R1 {E. coli, K. pneumoniae, S. aureus, S. pneumoniae}; R2 and R3 {E. coli, K. pneumoniae, P. aeruginosa, Acinetobacter spp., S. aureus, S. pneumoniae}; R4 {E. coli, K. pneumoniae, S. aureus, S. pneumoniae, E. faecalis, E. faecium}; R5 all eight. Bounds as in section 6. A4 is repeated with L_spec(R1) < 90% versus the same single-pathogen rules; A5/A6 are repeated for L_spec(R1) (primary of the amendment), L_spec(R2), L_spec(R3) with ALL hyperparameters frozen from development (no retuning of any model) in ONE additional, logged test access ("release run 2, exploratory"). All D2 results are labelled exploratory/post hoc in the manuscript; the pre-registered results are reported first and in full.
- 2026-12-01, after review-preparation assessment: **Deviation D3 (exploratory, specified before computing).** To check whether the pathogen-mix component (A3) reflects changes in surveillance ascertainment, compute per country the change in reported isolates of the eight pathogens per 100,000 population (World Bank SP.POP.TOTL) between 2012-2014 and 2023-2025 (log ratio), and its Spearman correlation with the mix component of the R1 decomposition; also correlate the mix component with the change in the enterococcal share (E. faecalis + E. faecium). No test data or forecasting involved (descriptive, all years).
- 2026-12-01, after internal methodological review (first round): **Deviation D4 (completion of pre-registered A6 items + additional control requested at internal review; one additional logged test access, "release run 3").** (a) Pre-registered A6 items not computed in run 1: early warning for regimen R2 and lead time (years between the first forecast with p >= 0.5 and the first observed event, per country), for the all-pathogen estimand (pre-registered) and the spectrum-restricted estimand (D2). (b) Reviewer-requested control: probabilistic persistence (B1 predictive samples, frozen method) as the early-warning comparator, evaluated identically to P. (c) Event probabilities smoothed as (k + 0.5)/(n + 1) from n = 1,000 predictive draws so that calibration is not driven by 0/1 clipping; calibration-in-the-large (intercept with slope fixed at 1) and slope both reported; country-cluster bootstrap 95% CIs (2,000 resamples) for AUROC, Brier and their P-minus-B1 differences. All hyperparameters frozen; no model is refit with new settings.
- 2026-12-01, design iteration 1, specified before downloading the data: **Deviation D5 (exploratory external check of the identification approach on isolate-level phenotypic data).** Data: DRIAMS-B (Zenodo record 5640517, CC0; routine isolates, one Swiss hospital, 2018), susceptibility categories only (no spectra, no genetic data). Units: calendar months (pseudo surveillance units), separately for E. coli and K. pneumoniae with results for ceftriaxone (3GC), gentamicin (aminoglycoside) and ciprofloxacin (fluoroquinolone). Per unit: marginal resistance a (3GC), b (AG), combined resistance m (all three), true joint resistance J (3GC and AG), computed from isolates tested for both agents. Quantities: (i) share of units in which J lies in the bounds (expected 100% when computed on the same isolates; reported as a check), (ii) bound width with and without the m-tightening, (iii) ratio J/(a*b) (dependence), (iv) absolute error in pathogen-level 3GC+AG coverage of the independence value and of the bound midpoint versus the truth, (v) missing-at-random check: a and b among isolates tested for all three agents versus all isolates tested for each agent. Not used for any model selection. If the archive cannot be obtained, U1 is dropped and reported as not done.
- 2026-12-01, D5 amendment before analysis (data inspected for structure only): DRIAMS-B isolate codes are UUIDs without dates, so calendar-month units are impossible. Units are instead 500 random sub-samples (seed 20261201) of 100 isolates drawn without replacement from isolates tested against both ceftriaxone and gentamicin (per species); m is computed among sampled isolates also tested against ciprofloxacin. Whole-sample estimates are also reported.
- 2026-12-02, design iteration 2, specified before computing: **Deviation D6 (exploratory).** U6: for each included country-year, reported invasive isolates of the eight pathogens per 100,000 population (World Bank) multiplied by (1 - L) for R1, R2, R3 and spectrum-restricted versions = reported isolates per 100,000 not covered (lower-bound-based); and, for R2, the number of reported isolates that independence would count as covered beyond the upper bound, (independence - U) x isolates, summed over countries for 2025 and over 2012-2025. U7: carbapenem-sparing margin = L(R3) - L(R2) for spectrum-restricted coverage; a country-year has a near-equivalent carbapenem-sparing combination if the margin is <= 2 percentage points; report the share of countries per year (2012, 2025) and the list for 2025. Descriptive; no test data; no significance testing.
- 2026-12-02, after internal methodological review (second round): **Deviation D7 (exploratory, added after internal review; specified before computing).** (a) Kitagawa decomposition for spectrum-restricted R1 and for windows 2012-2015 vs 2022-2025, 2016-2018 vs 2023-2025 and 2012-2014 vs 2017-2019 (pre-COVID); (b) change in R1 L for the pre-COVID window and EU median trend on the countries present in all years 2012-2025; (c) spectrum-restricted rule agreement at 85%, 90%, 95%; (d) independence error for R2 in percentage points per country-year as the Monte Carlo distribution of (independence - U), summarised by median and 95% interval; (e) 2025 regimen comparison on a common base of the six pathogens of the R2/R3 spectrum; (f) S12 pneumococcal lower limit from the Atlas "penicillin non-wild-type" indicator; (g) S13 MSSA not covered by 3GC. No test data.
- 2026-12-02, after internal code review: **Deviation D8 (implementation fix, development only).** The error-spread estimator for B1-B3 used a fixed logit sd of 0.5 when fewer than five earlier errors existed (development origins 2016-2017), which widened their intervals. Fixed (relax history requirement, then pooled h-step changes); development re-scored for B1-B3 only (results/dev_fix_summary.csv). The best development baseline becomes mean-of-last-3 (B2) instead of ARIMA (B5); the pre-registered success criterion is re-evaluated against B2 using the archived test comparisons (no new test access; test-origin intervals were unaffected because >= 5 errors were always available). Hyperparameters of all models are unchanged.
- 2026-12-02, design iteration 3, specified before computing: **Deviation D9 (exploratory).** (a) Decision consequence: for R2 (all-pathogen and spectrum-restricted), count country-years in which coverage under independence is >= t but the median upper bound U < t (independence would declare a threshold met that the data exclude), for t = 0.80, 0.85, 0.90, and the same with U's 97.5th percentile; and the number of country-years in which independence ranks R2 at or above R3 although U(R2) < L(R3). (b) Repeat D5 on DRIAMS-C (if the archive can be obtained), same design.


Note on D6: the reported-isolate translations are areas between two estimated curves scaled by participating laboratories' isolate counts; they are not counts of patients, infections or deaths, scale with laboratory participation, and are not comparable across countries. They are not used in the main text.
