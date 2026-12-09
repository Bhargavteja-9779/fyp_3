# Decisions

## 2026-12-01T16:25:43Z D-001 Project identity
Repo name is fyp_3, not amr_3; N=3 is read from the trailing number. Project ID amr_3.
Sibling repos are named fyp_<k> under the same owner, so E.2b checks fyp_1..fyp_13.

## 2026-12-01T16:25:43Z D-002 Network environment
Alternatives: (a) stay on Default (no literature/data hosts reachable; project impossible),
(b) switch to sibling env fyp_1/fyp_2, (c) create own env. Chose (c) so this repo's hosts are
independent of siblings' environments.

## 2026-12-01T16:54:32Z D-003 Target journal: Frontiers in Microbiology
Alternatives: Frontiers in Public Health (median 69 d, D.4 score 3.80), ASHE (77.5 d, Q1 unverified, 3.40), Lancet Infect Dis (artefact-laden timeline, little computational AMR, 2.65).
Reason: highest D.4 score (4.50): fastest clean measured median (58 d, 78% <=90 d), largest computational AMR volume (314 PubMed hits / 2 y), mirror-reported Q1.
Risk accepted: quartile not confirmed by Clarivate directly -> human verification item. If JCR shows Q2, switch to Frontiers in Public Health (next best, mirror-reported Q1).
Note: CID raw median 41.5 d is an artefact (42% of intervals <14 d); sensitivity median 94 d -> rejected.

## 2026-12-01T16:57:25Z D-004 Target journal changed: Frontiers in Microbiology -> Frontiers in Public Health
Evidence: Frontiers in Microbiology, section Antimicrobials, Resistance and Chemotherapy, scope page (accessed 2026-12-01): "Computational predictions alone, without experimental validation, are not considered" and it discourages "routine antimicrobial susceptibility or epidemiological prevalence studies that do not yield new biological insight" and "economic impact analysis". Part A.1 (computational only) and B2 (no mechanistic/genetic work) make FMICRO a scope failure (hard filter 5).
Frontiers in Public Health, Infectious Diseases: Epidemiology and Prevention section, explicitly welcomes population-level surveillance, intervention evaluation, One Health AMR and statistical/ML surveillance methods. Next-best D.4 score (3.80), measured median 69 d (<=90 d filter met; >60 d preference not met -> flagged).

## 2026-12-01T17:05:26Z D-005 Research direction: C11 national syndromic coverage of empiric BSI regimens
Alternatives scored in literature/candidates.md (15 directions). C11 highest total (22.0). C12 (forecast benchmark) and C1 (EU targets) rejected as crowded and overlapping siblings (fyp_2 does EU targets; fyp_1 does release revisions). C2 folded into C11 as estimation engine.
Constraint adopted: no release-vintage analysis (fyp_1 territory); no causal consumption->resistance modelling or target attainment (fyp_2 territory).

## 2026-12-01T17:20:35Z D-006 Bug fix in P (development, quick mode)
Hypothesis: P's quick-mode CRPS (~15 pp vs ~2.5 pp for baselines) was an implementation error. Diagnosis: reconstruction at the origin matched observed L exactly; pooled statistics for pathogen-mix components were computed on raw counts instead of log-ratios vs E. coli, inflating innovation sd. Fix: compute pooled drift/sd on log-ratios. Evaluated on development quick subset only (6 internal countries, origins 2018-2019). No test data involved.

## 2026-12-01T17:42:27Z D-007 After release run 1: degenerate H1, S1 bug, forecasting null
Findings: (a) all-pathogen 3GC coverage < 90% in all 416 country-years (intrinsic resistance), so H1 is degenerate (kappa 0) and A6 not estimable; (b) S1 implementation error for R-only groups (MRSA, HLG); (c) P not better than ARIMA (internal diff -0.05, CI -0.38 to 0.25) or persistence (+0.15) on locked test; worse than ARIMA externally.
E.6.5 upgrade options considered: U1 fix S1 (bug); U2 spectrum-restricted coverage as exploratory amendment (clinically meaningful threshold use); U3 present pre-registered S8 (independence overstates combination coverage beyond bounds in 95% of country-years) as a main methodological result (it was pre-registered); U4 report forecasting null with persistence/ARIMA as recommended simple tools; U5 country-level list of where acquired resistance pushes spectrum coverage below 90%. Rejected: re-tuning P on test results (would be test-set fitting); adding new models after test (fishing).
Chosen: U1, U2 (one extra logged test access, frozen configs), U3, U4, U5. Documented in PREREGISTRATION Deviations D1, D2 before computing.

## 2026-12-01T17:46:22Z D-008 Prior art found late: Leclerc et al. 2020 (Wellcome Open Res)
National syndromic composite index from open datasets incl. ECDC Atlas. Consequence: novelty claim 1 (national syndromic coverage from surveillance) withdrawn as "first"; contribution reframed around (i) partial identification + demonstration that independence violates data-implied bounds (pre-registered S8), (ii) 14-year trends with mix/resistance decomposition, (iii) agreement with threshold rules (incl. degenerate pre-registered H1 and exploratory spectrum-restricted analysis), (iv) validated forecasting/early warning (null for P vs simple baselines). Searches missed it because it uses "composite resistance index" wording; added to matrix (55 rows). R2 novelty reviewer must search wording variants.


## 2026-12-01 D-009 Title (H.2)
25 candidates scored 1-5 on: states finding/question, non-specialist clarity, search terms, specificity, no hype, length/no acronyms (scores in this entry's generating script, kept in STATE/titles.tsv). Top 5:
- 27/30 What share of bloodstream infection pathogens do empiric antibiotic regimens cover? A surveillance study of 31 European countries (18 words)
- 27/30 Empiric antibiotic coverage of bloodstream infections in Europe declined in half of countries, 2012-2025 (14 words)
- 27/30 Empiric antibiotic coverage of bloodstream infection pathogens in Europe, 2012-2025: estimates with bounds from national surveillance (16 words)
- 27/30 Empiric antibiotic coverage for bloodstream infection in 31 European countries: bounded estimates from aggregate surveillance, 2012-2025 (16 words)
- 27/30 Bounding empiric antibiotic coverage of bloodstream infection pathogens from national surveillance data in 31 European countries, 2012-2025 (17 words)
Chosen: "Bounding empiric antibiotic coverage of bloodstream infection pathogens from national surveillance data in 31 European countries, 2012-2025" (states the method-finding without claiming more than shown; the decline-led title overstates since coverage rose in some countries). Running title: "Bounded empiric antibiotic coverage in Europe".

## 2026-12-01T22:34:25Z D-010 E.6.5 novelty iteration 1 (trigger: R02 MAJOR novelty issues 1-4)
Diagnosis: national coverage indices (Ciccolini 2015, Hughes 2016, Leclerc 2020), pathogen-mix shifts (de Kraker 2013), naive-forecast superiority (Jeffrey 2020, Vihta 2024) and co-resistance dependence (Chang 2015, Lehtinen 2019) are established. What remains new (R02 confirmed): partial-identification bounds for combination coverage from aggregates; decomposition; the specific demonstration with EARS-Net combined indicators. Weakness: bounds unvalidated (R00 scorer weakness 1), matter for one regimen (R02-5).
Upgrades proposed (each B2-safe, phenotypic/aggregate only):
U1 External validation of the bounds on open isolate-level phenotypic AST data (DRIAMS, CC0, Zenodo 5640517): compute marginals and the analogue of the combined indicator, form bounds, check that the observed joint coverage lies inside, measure width with/without tightening and the error of independence. Converts a definitional result into a validated method. Prior-art check: no AMR study validating Frechet bounds found by R02 (100 queries) or by us.
U2 Generalise the bounds beyond R2: use EARS-Net combined indicators for P. aeruginosa ("at least three of five") and Acinetobacter ("FQ+AG+carbapenem") to bound R2/R3-type combinations for these species; report untightened vs tightened widths for R2 and R6 (R02-5).
U3 Worked decision example (R01-13): for 2025, list per country which regimens reach 90% spectrum coverage (lower bound) and where the E. coli rule and the coverage rule lead to a different 3GC decision; reframe RQ3 as a decision analysis.
U4 Reframe forecasting as confirmatory replication of Jeffrey 2020 / Vihta 2024 on a bounded coverage target with a locked test, reporting the probabilistic persistence control (release run 3). No new model work.
U5 Co-resistance dependence indicator: ratio of combined resistance to the independence product (R02-4) by country-year and trend, as a descriptive surveillance indicator with uncertainty.
Chosen: U1 (core), U2, U3, U4, U5. Rewording-only changes are not counted as upgrades.

## 2026-12-02T03:29:47Z D-011 E.6 gate v2 FAIL (significance 2 < median 3) -> novelty iteration 2
Diagnosis: after honest narrowing, the paper lacks a population-scale or stewardship-relevant translation. Upgrades considered: U6 population translation (reported invasive isolates per 100,000 not covered, and isolates misclassified as covered by independence, summed for Europe); U7 carbapenem-sparing analysis (countries where 3GC+AG lower bound is within 2 pp of carbapenem coverage, trend 2012-2025); U8 mortality translation with published odds ratios (rejected: assumption-heavy, causal transfer from US cohorts); U9 copula-based joint models (rejected: no data to identify dependence beyond the combined indicator; adds assumption); U10 second isolate-level dataset (DRIAMS-C/D, 12-43 GB; deferred, bandwidth). Chosen U6, U7 (both from existing data, descriptive, exploratory D6).

## 2026-12-02T08:12:33Z D-012 Restructure after R05-R07 control analyses
Robust: independence overstates combination coverage (survives leave-one-out, size restriction, conservative indicator). Not robust: "mix > resistance" (reverses within spectrum; window-dependent), "coverage fell in 15/29" (post-2019 step), rule agreement (threshold-dependent), 2025 regimen ranking (different denominators), population counts (scale with participation; area between curves).
Decision: centre the paper on partial identification and the independence error; report trends, decomposition and rule agreement as secondary descriptive results with their sensitivity (windows, spectrum, thresholds, constant country set); replace population counts with percentage-point error and Monte Carlo intervals; 2025 regimen table on a common 6-pathogen base; forecasting condensed, persistence recommended; add S12 (pneumococcal non-wild-type indicator) and S13 (MSSA not covered by 3GC). Deviation D7 records these review-driven analyses (exploratory).

## 2026-12-02T08:25:13Z D-013 E.6 gate v4 FAIL (significance 2) -> novelty iteration 3
Upgrades: U8 decision consequence of independence (country-years where independence-based coverage of 3GC+AG meets a threshold that the data-implied upper bound U cannot meet, at 80/85/90%, all-pathogen and spectrum-restricted; also where independence changes the ranking of R2 vs R3). U9 second isolate-level site: DRIAMS-C (12.4 GB, CC0) same check as D5. Rejected: head-to-head with Ciccolini/Hughes indices (their inputs are not public at country-year level).

## D-014 (2026-12-09) Submit now; remaining review rounds deferred (user-directed)
The user instructed: "Focus on novelty; if novelty is good, submit; small changes can follow in review round 1." The novelty re-check passed (REVIEW/novelty_recheck_2026-12-09.md). The R13 MAJOR framing issues were fixed (title, abstract and conclusions narrowed; bases and exploratory status labelled). The following were NOT done, and the deviation from MASTER_PROMPT J.5/K.7 is recorded:
- R10, R11 and R12 review rounds
- final independent verification of 48 fixes
- two consecutive minor-only J.5 cycles
- R13-6 to R13-12 (presentation)
Status: ready for author submission, pending the author-only items.
