# Novelty map (E.5), 2026-12-01

Sources: literature/matrix.csv (54 papers, all Crossref-verified), literature/search_log.csv, literature/matrix_sources.md (132 logged queries). Claims below are about what each paper's abstract reports; full-text confirmation of the closest five is a human checklist item.

| Work | Contribution | What it does not do (relative to this project) |
|---|---|---|
| Randhawa 2014, Crit Care (10.1186/cc13901) | WISCA for critical-care infections in one centre | single centre; isolate-level data; no national scale, bounds, trends or forecasting |
| Bielicki 2016, JAC (10.1093/jac/dkv397) | Bayesian WISCA for paediatric BSI pooling 19 European hospitals | hospital isolates, not national aggregates; no partial identification of combinations; no temporal monitoring |
| Bielicki 2020, JAMA Netw Open (10.1001/jamanetworkopen.2019.21124) | neonatal sepsis regimen coverage by country, Asia, literature-derived | no routine surveillance; cross-sectional; no trend or early warning; neonatal only |
| Williams 2024, Lancet Reg Health SE Asia (10.1016/j.lansea.2023.100291) | Bayesian WISCA coverage gaps for neonatal/paediatric sepsis, regional | literature-derived, LMIC region; no time series, bounds or alerting |
| Batista 2026, Infect Dis Ther (10.1007/s40121-026-01437-x) | WISCA for adult BSI with combination regimens in one emergency department | single hospital (isolate-level, joint resistance observed); no national data, no bounds, no trends |
| Leclerc 2020, Wellcome Open Res (10.12688/wellcomeopenres.15477.2) | national-level composite resistance index for empiric therapy of infection syndromes (incl. bloodstream infection) in up to 44 countries from open datasets (ECDC Atlas, ResistanceMap, GLASS, ATLAS), interactive app | feasibility study; missing data assumed fully susceptible (reviewers asked for best/worst-case); no treatment of unobserved joint resistance for combinations; no 14-year trend or mix/resistance decomposition; no comparison with threshold rules; no validated forecasting. FOUND AFTER release run 1 via open-review search (REVIEW/real_reviewer_patterns.md #15); it was missed by the initial searches |
| Laxminarayan & Klugman 2011, BMJ Open (10.1136/bmjopen-2011-000135); Klein 2019, BMJ Glob Health (10.1136/bmjgh-2018-001315) | Drug Resistance Index: use-weighted national composite | not syndrome/regimen based; depends on consumption data; no uncertainty; criticised as not measuring effectiveness (Vandenbroucke-Grauls 2019, 10.1136/bmjgh-2019-001838) |
| Waterlow 2024, PLoS Med (10.1371/journal.pmed.1004301) | EARS-Net BSI resistance by age and sex, multilevel model | single bug-drug prevalence; no regimen coverage |
| Waterlow 2025, PLoS Med (10.1371/journal.pmed.1004579) | demographic projection of resistant BSI burden, implications for targets | single-drug counts; no coverage or decision thresholds |
| Sergounioti 2026, SHTI (10.3233/SHTI260945) | event-based prediction on annual EARS-Net series | single-drug %R; no coverage, no combinations, conference-length |
| Sibling fyp_1 (unpublished) | revisions of EARS-Net estimates between releases | no coverage estimand |
| Sibling fyp_2 (unpublished) | consumption -> resistant BSI incidence panels for EU 2030 targets | no coverage estimand |

Proposed (amr_3): the elements no listed work has, jointly:
1. (Revised 2026-12-01 after finding Leclerc 2020) National syndromic coverage from open surveillance data is NOT new (Leclerc 2020). New here: a 14-year national time series (2012-2025, 31 countries) with uncertainty, and decomposition of change into pathogen mix and within-pathogen resistance.
2. Partial identification: honest bounds for combination regimens when only marginal resistance is published, tightened with published combined-resistance indicators, with an explicit check of what an independence assumption would report (S8).
3. A decision comparison of coverage-based versus single-pathogen threshold rules (H1).
4. Probabilistic early warning of coverage falling below thresholds, evaluated on a locked temporal test and held-out countries, with a component-wise model that respects the identification bounds.

Claim revision: "first" claims are dropped for item 1; items 2-4 remain supported (no hit for partial identification of combination coverage, rule agreement, or validated coverage forecasting).
Evidence of absence: searches C11_WISCA_country, C11_prior2, C11_bayes_empiric (PubMed) and Europe PMC "EARS-Net AND empiric AND coverage/WISCA/syndromic" (182 hits screened by title, none national coverage) returned no national surveillance-based regimen coverage time series; no hit applies Frechet/partial-identification bounds to WISCA. "First" claims in the manuscript will be limited to statements of the form "to our knowledge, no previous study ..." and only for items 1-2.

## E.4 synthesis
WHAT EXISTS: WISCA methods at hospital level (isolate data, joint resistance observed); literature-based regional coverage for neonatal sepsis; national single bug-drug resistance trends and projections; a use-weighted national composite (DRI) criticised for validity.
WHAT IT FAILS TO ADDRESS: whether empiric regimens still cover the likely pathogens at the national level where guidelines are written; how to handle unobserved joint resistance in published aggregates; whether common single-pathogen threshold rules agree with regimen coverage; how early coverage loss can be anticipated.
WHY IT MATTERS: national and regional empiric-therapy guidelines and stewardship programmes use surveillance summaries; inadequate empiric therapy for BSI is associated with higher mortality.
WHAT THIS WORK ADDS: items 1-4 above.
HOW IT WILL BE TESTED: PREREGISTRATION.md A1-A6, locked temporal test and external countries.
