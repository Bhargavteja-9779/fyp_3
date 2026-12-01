# Resume protocol
This repository is an autonomous AMR research project driven by MASTER_PROMPT.md.
On ANY new session, or when the user says "continue":
1. Run Part C.0 of MASTER_PROMPT.md: fetch ALL branches, find the most advanced
   STATE/state.json on any branch, merge it into the current branch.
2. Read MASTER_PROMPT.md fully (it is the authority, including Part B2 biosafety).
3. Read STATE/state.json, then STATE/HANDOFF.md, then the last 30 lines of STATE/LOG.md.
4. Recreate the environment (C.6): install requirements, re-download data with checksums.
5. Run `python scripts/verify_state.py` to check that files claimed done exist.
6. Resume at state.json["next_action"]. Do not redo completed steps unless verify_state fails.
7. Follow the commit discipline in MASTER_PROMPT.md Part C at all times.
Never ask the user what to do next unless HANDOFF.md lists a HUMAN BLOCKER.

# Session notes (project-specific)
- Cloud environment: use the personal environment "fyp_3" (it allows Crossref, PubMed,
  Europe PMC, OpenAlex, ECDC, WHO GHO, OWID, World Bank, Zenodo, raw.githubusercontent).
  The "Default" environment blocks these hosts.
- Model routing: bulk/mechanical subtasks (fetching, tabulating, citation checks) may be
  delegated to cheaper subagents (haiku/sonnet); judgement steps (topic choice, prereg,
  reviews) stay on the main model or a fresh strong subagent.
