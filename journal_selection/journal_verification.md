# Journal metric verification (accessed 2026-12-01)

| Metric | Journal | Value | Source | Status |
|---|---|---|---|---|
| Submission->acceptance timeline | all 36 candidates | see timeline_summary.csv | PubMed E-utilities efetch XML, History/PubMedPubDate (received, revised, accepted), articles with dp 2025-12-01..2026-11-30, publication types excluding reviews/editorials/letters/case reports; 60 most recently accepted kept | measured by code (scripts/journal_timelines.py, scripts/timeline_summary.py) |
| Timeline (fallback) | AAC, MSPEC, EUROSURV, ICHE | none | PubMed records carry no received/accepted dates; Europe PMC full-text fallback (scripts/journal_timelines_epmc.py) timed out | UNMEASURABLE (speed scored 1) |
| Publisher | Frontiers in Microbiology | Frontiers Media SA (not MDPI) | Crossref member metadata for ISSN 1664-302X; journal site frontiersin.org/journals/microbiology | verified (Crossref) |
| JCR 2025 JIF / quartile | Frontiers in Microbiology | JIF reported 5.5-5.8; Q1 (Microbiology), rank reported 38/163 | third-party mirrors: impactfactorforjournal.com/frontiers-in-microbiology-impact-factor/, manusights.com/blog/frontiers-in-microbiology-impact-factor, scijournal.org/front-microbiol | MIRROR ONLY: not confirmed in Clarivate JCR. HUMAN MUST VERIFY. |
| JCR 2025 JIF / quartile | Frontiers in Public Health | JIF reported ~4.0-4.1; Q1 (Public, Environmental & Occupational Health) | impactfactorforjournal.com/frontiers-in-public-health-impact-factor/, wos-journal.info/journalid/4901, scijournal.org/frontiers-in-public-health | MIRROR ONLY: HUMAN MUST VERIFY |
| WoS status (on hold / suppressed) | Frontiers in Microbiology | no report of hold/suppression found | web search of Clarivate on-hold notices and Retraction Watch, 2026-12-01 | not contradicted; Master Journal List check by human recommended |
| Scope volume | all | n computational AMR papers 2024-12..2026-11 | PubMed query in journal_selection/scope_counts.csv | measured by code |
| APC, word limits, AI policy | Frontiers in Microbiology | pending | frontiersin.org (blocked from sandbox; to fetch via web agent) | PENDING (step 1) |

Limitations: timelines come from published papers only (survivor bias, underestimates real experience); PubMed "received" can be the date of a resubmission for some publishers (visible as clusters <14 days in LID, CID); medians excluding <14-day intervals are reported as sensitivity. Submission->first decision and acceptance->publication are not measurable from these records and are not reported.
