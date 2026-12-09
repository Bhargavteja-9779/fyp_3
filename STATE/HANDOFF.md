# HANDOFF (updated, superseded below;  2026-12-01T22:33:42Z)

## Project
amr_3 -> Frontiers in Public Health. Bounded national syndromic coverage of empiric BSI regimens from EARS-Net 2012-2025 (416 country-years, 31 countries). Manuscript: manuscript/manuscript.md (placeholders) -> scripts/render_manuscript.py -> manuscript_rendered.md. Numbers only from results/numbers.json (scripts/make_tables.py). Tags local only (STATE/tags.md).

## Status
- Experiments: release runs 1 (prereg), 2 (D2 spectrum, exploratory), 3 (D4: A6 completion + probabilistic persistence control). 3 test accesses logged (results/test_access_log.csv).
- Revision analyses (no test access): revision1.py -> results/revision1/statistics.json (corrected Kitagawa: mix dominant 19/28 still; S8 excess over U median 2.1 pp, max 8.2; 95.4% above median U, 76.4% above 97.5% U; overdispersion phi 1.9 -> R1 decline 13 / rise 8; S1 carbapenem effect -3.4 pp in 2020-25 vs -0.7 before (EUCAST 2020 Pseudomonas I category); S9 AG-not-alone R2 loss median 5.7 pp).
- release3: spectrum R1 early warning P vs probabilistic persistence: internal Brier 0.035 vs 0.034, AUROC 0.997 vs 0.995 (no advantage); external Brier 0.107 vs 0.141. All-pathogen A6 not estimable (all events).
- E.6 gate v1 PASS (35 vs p75 29) but novelty only = p75.
- Reviews done: R00 (desk: incomplete statements), R01 (clinical, Major), R02 (novelty, Major: missed Ciccolini 2015 JAC 10.1093/jac/dku336, Hughes 2016 BMJ Open 10.1136/bmjopen-2016-012040, de Kraker 2013 CMI 10.1111/1469-0691.12028, Jeffrey 2020 WOR 10.12688/wellcomeopenres.16153.1, Vihta 2024 Commun Med 10.1038/s43856-024-00606-8, Chang 2015 10.1128/mmbr.00039-14, Lehtinen 2019 10.1371/journal.ppat.1007763, Christoff 2010 10.1086/650446, Tandogdu 2019 10.1371/journal.pone.0214710, Hashiguchi 2019, Alvarez-Uria 2018), R03 (stats, Major: Kitagawa bug, S8 misreport, etc.). Issues in REVIEW/issues.csv (all open).

## Update 2026-12-02 (after R04-R07)
Reviews R04 (code), R05 (data), R06 (deployment), R07 (competitor) done; all Major revision; issues in REVIEW/issues.csv (open). Robust core = bounds + independence error (revision6: excess median 2.0 pp, lower MC limit > 0 in 89% of country-years). NOT robust: mix>resistance (spectrum 4/28; window-dependent), 15/29 decline (post-2019 step), rule agreement (threshold-dependent), 2025 regimen ranking (common base: 3GC >=90% in 1/30), population counts.
D-012 decision + deviation D7 recorded; revision6.py done (results/revision6).

## FIX BATCH TO DO (in order)
1. R04-1: fix baseline sd fallback (forecast._pooled_error_sd: no 0.5 fallback; use h-step change sd), re-score dev B1-B3 as experiment "dev_fix" (no test access), redetermine best dev baseline, re-evaluate success criterion from archived test predictions (no new forecasts needed for B1-B3? they need re-scoring with new sd -> logged re-analysis), disclose.
2. Bugs: R04-6 (revision5 avg share over years with share>0), R04-10 (df-corrected overdispersion), R04-14 (region key collision, Cyprus), R04-17 (Kitagawa 4000 draws, per-cy seeds), R04-12 (straddle with L sampling interval), R04-15 (draw-level clamp freq), R04-16 (captions from variables), R04-8 (Fig 7 from release3 predictions), R04-5 (lead time not estimable for new crossings).
3. Manuscript restructure (D-012): abstract/results/discussion centred on bounds + independence (pp error with MC interval; drop 9,600 count & per-100k from main text), decomposition reported with spectrum + window variants, trends with pre-COVID window + constant countries, agreement at 85/90/95, 2025 common-base table, forecasting condensed + persistence recommended + "persistence nominally better" wording, model P documented honestly (equations, grids, selected config ~ full pooling) in supplement, GBM feature deviation, S12/S13 (MSSA rule drives levels: -17.9 pp), DRIAMS wording (500 per species; lower bound vs independence; overlap), R06-4 three-state categories, R06-13 implementation paragraph, R05 Atlas penicillin NWT mention, R05-11 within-network external.
4. Responses R04-R07, verifier, gate re-score; then R08-R13.

## 2026-12-04 15:5x UTC - paused by weekly usage limit
Weekly model limit reached; resets 2026-12-10 02:00 UTC. Not a human blocker: the scheduled "continue" trigger will resume at state.json next_action.
Pending: verifier round 3 and R12 (both interrupted before writing output; relaunch if not resumable), then R13 fixes, R10, R11, J.5, Part K.
Open issues: see REVIEW/issues.csv (R08, R09, R13, V2 and six R04-R07 items awaiting verification).

## 2026-12-09 - READY FOR AUTHOR SUBMISSION (user-directed, D-014)
HUMAN BLOCKER: complete manuscript/AUTHOR_VERIFICATION_CHECKLIST.md, fill the placeholders in Final_Manuscript.docx and cover_letter.docx, deposit the code on Zenodo, then submit using SUBMISSION_MANIFEST.md.
Deferred to revision: R13-6..12. Not run: R10, R11, R12, and the final verification of 48 fixes (REVIEW/issues.csv status fixed-unverified).
