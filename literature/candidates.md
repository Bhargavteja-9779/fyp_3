# E.2 Candidate research directions (amr_3), 2026-12-01

Data verified reachable from the sandbox (see STATE/LOG.md): ECDC Surveillance Atlas EARS-Net (current + 12 annual release vintages, 31 countries, 2000-2025, R/I/S/tested counts for 38 pathogen-antibiotic groups), ESAC-Net downloadable annual-report tables (xlsx), WHO GHO (GLASS SDG 3.d.2 MRSA and 3GC-R E. coli BSI proportions; GLASS-AMC total use and AWaRe, ~88 countries 2016-2024), World Bank covariates, ECDC Atlas HAI and FWD-AMR. Credentialed clinical data (MIMIC/eICU) would need a PhysioNet credential (human) and is avoided.
Search evidence: literature/search_log.csv (labels in brackets).

Scores 1-5 (5 best): Imp = importance/decision relevance; Nov = novelty opportunity given closest work; Data = data adequacy; Risk = 5 means low leakage/confounding/reviewer risk; Fit = Frontiers in Public Health, ID Epidemiology & Prevention section. Total = Imp + 1.5*Nov + Data + Risk + Fit.

| # | Direction | Closest existing work | Data | Gap / novelty opportunity | Main risks / likely objections | B2 | Imp | Nov | Data | Risk | Fit | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| C1 | Probability that each EU country meets the 2030 Council Recommendation AMR/AMC targets | Eurosurveillance 2026 "targets remain largely unmet" (43059457); PLoS Med 2025 demographic projection (41187143); NSAP 2025 ARIMA AWaRe forecasts (40220024, 39960558) [C1_EU_targets] | incidence/100k needs ECDC population-coverage tables; consumption via ESAC xlsx | probabilistic attainment with calibrated uncertainty | crowded in 2025-2026; ECDC itself reports progress | pass: population-level indicators | 5 | 2 | 3 | 3 | 5 | 19.0 |
| C2 | Hierarchical beta-binomial pooling across countries and bug-drug pairs to stabilise small-country trend detection | ECDC per-country trend tests in annual reports | EARS-Net counts | better small-area trend calls; false-alarm rates of naive tests | "methods only", limited decision link | pass | 3 | 3 | 5 | 4 | 4 | 20.5 |
| C3 | Early warning of carbapenem-resistant K. pneumoniae surges from leading indicators | SHTI 2026 event-based EARS-Net prediction (42394107) | EARS-Net + ESAC | lead-time analysis | few events (small n), crowded | pass | 4 | 2 | 3 | 2 | 4 | 16.0 |
| C4 | Consumption-resistance lagged panel / causal panel | Antibiotics 2025 (40298555); Global Health 2023 (36829210); JAC 2023 (37005341) [EARSNet_ecological] | EARS+ESAC | DML/synthetic control | very crowded; ecological confounding | pass | 3 | 1 | 4 | 2 | 5 | 15.5 |
| C5 | Synthetic-control evaluation of national stewardship plans | scattered single-country ITS | policy dates hand-curated | multi-country causal design | policy timing ambiguity; few treated units | pass | 4 | 3 | 2 | 2 | 5 | 17.5 |
| C6 | COVID-19 disruption counterfactuals for AMR | multiple 2022-2024 papers incl. ECDC | EARS-Net | - | done repeatedly | pass | 3 | 1 | 4 | 3 | 4 | 15.5 |
| C7 | Effect of the 2019 EUCAST "I" redefinition and breakpoint revisions on reported trends | CMI 2012 single-country (22925456), Belgium IPD (22677465) [C15_breakpoint_artefact] | EARS-Net R/I/S 2012-2025 | multi-country quantification of artefactual breaks | country-level data cannot separate breakpoint from true change cleanly | pass | 3 | 3 | 3 | 2 | 3 | 15.5 |
| C8 | Reliability of the SDG 3.d.2 AMR indicator (MRSA, 3GC-R E. coli) under low testing and few sites | no direct hit [C8_SDG3d2] | GHO GLASS; EARS-Net for comparison | precision/representativeness framework for a global SDG indicator | GLASS lacks site/coverage covariates in GHO; EU values identical to EARS-Net, so no true external check | pass | 4 | 4 | 2 | 2 | 5 | 19.0 |
| C9 | Systematic review of reporting quality (TRIPOD+AI) of ML AMR prediction models | several ML-for-AMR reviews 2023-2026 (36978319, 38355048, 42769426) | literature | adherence audit | incremental; reviews exist; most models are genomic (B2-adjacent) | caution | 3 | 2 | 4 | 4 | 3 | 17.0 |
| C10 | One Health animal-human ecological analysis (ESVAC/EFSA vs EARS-Net) | JIACRA joint reports (ECDC/EFSA/EMA) | animal data host not allowed yet | - | done by agencies | pass | 3 | 1 | 2 | 3 | 5 | 14.5 |
| C11 | National syndromic coverage of empiric regimens for bloodstream infection (population-level WISCA) with partial-identification bounds for combinations, temporal trends and probabilistic early warning of coverage falling below decision thresholds | WISCA hospital-level (24887215 Crit Care 2014; 38360651); Bayesian pooled WISCA for paediatric BSI (26626717 JAC 2016); neonatal regimen coverage Asia (32049298); Drug Resistance Index (22102636, 31139449) and its critique (31543998) [C11_*, DRI] | EARS-Net 8 pathogens x 31 countries x 2000-2025; ESAC consumption; release vintages for real-time hold-out | regimen-level coverage at national scale, honest bounds where joint resistance is unobserved, forecast of threshold crossings for guideline review | coverage restricted to the 8 EARS-Net pathogens; isolate mix not equal to infection incidence; bounds may be wide | pass: population-level; uses only phenotypic aggregate proportions | 5 | 4 | 4 | 3 | 4 | 22.0 |
| C12 | Forecasting benchmark for country-level %R with threshold-crossing decision analysis (10%/20% empiric thresholds) | SHTI 2026 (42394107); JGAR 2026 global ML + ITS (41421781); BMC ID 2025 ARIMA-GM China (40814036) [C12_*] | EARS-Net + vintages + GHO | rigorous probabilistic benchmark | crowded; likely sibling overlap (most obvious use of EARS-Net) | pass | 4 | 2 | 5 | 3 | 4 | 19.0 |
| C13 | Cross-border spatial spillover of resistance (spatial panel) | spatial analyses in 40298555 | EARS-Net + borders | neighbour effects | ecological, crowded | pass | 3 | 2 | 4 | 2 | 4 | 16.0 |
| C14 | Burden / cost of resistant BSI by country | Cassini 2019; ECDC burden; Spain 2025 (39708211) | needs mortality inputs | - | done; economics excluded from some sections | pass | 4 | 1 | 2 | 2 | 4 | 13.5 |
| C15 | Testing-intensity (ascertainment) bias in surveillance resistance proportions | no direct hit [X_testing_bias] | EARS-Net isolates per population (World Bank pop.) | quantify how ascertainment distorts %R comparisons and SDG indicator | identification weak: isolates/pop mixes true incidence, coverage and testing; ecological | pass | 4 | 4 | 2 | 1 | 4 | 17.0 |

Ranked: C11 (22.0) > C2 (20.5) > C1 = C8 = C12 (19.0) > ...

## E.3 Kill test (top 3)

### C11 National syndromic coverage of empiric regimens for BSI
- Only a combination of known parts? WISCA and EARS-Net are known. New: (i) national-scale regimen coverage for 30 countries over 20+ years; (ii) partial-identification (Frechet) bounds for combination regimens tightened by EARS-Net combined-resistance indicators, instead of the independence assumption used implicitly elsewhere; (iii) a prospective, release-vintage-validated early-warning rule for coverage falling below pre-specified thresholds. Survives, provided bounds are informative (checked in pre-registered analysis, failure reported).
- Simpler method as good? The comparator is the single-pathogen antibiogram threshold rule (e.g. "3GC-R E. coli > 10-20%") and the DRI. The paper must show whether coverage-based flags differ from pathogen-specific flags (RQ). If they never differ, that is a reportable null.
- Gap real? Bielicki 2016 (JAC) did Bayesian pooled WISCA for paediatric BSI with pooled surveillance, but for hospital networks, not national time series; DRI measures use-weighted resistance not syndromic regimen coverage, and was criticised as not measuring effectiveness. Gap holds.
- Data too small/biased? Large (hundreds of thousands of isolates). Bias: participating-lab coverage, deduplication is first isolate per patient-year (EARS-Net protocol), pathogen mix limited to 8 species, testing bias. Must be framed as "coverage among EARS-Net pathogens", with sensitivity analyses on pathogen weights.
- Confounding: descriptive/predictive question, no causal claim; consumption used only as predictor.
- Statistics: beta-binomial uncertainty, bootstrap, proper scoring rules; fine.
- Generalises? 30 countries, leave-country-out and temporal hold-out; does not generalise outside Europe (stated).
- Research or engineering? Research: estimand definition plus identification bounds plus decision analysis.
- Depth? Yes: 4-5 RQs.
- B2: purely phenotypic, population-level aggregates; no organism-level design. PASS.
Verdict: SURVIVES.

### C2 Hierarchical pooling for trend detection
- Mainly a methods paper; decision link (which countries get flagged) weaker; FPH reviewers may see it as statistical engineering. Simple per-country logistic trend tests may be adequate for most large countries; gain limited to small countries (MT, IS, LU, CY, EE), which limits importance. Verdict: weak; fold into C11 as the estimation engine (partial pooling) rather than a standalone paper.

### C12 Forecasting benchmark
- Closest work exists (SHTI 2026 event-based EARS-Net prediction; JGAR 2026). Most obvious use of the data, so high overlap risk with siblings fyp_1/fyp_2 (rule E.2b: higher N changes direction on overlap; this repo is N=3). Verdict: REJECT as primary; forecasting enters C11 only for the coverage estimand.

Chosen direction: C11.
