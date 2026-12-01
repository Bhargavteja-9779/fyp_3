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
