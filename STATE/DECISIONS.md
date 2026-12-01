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
