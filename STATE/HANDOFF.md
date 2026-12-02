# HANDOFF (updated, superseded below;  2026-12-01T22:33:42Z)

## Project
amr_3 -> Frontiers in Public Health. Bounded national syndromic coverage of empiric BSI regimens from EARS-Net 2012-2025 (416 country-years, 31 countries). Manuscript: manuscript/manuscript.md (placeholders) -> scripts/render_manuscript.py -> manuscript_rendered.md. Numbers only from results/numbers.json (scripts/make_tables.py). Tags local only (STATE/tags.md).

## Status
- Experiments: release runs 1 (prereg), 2 (D2 spectrum, exploratory), 3 (D4: A6 completion + probabilistic persistence control). 3 test accesses logged (results/test_access_log.csv).
- Revision analyses (no test access): revision1.py -> results/revision1/statistics.json (corrected Kitagawa: mix dominant 19/28 still; S8 excess over U median 2.1 pp, max 8.2; 95.4% above median U, 76.4% above 97.5% U; overdispersion phi 1.9 -> R1 decline 13 / rise 8; S1 carbapenem effect -3.4 pp in 2020-25 vs -0.7 before (EUCAST 2020 Pseudomonas I category); S9 AG-not-alone R2 loss median 5.7 pp).
- release3: spectrum R1 early warning P vs probabilistic persistence: internal Brier 0.035 vs 0.034, AUROC 0.997 vs 0.995 (no advantage); external Brier 0.107 vs 0.141. All-pathogen A6 not estimable (all events).
- E.6 gate v1 PASS (35 vs p75 29) but novelty only = p75.
- Reviews done: R00 (desk: incomplete statements), R01 (clinical, Major), R02 (novelty, Major: missed Ciccolini 2015 JAC 10.1093/jac/dku336, Hughes 2016 BMJ Open 10.1136/bmjopen-2016-012040, de Kraker 2013 CMI 10.1111/1469-0691.12028, Jeffrey 2020 WOR 10.12688/wellcomeopenres.16153.1, Vihta 2024 Commun Med 10.1038/s43856-024-00606-8, Chang 2015 10.1128/mmbr.00039-14, Lehtinen 2019 10.1371/journal.ppat.1007763, Christoff 2010 10.1086/650446, Tandogdu 2019 10.1371/journal.pone.0214710, Hashiguchi 2019, Alvarez-Uria 2018), R03 (stats, Major: Kitagawa bug, S8 misreport, etc.). Issues in REVIEW/issues.csv (all open).

## Update 2026-12-02
- Novelty iteration 1 done (D-010): U1 DRIAMS-B isolate-level check (scripts/driams_check.py; data at /tmp only, re-download Zenodo 5640517 DRIAMS_B.tar.gz, extract DRIAMS-B/id/2018/2018_clean.csv), U2 tightening value, U3 2025 decision table, U5 dependence ratio (revision2.py), plus revision1.py corrections and release run 3 (D4).
- Manuscript v2 rendered; style_lint 0, check_numbers 0 untraced, 55/55 refs verified and cited; abstract 265 words single paragraph.
- Responses REVIEW/response_R00..R03.md written. Running: independent verifier (updates REVIEW/issues.csv statuses, writes REVIEW/verification_R00-R03.md) and E.6 re-score (benchmark/our_scores.csv OURS_v2).

## Next three actions
1. Commit verifier and re-score outputs; run scripts/benchmark_compare.py 2; fix any issues left open; tag review-R03 and novelty-v1 (record in STATE/tags.md).
2. Review rounds R04 (code auditor), R05 (data/generalisation), R06 (deployment), R07 (competing researcher), R08 (reproduction from README), R09 (writing), R10 (AE), R11 (rejector), R12 (integrity/biosafety), R13 (busy reader) with fresh subagents using REVIEW/REVIEWER_BRIEF.md; then J.5 cycles.
3. Final packaging (K): Word manuscript with template/line numbers, cover letter, rejection_risk.md, final_audit.md.

## HUMAN BLOCKERS
- none blocking; author-only items in manuscript/AUTHOR_VERIFICATION_CHECKLIST.md.
