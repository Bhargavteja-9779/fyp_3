# Recurring criticisms in real, public peer-review reports on studies similar to ours

Scope: open peer-review reports retrieved and read in this session for ecological / surveillance-based AMR analyses, empiric-coverage (WISCA-adjacent) work, AMR forecasting and modelling, and antibiotic consumption-resistance studies. Nothing below is invented: every report in the table was fetched (as `<sub-article>` XML in the PMC full text of the published article) and read, and every example is a paraphrase of text in those reports.

## 0. Method and caveats (read first)

- Discovery: Europe PMC REST search (journals PLOS ONE/Med/GPH/NTD/CompBiol/Biol/DigHealth, eLife, F1000Research, Wellcome Open Research, BMC titles; 2017-2026). The Europe PMC `fullTextXML` endpoint returned HTTP 500 during the session, so the same PMC full-text XML was fetched through NCBI E-utilities (`efetch db=pmc`). About 3,280 candidate open-access articles were screened; about 1,000 carried review sub-articles (PLOS: `aggregated-review-documents` / `editor-report` / `author-comment`; eLife: `decision-letter` / `reply`; F1000/Wellcome: `peer-review` / `reviewer-report`). BMC-family articles had no review sub-articles in the XML (their "peer review reports" are separate files that were not retrieved), so none are included.
- 33 articles were selected for topical similarity and substantive review text, and their review sets were read (about 87 individual reviewer reports across rounds; the reviewer count per article is in the table, and "2-5" or "3-4" means the count changed between rounds). Author replies and PLOS boilerplate (data-availability, language and ethics tick-box questions, PACE/figure instructions) were excluded from all counts. Frequencies count articles (not individual reviewers) where at least one reviewer raised the point; they are conservative and based on reading plus keyword-assisted verification of sentences, so treat them as approximate (+/-2).
- Similarity is graded, not uniform. Closest to our study: #7, #8 (EARS-Net bloodstream-infection analyses), #15 (syndromic empiric-coverage tool built on EARS-Net/ATLAS/GLASS data), #17 (country-level AMR prevalence modelling with uncertainty), #30/#31 (surveillance-threshold policy modelling), #1/#4/#5/#6 (ecological consumption/policy-resistance studies). Several others (#14, #22, #25, #33, #12) are weakly related or short and mostly support the generic themes (writing, scope, limitations). I found no open review of a probabilistic-forecast-plus-early-warning paper on EARS-Net, nor of a bounds-under-unobserved-joint-resistance WISCA paper. Forecast calibration and proper scoring rules therefore appear only indirectly (#16 calibration plots, #17 temporally blocked validation).
- Round counts: some articles show both first-round and re-review text; criticisms are pooled.

## 1. Reports used

| # | Article title | Journal | Year | Article DOI / link | Where the review text was found | Reviewers |
|---|---|---|---|---|---|---|
| 1 | The distribution of antibiotic use and its association with antibiotic resistance | eLife | 2018 | https://doi.org/10.7554/elife.39435 | PMC full-text XML sub-article(s) of PMC6307856 (decision-letter, reply) | 3 |
| 2 | Metapopulation ecology links antibiotic resistance, consumption, and patient transfers in a network of hospital wards | eLife | 2020 | https://doi.org/10.7554/elife.54795 | PMC full-text XML sub-article(s) of PMC7690951 (decision-letter, reply) | 2 |
| 3 | Ecology, more than antibiotics consumption, is the major predictor for the global distribution of aminoglycoside-modifying enzymes | eLife | 2023 | https://doi.org/10.7554/elife.77015 | PMC full-text XML sub-article(s) of PMC9928423 (decision-letter, editor-report, reply) | 2 |
| 4 | Thank Martin Luther that ciprofloxacin could cure your gonorrhoea? Ecological association between Protestantism and antimicrobial consumption in 30 European countries | F1000Research | 2020 | https://doi.org/10.12688/f1000research.26709.2 | PMC full-text XML sub-article(s) of PMC9114826 (peer-review) | 3 |
| 5 | Association between intensity of STI screening and development of antimicrobial resistance in N. gonorrhoeae in 12 cities in the USA: An ecological study | F1000Research | 2018 | https://doi.org/10.12688/f1000research.15569.4 | PMC full-text XML sub-article(s) of PMC6213784 (peer-review) | 2 |
| 6 | Association between national action and trends in antibiotic resistance: an analysis of 73 countries from 2000 to 2023 | PLOS Global Public Health | 2025 | https://doi.org/10.1371/journal.pgph.0004127 | PMC full-text XML sub-article(s) of PMC12043137 (aggregated-review-documents, author-comment) | 2 |
| 7 | Antimicrobial resistance prevalence in bloodstream infection in 29 European countries by age and sex: An observational study | PLOS Medicine | 2024 | https://doi.org/10.1371/journal.pmed.1004301 | PMC full-text XML sub-article(s) of PMC10939247 (aggregated-review-documents, author-comment, editor-report) | 3 |
| 8 | Combining demographic shifts with age-based resistance prevalence to estimate future antimicrobial resistance burden in Europe and implications for targets: A modelling study | PLOS Medicine | 2025 | https://doi.org/10.1371/journal.pmed.1004579 | PMC full-text XML sub-article(s) of PMC12585039 (aggregated-review-documents, author-comment, editor-report) | 3 |
| 9 | Collateral impacts of pandemic COVID-19 drive the nosocomial spread of antibiotic resistance: A modelling study | PLOS Medicine | 2023 | https://doi.org/10.1371/journal.pmed.1004240 | PMC full-text XML sub-article(s) of PMC10241372 (aggregated-review-documents, author-comment, editor-report) | 3-4 |
| 10 | Implications of reducing antibiotic treatment duration for antimicrobial resistance in hospital settings: A modelling study and meta-analysis | PLOS Medicine | 2023 | https://doi.org/10.1371/journal.pmed.1004013 | PMC full-text XML sub-article(s) of PMC10270346 (aggregated-review-documents, author-comment, editor-report) | 3 |
| 11 | Sales of antibiotics and hydroxychloroquine in India during the COVID-19 epidemic: An interrupted time series analysis | PLOS Medicine | 2021 | https://doi.org/10.1371/journal.pmed.1003682 | PMC full-text XML sub-article(s) of PMC8248656 (aggregated-review-documents, author-comment, editor-report) | 3 |
| 12 | Outpatient antibiotic prescribing during the first two years of the COVID-19 pandemic: A nationwide register-based time series analysis | PLOS ONE | 2023 | https://doi.org/10.1371/journal.pone.0296048 | PMC full-text XML sub-article(s) of PMC10727428 (aggregated-review-documents, author-comment, editor-report) | 2 |
| 13 | Variation in antibiotic prescription rates in febrile children presenting to emergency departments across Europe (MOFICHE): A multicentre observational study | PLOS Medicine | 2020 | https://doi.org/10.1371/journal.pmed.1003208 | PMC full-text XML sub-article(s) of PMC7444592 (aggregated-review-documents, author-comment, editor-report) | 3 |
| 14 | Evaluating empiric antibiotic prescribing for hospitalized children in Mozambique through the introduction of a quarterly syndromic antibiogram: An implementation science protocol | PLOS ONE | 2024 | https://doi.org/10.1371/journal.pone.0306511 | PMC full-text XML sub-article(s) of PMC11315278 (aggregated-review-documents, author-comment, editor-report) | 2 |
| 15 | Feasibility of informing syndrome-level empiric antibiotic recommendations using publicly available antibiotic resistance datasets | Wellcome Open Research | 2019 | https://doi.org/10.12688/wellcomeopenres.15477.2 | PMC full-text XML sub-article(s) of PMC7327722 (peer-review) | 3 |
| 16 | Using machine learning to guide targeted and locally-tailored empiric antibiotic prescribing in a children's hospital in Cambodia | Wellcome Open Research | 2018 | https://doi.org/10.12688/wellcomeopenres.14847.1 | PMC full-text XML sub-article(s) of PMC6352926 (peer-review) | 2 |
| 17 | Prioritization of antimicrobial resistance surveillance of gram-negative pathogens - a stacked modelling approach | Wellcome Open Research | 2026 | https://doi.org/10.12688/wellcomeopenres.25696.1 | PMC full-text XML sub-article(s) of PMC13555039 (reviewer-report) | 2 |
| 18 | Trends in antimicrobial resistance amongst Salmonella Paratyphi A isolates in Bangladesh: 1999-2021 | PLOS Neglected Tropical Diseases | 2023 | https://doi.org/10.1371/journal.pntd.0011723 | PMC full-text XML sub-article(s) of PMC10659154 (aggregated-review-documents, author-comment, editor-report) | 2 |
| 19 | Trends in antimicrobial resistance amongst Salmonella Typhi in Bangladesh: A 24-year retrospective observational study (1999-2022) | PLOS Neglected Tropical Diseases | 2024 | https://doi.org/10.1371/journal.pntd.0012558 | PMC full-text XML sub-article(s) of PMC11482714 (aggregated-review-documents, author-comment, editor-report) | 2-5 |
| 20 | Microbiome-pathogen interactions drive epidemiological dynamics of antibiotic resistance: A modeling study applied to nosocomial pathogen control | eLife | 2021 | https://doi.org/10.7554/elife.68764 | PMC full-text XML sub-article(s) of PMC8560094 (decision-letter, reply) | 3 |
| 21 | Visualization of multidrug-resistant bacterial infection trends in the intensive care units | PLOS ONE | 2025 | https://doi.org/10.1371/journal.pone.0330765 | PMC full-text XML sub-article(s) of PMC12393710 (aggregated-review-documents, author-comment, editor-report) | 2+ |
| 22 | Machine learning for predicting antimicrobial resistance in critical and high-priority pathogens: A systematic review considering antimicrobial susceptibility tests in real-world healthcare settings | PLOS ONE | 2025 | https://doi.org/10.1371/journal.pone.0319460 | PMC full-text XML sub-article(s) of PMC11856330 (aggregated-review-documents, author-comment, editor-report) | 3 |
| 23 | A socio-ecological System Dynamics model of antimicrobial use and resistance | PLOS ONE | 2026 | https://doi.org/10.1371/journal.pone.0347021 | PMC full-text XML sub-article(s) of PMC13094956 (aggregated-review-documents, author-comment, editor-report) | 2 |
| 24 | Targeted surveillance strategies for efficient detection of novel antibiotic resistance variants | eLife | 2020 | https://doi.org/10.7554/elife.56367 | PMC full-text XML sub-article(s) of PMC7326491 (decision-letter, reply) | 2 |
| 25 | Global trends in antimicrobial use in food-producing animals: 2020 to 2030 | PLOS Global Public Health | 2023 | https://doi.org/10.1371/journal.pgph.0001305 | PMC full-text XML sub-article(s) of PMC10021213 (aggregated-review-documents, author-comment) | 3 |
| 26 | Monitoring antimicrobial resistance trends from global genomics data: amr.watch | PLOS Global Public Health | 2025 | https://doi.org/10.1371/journal.pgph.0005256 | PMC full-text XML sub-article(s) of PMC12643278 (aggregated-review-documents, author-comment, editor-report) | 3 |
| 27 | Using interpretable machine learning to predict bloodstream infection and antimicrobial resistance in patients admitted to ICU: Early alert predictors based on EHR data to guide antimicrobial stewardship | PLOS Digital Health | 2024 | https://doi.org/10.1371/journal.pdig.0000641 | PMC full-text XML sub-article(s) of PMC11482717 (aggregated-review-documents, author-comment) | 3 |
| 28 | Does plasmid-based beta-lactam resistance increase E. coli infections: Modelling addition and replacement mechanisms | PLOS Computational Biology | 2022 | https://doi.org/10.1371/journal.pcbi.1009875 | PMC full-text XML sub-article(s) of PMC8947615 (aggregated-review-documents, author-comment, editor-report) | 3 |
| 29 | Global diversity and antimicrobial resistance of typhoid fever pathogens: Insights from a meta-analysis of 13,000 <i>Salmonella</i> Typhi genomes | eLife | 2023 | https://doi.org/10.7554/elife.85867 | PMC full-text XML sub-article(s) of PMC10506625 (decision-letter, editor-report, reply) | 3 |
| 30 | Adaptive guidelines for the treatment of gonorrhea to increase the effective life span of antibiotics among men who have sex with men in the United States: A mathematical modeling study | PLOS Medicine | 2020 | https://doi.org/10.1371/journal.pmed.1003077 | PMC full-text XML sub-article(s) of PMC7122693 (aggregated-review-documents, author-comment, editor-report) | 3 |
| 31 | Evaluating spatially adaptive guidelines for the treatment of gonorrhea to reduce the incidence of gonococcal infection and increase the effective lifespan of antibiotics | PLOS Computational Biology | 2022 | https://doi.org/10.1371/journal.pcbi.1009842 | PMC full-text XML sub-article(s) of PMC8863219 (aggregated-review-documents, author-comment, editor-report) | 2 |
| 32 | Biased sampling driven by bacterial population structure confounds machine learning prediction of antimicrobial resistance | PLOS Biology | 2025 | https://doi.org/10.1371/journal.pbio.3003539 | PMC full-text XML sub-article(s) of PMC12707637 (aggregated-review-documents, author-comment, editor-report) | 2 |
| 33 | Ethiopian antimicrobial consumption trends in human health sector: A surveillance report 2020-2022 | PLOS ONE | 2025 | https://doi.org/10.1371/journal.pone.0319295 | PMC full-text XML sub-article(s) of PMC11870371 (aggregated-review-documents, author-comment, editor-report) | 2 |

(Report numbers #1-#33 are used throughout the rest of this file.)

## 2. Recurring criticisms by theme

Frequency = number of the 33 articles in which at least one reviewer raised the point. Themes are ordered by frequency.

### T1. Writing, notation, figures and abstract clarity (17/33)
Reports: 2, 3, 5, 6, 7, 8, 10, 11, 12, 15, 16, 21, 22, 24, 25, 29, 32.
- #3: too many near-identical acronyms hurt readability; panels and axes should be organised so the numbers carry meaning.
- #7, #8: model equations use undefined or inconsistent indices (what is i, c, l, t), coding of a 0/1 sex variable unstated; Fig. 1 colours for the two groups were hard to tell apart; tables 1 and 2 could be merged.
- #16: calibration and ROC panels should state whether they show one resampling iteration; figures should share labelling conventions.
- #5, #21: abstract wording over- or under-states findings, or is unclear; "positive association" implies significance.
What a strong paper does: define every symbol and index once; one acronym per concept; colour-blind-safe, direct-labelled figures; state in each caption what is plotted (one run vs aggregate, which period); make the abstract state design, data source, N, and the headline effect with uncertainty.

### T2. Surveillance sampling, representativeness and data-source coverage (17/33)
Reports: 1, 2, 3, 5, 7, 11, 12, 15, 17, 19, 21, 22, 26, 27, 29, 32, 33.
- #7 (PLOS Medicine, EARS-Net analysis): EARS-Net is opportunistic, labs submit what they receive, so differences in sampling and processing can create or hide apparent country differences.
- #15 (two reviewers): describe, for every dataset, the sample-selection rule (first isolate per patient/species/year, blood vs other, hospital vs community); warn that estimates are not necessarily representative; show the number of isolates behind each estimate.
- #17: passive laboratory surveillance may over-represent resistant isolates; models trained on heterogeneous sources then applied elsewhere raise transportability concerns.
- #1: usage data were outpatient but resistance data mainly hospital and a small sample, a "major caveat"; #3 asked for subsampling analyses and a metadata breakdown to quantify sampling bias.
What a strong paper does: add a dedicated "representativeness" subsection (coverage per country-year, hospital/blood-culture rates per population, change in participating labs over time); run sensitivity analyses restricted to country-years with high coverage or stable lab sets; show n isolates behind every estimate and suppress or flag sparse cells; avoid language implying national truth where coverage is partial.

### T3. Model choice, specification and validation (17/33)
Reports: 1, 7, 8, 9, 10, 13, 16, 17, 20, 21, 23, 26, 27, 28, 30, 31, 32.
- #17 (surveillance-prioritisation model): validation by stratified random split does not match the intended use (predicting countries with no data); do leave-one-country-out, leave-one-region-out or temporally blocked validation, or soften claims.
- #27: no external validation, class imbalance, small single-site data; #26: no benchmark against reference (phenotypic) data.
- #7: why a quadratic age term, and justify priors (weakly regularising vs uninformative); #8/#10: state exactly how the model was fitted, goodness-of-fit and algorithm; #23: purely theoretical model needs at least one empirical calibration example.
What a strong paper does: validate in the way the model will be used (hold out countries and the most recent years, rolling-origin for forecasts), compare against simple baselines (persistence, linear trend, last-value, threshold rule), report calibration as well as discrimination, justify priors and functional forms, and give full model specification including notation and fitting diagnostics.

### T4. Missing data, between-country heterogeneity and data harmonisation (11/33)
Reports: 4, 7, 8, 13, 15, 16, 17, 18, 22, 26, 33.
- #15: "if data is missing, full susceptibility is assumed" is a strong assumption needing a best-case/worst-case sensitivity analysis (possibly built into the tool); rename "missing isolates" if records are merely incomplete; do not double-count ECDC data that is already inside ResistanceMap/GLASS.
- #17: harmonising blood/CSF surveillance with multi-specimen data and recoding "intermediate" as resistant is central rather than peripheral; provide sensitivity on comparable subsets.
- #8: include the missing-data analysis in the paper, not by citation; #13: justify missing-at-random and report how many were excluded and whether they differ.
What a strong paper does: tabulate completeness by country-year and test-panel; treat missing joint-resistance information with explicit bounds or multiple scenarios rather than a single imputation; report results with and without the least complete countries; check that no source is counted twice.

### T5. Clinical relevance, actionability and practical use (11/33)
Reports: 8, 9, 12, 13, 15, 17, 21, 22, 26, 27, 31.
- #15: the real decision is whether to prescribe antibiotics at all, not which line; many syndromes (bacteraemia presenting only as fever) are not known to be bacterial, so the "confident bacterial infection" estimand must be stated up front.
- #8: why were these bug-drug pairs chosen? aminopenicillins for E. coli are no longer first-line, so the result may be of limited clinical meaning.
- #26: demonstrate utility with end users, give concrete examples (forecasting, outbreak alerts, stewardship); #22: add actionable insights; #31: the proposed policy would be hard to communicate and some claims rely on an unrealistic threshold change.
What a strong paper does: pre-state the clinical question and estimand (empiric choice for suspected BSI before pathogen is known), limit to regimens that guidelines actually use, report absolute coverage differences and the number of additional patients covered/uncovered, and say plainly what a decision-maker would do differently.

### T6. Sensitivity analyses and stated assumptions (7/33)
Reports: 3, 7, 15, 17, 23, 30, 31.
- #30: results may depend on critical assumptions (time window, number of agents); show sensitivity; #31: does the conclusion hold if incidence is rising rather than at equilibrium; #7: refit without the age-squared term; #3: robustness to subsampling.
What a strong paper does: a pre-planned sensitivity grid (breakpoint set, deduplication rule, country exclusions, window length, prior), reported in a compact supplement table, with a one-line conclusion about robustness in the main text.

### T7. Causal language and over-interpretation (7/33)
Reports: 4, 5, 6, 8, 17, 21, 31.
- #17: covariate-importance scores read as mechanistic drivers; separate predictive from causal language. #8: "effect of" is acceptable only if causality can be inferred. #21: the claim that the method helps identify factors for reducing infection is not shown. #31: abstract claims overstated.
What a strong paper does: describe associations and predictions as such in title, abstract and discussion; avoid "impact", "effect", "driver" unless identified; state that surveillance-based coverage is an estimate for the surveilled population.

### T8. Scope justification and reporting standards (7/33)
Reports: 3, 6, 7, 8, 14, 21, 23.
- #3: justify focus on aminoglycosides; #6: use STROBE, state design, countries and selection criteria; #14: too many objectives, give sample-size reasoning; #21: reasons for comparing two five-year windows and selecting ICUs; #7: why exclude age 0 and use age 1 as the cut.
What a strong paper does: a short "choices and rationale" table (pathogens, regimens, years, countries, exclusion rules) and a completed reporting checklist (STROBE / RECORD / GATHER-style).

### T9. Confounding, ecological fallacy and reverse causality (6/33)
Reports: 1, 2, 4, 5, 6, 9.
- #4: ecological analysis raises the ecological fallacy; inadequate covariates; country-internal heterogeneity (e.g. regional splits, Cyprus) undermines the aggregate. #5: reverse causality, places with more resistance may screen more; #6: exposure-outcome timing (policy action in one year, structural outcomes in the next) does not fit an exposure-outcome definition; #9: omitted infection-control capacity as a driver.
What a strong paper does: state the unit of inference, add the main economic/health-system covariates, test lagged exposures, and say explicitly that country-level coverage does not describe any individual patient.

### T10. Time-trend and temporal design (6/33)
Reports: 5, 6, 11, 18, 21, 31.
- #11: lag between stockist sales and patient use, whether a decline reflects access or need; #18: describe the regression used for trend lines; #21: justify the two periods and ICU selection; #6: exposure timing; #5: analyse fold change vs level.
What a strong paper does: specify lags, seasonality and autocorrelation handling, justify windows, and show a pre-registered rolling-origin evaluation for forecasts.

### T11. Denominators, case definitions and deduplication (6/33)
Reports: 2, 6, 15, 18, 19, 21.
- #15: report the selection rule (first isolate per patient/year) for each source; #18: give denominators for the samples examined each year; #6: table of numerators and denominators for each indicator; #2: how patient-level non-independence of repeat samples is handled.
What a strong paper does: define the episode, deduplicate (first isolate per patient per species per period), publish counts of isolates, tests and BSI episodes per country-year in a table.

### T12. Breakpoints and susceptibility-testing methods (6/33)
Reports: 5, 15, 17, 18, 19, 21.
- #15: state the type and year of breakpoints applied to MIC data without S/I/R; also AST method and whether data are central or local. #18/#19: why MIC for some isolates and disk diffusion for others, and the criteria for which isolates underwent MIC testing; #21: how carbapenem resistance was detected; #17: reclassifying intermediate as resistant.
What a strong paper does: describe EUCAST version changes across 2012-2025, treat I as a distinct category (or run both ways), and show that trends are not breakpoint artefacts.

### T13. Uncertainty and interval estimation (5/33)
Reports: 8, 11, 17, 30, 31.
- #8: give 95% CIs as well as p values; #11: how were the CIs around proportions produced; #17: uncertainty should enter ranking/categorisation directly; #30: results lack uncertainty assessment; #31: using a t-distribution for binomial proportions is not best practice, bounds can leave [0, 1].
What a strong paper does: Wilson/Jeffreys or Bayesian intervals for proportions, propagate uncertainty to coverage and forecast quantities, rank with probabilities rather than point estimates.

### T14. Reproducibility, data and code (5/33)
Reports: 6, 17, 18, 21, 33.
- #21: provide the script; #18: underlying data not made available; #6: name dataset versions and DOIs; #17: reproducibility should be addressed explicitly. (Positive example #15: a reviewer cloned the repository and ran the app in under a minute.)
What a strong paper does: archive code and derived data with a DOI, pin dataset versions/download dates, state what cannot be shared (EARS-Net access conditions) and offer a synthetic dataset.

### T15. Limitations visibility (6/33)
Reports: 6, 11, 14, 22, 26, 27.
- #26: put metadata incompleteness in the abstract and introduction; #6: add a methodological considerations section; #14: add expected limitations; #22: say how heterogeneity affects generalisability.
What a strong paper does: states limitations specific to the inference (not generic) and places the main one in the abstract.

### T16. Positioning against prior literature and novelty (5/33)
Reports: 4, 13, 15, 20, 32.
- #15: the "composite resistance index" is not new, WISCA is the same idea; move that to the introduction and present the novelty honestly. #20: is the main point new relative to earlier theory? #13: many papers already document variation, so the question should be sharper. #32: older literature on phylogenetic non-independence was missing.
What a strong paper does: frame the contribution against WISCA literature, EARS-Net/ECDC analyses and prior forecasting papers; say what is new (bounds, forecasting, comparison with single-pathogen thresholds).

### T17. Resistance thresholds and decision rules (3/33)
Reports: 15, 30, 31.
- #15: why 15% (justify per syndrome); when there is no data on the first-line drug, collect data rather than recommend the second line; the recommendation table and flow chart were inconsistent. #30/#31: abstract claims depend on raising a threshold (e.g. 5% to 6.5%) unlikely in practice.
What a strong paper does: shows results across a range of thresholds (not just one), and reports where a threshold rule and the coverage estimate disagree.

### T18. Multiple testing, dichotomising significance, selective reporting (3/33)
Reports: 2, 5, 7.
- #7: multiple hypothesis testing, explain why a multilevel Bayesian design mitigates it; #2: repeated significant/non-significant dichotomising is at odds with current statistical thinking; #5: reporting only the drug where the association was strong (azithromycin, cefixime) and not ceftriaxone looks tendentious.
What a strong paper does: pre-specify the primary contrasts, report all drug-pathogen combinations (heatmap), emphasise effect sizes with intervals.

## 3. Checklist of the most frequent concrete demands (ordered by frequency)

1. (17) Define every symbol, index and acronym; make figures self-explanatory (state what is shown, avoid red/green, label directly); write a self-contained abstract (T1).
2. (17) Describe and quantify surveillance representativeness: coverage, sampling frame, hospitals/labs participating, isolates per estimate; show restricted-coverage sensitivity analyses (T2).
3. (17) Validate the way the model will be used: leave-one-country-out and time-blocked validation, baselines, calibration and external checks (T3).
4. (11) Report missing-data patterns and handle them explicitly (bounds or best/worst scenarios); harmonise sources and avoid double-counting overlapping datasets (T4).
5. (11) State the clinical question/estimand and why the chosen pathogen-drug regimens matter; show actionable output and concrete use cases (T5).
6. (7) Provide sensitivity analyses for key assumptions (window, priors, exclusions, functional form) (T6).
7. (7) Remove causal or "effect of" language unless identified; separate prediction from mechanism (T7).
8. (7) Justify pathogens, regimens, years, exclusions, age cuts; follow a reporting checklist (T8).
9. (6) Address confounding, reverse causality and the ecological fallacy; add covariates and lagged exposures (T9).
10. (6) Specify temporal design: lags, windows, trend method, comparison periods (T10).
11. (6) Give denominators, isolate and episode counts and deduplication rules per source and year (T11).
12. (6) Document breakpoints, AST methods and intermediate categories; show robustness to breakpoint changes (T12).
13. (6) Put specific limitations early, including in the abstract (T15).
14. (5) Give appropriate intervals for proportions and propagate uncertainty to coverage, forecasts and rankings (T13).
15. (5) Release code, derived data and dataset versions; state access restrictions (T14).
16. (5) Position against earlier WISCA/composite-resistance and forecasting work; do not overclaim novelty (T16).
17. (3) Justify resistance thresholds, show a range, handle no-data cases (T17).
18. (3) Avoid dichotomising significance; report all outcomes, not only favourable ones; address multiplicity (T18).
19. (1 report, 2 reviewers) Do not call dataset agreement "accuracy" when no gold standard exists; use "concordance/agreement" (#15).
20. (1) Remove double-counting when one surveillance source is contained in another (#15).
21. (1) State the bacterial-infection assumption explicitly, since the larger stewardship question is whether to prescribe at all (#15).
22. (1) Use STROBE (or equivalent) and state study design and country list in the abstract (#6).

## 4. Direct implications for our study (derived from the above)

- Our EARS-Net country-level, WISCA with joint-resistance bounds, forecasting design lines up with the most frequent concerns (T2 representativeness, T3 validation, T4 missing data). Report coverage, deduplication and country-year counts in a table, and run leave-one-country-out and temporally blocked validation with simple baselines.
- Best-case/worst-case handling of unobserved joint resistance (#15) is precisely what reviewers asked for; keep it prominent, and keep an assumption-free bounds figure beside the point estimates.
- Justify the choice of single-pathogen thresholds and show how conclusions change across thresholds (T17).
- Use associative language for comparisons, and state that coverage is for the surveilled BSI population, not for any individual patient (T7, T9).
- Archive code and derived data and cite EARS-Net data version (T14).
