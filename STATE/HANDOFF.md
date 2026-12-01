# HANDOFF (updated 2026-12-01T16:53:45Z)
## Done
- C.1 bootstrap; 0.1 candidate list (36 journals); 0.2 PubMed timeline samples (32 measurable, 60 articles each) + scope counts.
- Leading choice: Frontiers in Microbiology (median sub->acc 58 d, n=60, 78% <=90 d, 314 computational AMR papers in 2 y; mirror-reported JCR 2025 Q1, JIF ~5.5-5.8, unverified with Clarivate). Runner-up Frontiers in Public Health (69 d).
## Running
- nothing (Europe PMC fallback for EUROSURV/AAC/MSPEC/ICHE timed out; rerun one journal at a time: python3 scripts/journal_timelines_epmc.py EUROSURV)
## Next three actions
1. Extract Frontiers in Microbiology author guidelines (frontiersin.org is not on the sandbox allowlist: use the web-fetch agent) -> journal_selection/author_guidelines.md.
2. Write journal_verification.md, journal_comparison.md (D.4 scores), selected_journal.md; tag journal-selected.
3. STEP 2 landscape search (E.1).
## Known problems
- Session must run on cloud environment "fyp_3".
- JCR quartiles cannot be read from Clarivate here; mirrors used; human must verify (listed in AUTHOR_VERIFICATION_CHECKLIST later).
- Usage limits: subagent hit 5-h limit at ~16:45 UTC; auto-resume scheduled task fires every 3 h (trig_01Q6qVTvnXHhQBtNHcDnYVw6).
## HUMAN BLOCKERS
- none
