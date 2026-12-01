# Literature matrix: sources and query log

All queries run on 2026-12-01 (session date). Tools: PubMed E-utilities (esearch/esummary/efetch), Europe PMC REST search, Crossref REST (/works and /works?query.bibliographic). Requests were throttled to under 3 per second. Content columns were filled only from abstracts returned by efetch (XML AbstractText); Crossref returned no abstracts, so the three Crossref-only rows contain NR in content columns.

Before the logged script runs, two connectivity tests were made (PubMed esearch for `WISCA`; Crossref lookup of 10.1016/S1473-3099(18)30605-4) and are not otherwise logged.

## Queries run

| # | Database | Query / request | Date | Hits returned |
|---|---|---|---|---|
| 1 | PubMed | `WISCA[tiab] OR "weighted-incidence syndromic combination antibiogram"` | 2026-12-01 | 15 |
| 2 | PubMed | `syndromic antibiogram empiric regimen coverage` | 2026-12-01 | 14 |
| 3 | PubMed | `neonatal sepsis empiric antibiotic regimen coverage` | 2026-12-01 | 15 |
| 4 | PubMed | `Bayesian WISCA antibiogram bloodstream infection` | 2026-12-01 | 3 |
| 5 | PubMed | `Barber Cressman weighted-incidence syndromic combination antibiogram` | 2026-12-01 | 0 |
| 6 | PubMed | `Barber Cressman weighted-incidence syndromic combination antibiogram` | 2026-12-01 | 0 |
| 7 | PubMed | `Drug Resistance Index Laxminarayan Klugman` | 2026-12-01 | 1 |
| 8 | PubMed | `drug resistance index antibiotic effectiveness composite` | 2026-12-01 | 15 |
| 9 | PubMed | `EARS-Net age sex antimicrobial resistance bloodstream` | 2026-12-01 | 2 |
| 10 | PubMed | `EARS-Net trends antimicrobial resistance 2019 2024 Europe` | 2026-12-01 | 1 |
| 11 | PubMed | `Cassini burden antibiotic-resistant bacteria EU EEA 2015` | 2026-12-01 | 2 |
| 12 | PubMed | `EARS-Net[tiab] bloodstream infection` | 2026-12-01 | 14 |
| 13 | PubMed | `EARS-Net[tiab] resistance trends` | 2026-12-01 | 15 |
| 14 | PubMed | `European Antimicrobial Resistance Surveillance Network forecast` | 2026-12-01 | 0 |
| 15 | PubMed | `antimicrobial resistance Europe ecological antibiotic consumption bloodstream EARS-Net` | 2026-12-01 | 0 |
| 16 | PubMed | `inappropriate empirical antimicrobial therapy mortality bloodstream infection` | 2026-12-01 | 15 |
| 17 | PubMed | `Kadri discordant empiric antibiotic therapy sepsis` | 2026-12-01 | 1 |
| 18 | PubMed | `Kumar duration of hypotension before initiation of effective antimicrobial therapy septic shock` | 2026-12-01 | 3 |
| 19 | PubMed | `Surviving Sepsis Campaign international guidelines 2021` | 2026-12-01 | 15 |
| 20 | PubMed | `Global burden of bacterial antimicrobial resistance in 2019 systematic analysis` | 2026-12-01 | 8 |
| 21 | PubMed | `Forecasting the global burden of antimicrobial resistance 1990-2021 and 2050` | 2026-12-01 | 6 |
| 22 | PubMed | `WHO GLASS global antimicrobial resistance surveillance system report` | 2026-12-01 | 8 |
| 23 | PubMed | `blood culture rates antimicrobial resistance surveillance bias sampling` | 2026-12-01 | 0 |
| 24 | PubMed | `antibiotic resistance guideline threshold 20% empirical therapy` | 2026-12-01 | 4 |
| 25 | PubMed | `Frechet bounds partial identification epidemiology` | 2026-12-01 | 0 |
| 26 | PubMed | `partial identification bounds joint distribution unobserved dependence` | 2026-12-01 | 0 |
| 27 | PubMed | `beta-binomial hierarchical model antimicrobial resistance proportions` | 2026-12-01 | 0 |
| 28 | PubMed | `Gneiting strictly proper scoring rules prediction and estimation` | 2026-12-01 | 0 |
| 29 | PubMed | `continuous ranked probability score probabilistic forecasting evaluation` | 2026-12-01 | 8 |
| 30 | Crossref | `Gneiting Raftery strictly proper scoring rules prediction and estimation` | 2026-12-01 | 6 |
| 31 | Crossref | `Frechet bounds joint distribution partial identification` | 2026-12-01 | 6 |
| 32 | Crossref | `Manski partial identification probability distributions` | 2026-12-01 | 6 |
| 33 | Crossref | `beta-binomial hierarchical Bayesian antibiotic resistance proportions small area` | 2026-12-01 | 6 |
| 34 | EuropePMC | `"blood culture" AND ("antimicrobial resistance") AND ("surveillance") AND "sampling bias"` | 2026-12-01 | 8 |
| 35 | PubMed | `Bielicki antibiogram Bayesian` | 2026-12-01 | 1 |
| 36 | PubMed | `Verboom WISCA` | 2026-12-01 | 0 |
| 37 | PubMed | `antibiogram empirical therapy coverage Bayesian hierarchical partial pooling` | 2026-12-01 | 1 |
| 38 | PubMed | `antibiotic regimen coverage combination therapy correlated resistance independence assumption` | 2026-12-01 | 0 |
| 39 | PubMed | `sharp bounds nonparametric epidemiology partial identification` | 2026-12-01 | 1 |
| 40 | PubMed | `Bayesian hierarchical model antimicrobial resistance prevalence countries` | 2026-12-01 | 6 |
| 41 | PubMed | `forecasting antimicrobial resistance time series` | 2026-12-01 | 8 |
| 42 | PubMed | `early warning antimicrobial resistance surveillance threshold` | 2026-12-01 | 8 |
| 43 | PubMed | `Cressman antibiogram empiric` | 2026-12-01 | 0 |
| 44 | PubMed | `Russell neonatal sepsis Bayesian antibiotic regimen coverage Walker Bielicki` | 2026-12-01 | 0 |
| 45 | PubMed | `burden of bacterial antimicrobial resistance in the WHO European Region in 2019` | 2026-12-01 | 0 |
| 46 | PubMed | `Seymour time to treatment and mortality during mandated emergency care for sepsis` | 2026-12-01 | 2 |
| 47 | PubMed | `Paul systematic review meta-analysis appropriate empirical antibiotic therapy sepsis` | 2026-12-01 | 1 |
| 48 | PubMed | `Gupta international clinical practice guidelines acute uncomplicated cystitis pyelonephritis` | 2026-12-01 | 1 |
| 49 | PubMed | `binomial distribution meta-analysis preferred within-study variability` | 2026-12-01 | 2 |
| 50 | PubMed | `evaluation of individual and ensemble probabilistic forecasts COVID-19 mortality United States` | 2026-12-01 | 2 |
| 51 | PubMed | `probabilistic forecasts calibration and sharpness` | 2026-12-01 | 7 |
| 52 | PubMed | `tracking resistance blood culture utilization rates Europe antimicrobial resistance surveillance denominator` | 2026-12-01 | 0 |
| 53 | EuropePMC | `TITLE:"WISCA" OR TITLE:"weighted-incidence syndromic combination antibiogram"` | 2026-12-01 | 10 |
| 54 | EuropePMC | `TITLE:"burden of bacterial antimicrobial resistance" AND "European Region"` | 2026-12-01 | 4 |
| 55 | EuropePMC | `TITLE:"blood culture" AND TITLE:"antimicrobial resistance" AND (TITLE:"incidence" OR TITLE:"surveillance")` | 2026-12-01 | 5 |
| 56 | EuropePMC | `TITLE:"antibiogram" AND TITLE:"empirical" AND PUB_YEAR:[2019 TO 2026]` | 2026-12-01 | 8 |
| 57 | EuropePMC | `TITLE:"Drug Resistance Index"` | 2026-12-01 | 7 |
| 58 | EuropePMC | `TITLE:"EARS-Net" AND PUB_YEAR:[2022 TO 2026]` | 2026-12-01 | 4 |
| 59 | PubMed | `sampling bias antimicrobial resistance surveillance clinical isolates representativeness` | 2026-12-01 | 4 |
| 60 | PubMed | `blood culture utilization rate resistance prevalence estimates bias` | 2026-12-01 | 1 |
| 61 | PubMed | `resistance threshold empirical antibiotic therapy decision` | 2026-12-01 | 8 |
| 62 | PubMed | `combined resistance multidrug resistance EARS-Net Escherichia coli Klebsiella third-generation cephalosporin carbapenem trends 2023` | 2026-12-01 | 0 |
| 63 | PubMed | `antibiotic effectiveness proportion of infections treatable empirical regimens resistance burden` | 2026-12-01 | 0 |
| 64 | EuropePMC | `TITLE:"Global Antimicrobial Resistance and Use Surveillance System"` | 2026-12-01 | 3 |
| 65 | PubMed | `antibiotic effectiveness index resistance population-level multiple antibiotics weighted by use` | 2026-12-01 | 0 |
| 66 | PubMed | `resistance index weighted antibiotic consumption composite indicator antimicrobial resistance` | 2026-12-01 | 0 |
| 67 | Crossref | `Cressman Barber weighted-incidence syndromic combination antibiogram` | 2026-12-01 | 5 |
| 68 | Crossref | `Barber Cressman Bayesian antibiogram empiric therapy` | 2026-12-01 | 5 |
| 69 | EuropePMC | `TITLE:"empirical antibiotic" AND TITLE:"bloodstream" AND TITLE:"coverage"` | 2026-12-01 | 1 |
| 70 | PubMed efetch | `id=22418634,24887215,26626717,32049298,38482147,37252038,42786392,34424116,33933164,40001430,40204461,37289666,38360651,38150250,40520028,22102636,31139449,31543998,35308694,38484006` | 2026-12-01 | 20 |
| 71 | PubMed efetch | `id=41187143,42394107,30409683,34794536,36398574,31431208,31521811,40298555,25607829,29879490,32916100,16625125,34599691,20733044,28528569,36598788,21292654,34906718,29705558,35065702` | 2026-12-01 | 20 |
| 72 | PubMed efetch | `id=39299261,38134946,36244350,38315668,36091353,33450389,36423648,33577550,37643178,35394862,18083461` | 2026-12-01 | 11 |
| 73 | PubMed efetch | `id=22418634,24887215,26626717,32049298,38482147,37252038,42786392,34424116,33933164,40001430,40204461,37289666,38360651,38150250,40520028,22102636,31139449,31543998,35308694,38484006` | 2026-12-01 | 20 |
| 74 | PubMed efetch | `id=41187143,42394107,30409683,34794536,36398574,31431208,31521811,40298555,25607829,29879490,32916100,16625125,34599691,20733044,28528569,36598788,21292654,34906718,29705558,35065702` | 2026-12-01 | 20 |
| 75 | PubMed efetch | `id=39299261,38134946,36244350,38315668,36091353,33450389,36423648,33577550,37643178,35394862,18083461` | 2026-12-01 | 11 |
| 76 | PubMed efetch | `id=22418634,24887215,26626717,32049298,38482147,37252038,42786392,34424116,33933164,40001430,40204461,37289666,38360651,38150250,40520028,22102636,31139449,31543998,35308694,38484006` | 2026-12-01 | 20 |
| 77 | PubMed efetch | `id=41187143,42394107,30409683,34794536,36398574,31431208,31521811,40298555,25607829,29879490,32916100,16625125,34599691,20733044,28528569,36598788,21292654,34906718,29705558,35065702` | 2026-12-01 | 20 |
| 78 | PubMed efetch | `id=39299261,38134946,36244350,38315668,36091353,33450389,36423648,33577550,37643178,35394862,18083461` | 2026-12-01 | 11 |
| 79 | Crossref | `works/10.1086/664768` | 2026-12-01 | 1 |
| 80 | Crossref | `works/10.1186/cc13901` | 2026-12-01 | 1 |
| 81 | Crossref | `works/10.1093/jac/dkv397` | 2026-12-01 | 1 |
| 82 | Crossref | `works/10.1001/jamanetworkopen.2019.21124` | 2026-12-01 | 1 |
| 83 | Crossref | `works/10.1016/j.lansea.2023.100291` | 2026-12-01 | 1 |
| 84 | Crossref | `works/10.3389/fped.2023.1124165` | 2026-12-01 | 1 |
| 85 | Crossref | `works/10.1007/s40121-026-01437-x` | 2026-12-01 | 1 |
| 86 | Crossref | `works/10.1080/14787210.2021.1967145` | 2026-12-01 | 1 |
| 87 | Crossref | `works/10.1186/s13756-021-00939-2` | 2026-12-01 | 1 |
| 88 | Crossref | `works/10.3390/antibiotics14020187` | 2026-12-01 | 1 |
| 89 | Crossref | `works/10.1136/bmjgh-2024-016272` | 2026-12-01 | 1 |
| 90 | Crossref | `works/10.1371/journal.pmed.1004179` | 2026-12-01 | 1 |
| 91 | Crossref | `works/10.1186/s12941-024-00673-8` | 2026-12-01 | 1 |
| 92 | Crossref | `works/10.1001/jamanetworkopen.2023.49544` | 2026-12-01 | 1 |
| 93 | Crossref | `works/10.1093/jacamr/dlaf084` | 2026-12-01 | 1 |
| 94 | Crossref | `works/10.1136/bmjopen-2011-000135` | 2026-12-01 | 1 |
| 95 | Crossref | `works/10.1136/bmjgh-2018-001315` | 2026-12-01 | 1 |
| 96 | Crossref | `works/10.1136/bmjgh-2019-001838` | 2026-12-01 | 1 |
| 97 | Crossref | `works/10.7759/cureus.22168` | 2026-12-01 | 1 |
| 98 | Crossref | `works/10.1371/journal.pmed.1004301` | 2026-12-01 | 1 |
| 99 | Crossref | `works/10.1371/journal.pmed.1004579` | 2026-12-01 | 1 |
| 100 | Crossref | `works/10.3233/SHTI260945` | 2026-12-01 | 1 |
| 101 | Crossref | `works/10.1016/S1473-3099(18)30605-4` | 2026-12-01 | 1 |
| 102 | Crossref | `works/10.2807/1560-7917.ES.2021.26.46.2002094` | 2026-12-01 | 1 |
| 103 | Crossref | `works/10.2807/1560-7917.ES.2022.27.46.2200845` | 2026-12-01 | 1 |
| 104 | Crossref | `works/10.2807/1560-7917.ES.2019.24.33.1800538` | 2026-12-01 | 1 |
| 105 | Crossref | `works/10.1016/j.ijantimicag.2019.09.004` | 2026-12-01 | 1 |
| 106 | Crossref | `works/10.3390/antibiotics14040399` | 2026-12-01 | 1 |
| 107 | Crossref | `works/10.1097/INF.0000000000000652` | 2026-12-01 | 1 |
| 108 | Crossref | `works/10.1016/j.jgar.2018.05.024` | 2026-12-01 | 1 |
| 109 | Crossref | `works/10.1016/S1473-3099(20)30477-1` | 2026-12-01 | 1 |
| 110 | Crossref | `works/10.1097/01.CCM.0000217961.75225.E9` | 2026-12-01 | 1 |
| 111 | Crossref | `works/10.1007/s00134-021-06506-y` | 2026-12-01 | 1 |
| 112 | Crossref | `works/10.1128/AAC.00627-10` | 2026-12-01 | 1 |
| 113 | Crossref | `works/10.1056/NEJMoa1703058` | 2026-12-01 | 1 |
| 114 | Crossref | `works/10.1001/jamanetworkopen.2022.49353` | 2026-12-01 | 1 |
| 115 | Crossref | `works/10.1093/cid/ciq257` | 2026-12-01 | 1 |
| 116 | Crossref | `works/10.1016/j.cmi.2021.12.003` | 2026-12-01 | 1 |
| 117 | Crossref | `works/10.1016/j.cmi.2018.03.029` | 2026-12-01 | 1 |
| 118 | Crossref | `works/10.1016/S0140-6736(21)02724-0` | 2026-12-01 | 1 |
| 119 | Crossref | `works/10.1016/S0140-6736(24)01867-1` | 2026-12-01 | 1 |
| 120 | Crossref | `works/10.1016/S2214-109X(23)00539-9` | 2026-12-01 | 1 |
| 121 | Crossref | `works/10.1016/S2468-2667(22)00225-0` | 2026-12-01 | 1 |
| 122 | Crossref | `works/10.1371/journal.pone.0297921` | 2026-12-01 | 1 |
| 123 | Crossref | `works/10.4102/ajlm.v11i1.1594` | 2026-12-01 | 1 |
| 124 | Crossref | `works/10.1016/j.cmi.2021.01.004` | 2026-12-01 | 1 |
| 125 | Crossref | `works/10.1016/S0140-6736(22)02185-7` | 2026-12-01 | 1 |
| 126 | Crossref | `works/10.1371/journal.pcbi.1008618` | 2026-12-01 | 1 |
| 127 | Crossref | `works/10.1371/journal.pcbi.1011393` | 2026-12-01 | 1 |
| 128 | Crossref | `works/10.1073/pnas.2113561119` | 2026-12-01 | 1 |
| 129 | Crossref | `works/10.1016/j.jclinepi.2007.03.016` | 2026-12-01 | 1 |
| 130 | Crossref | `works/10.1198/016214506000001437` | 2026-12-01 | 1 |
| 131 | Crossref | `works/10.1016/j.jeconom.2016.10.005` | 2026-12-01 | 1 |
| 132 | Crossref | `works/10.1007/b97478` | 2026-12-01 | 1 |

Note on the efetch rows: the first efetch run parsed reference-list DOIs by mistake (wrong DOIs for several papers). The parser was fixed to read only each article's own `PubmedData/ArticleIdList`, the fetch was re-run, and every DOI in the matrix comes from the corrected run and was then checked against Crossref (title similarity >= 0.9 and year within 1 of PubMed). Request count of that first run is included in the log above.

## Verification
- All 54 DOIs resolved in Crossref. 51 PubMed-derived rows were checked by title similarity (all 1.00) and year (PubMed vs Crossref differ by 1 year for Bielicki 2016 JAC and Cook 2022 ExpertRev, because of online-first dates). The 3 Crossref-only rows (Gneiting, Fan, Manski) were checked by returned title and first author only, with no abstract comparison.
- Two PubMed records have no abstract (PMID 31543998 DRI critique; PMID 34599691 Surviving Sepsis 2021); their content columns are NR except what the title states, and the gap_left entries for them are judged from the title only.

## Discrepancies with the brief
- PMID 32049298 (JAMA Netw Open 2020, neonatal sepsis coverage across Asia) lists Bielicki as first author in both PubMed and Crossref, not Hsia; the row is labelled Bielicki.
- Hebert 2012 is PMID 22418634; Randhawa 2014 PMID 24887215; Bielicki 2016 PMID 26626717; Laxminarayan PMID 22102636; Klein PMID 31139449; critique PMID 31543998; Waterlow PMIDs 38484006 and 41187143; Sergounioti PMID 42394107; all matched the PMIDs supplied.
- Barber/Cressman WISCA: not found. Queries "Cressman antibiogram empiric", "Barber Cressman weighted-incidence syndromic combination antibiogram" (PubMed and Crossref) returned no paper by those authors. Not included; nothing invented.
- A "WISCA with EARS-Net" paper: Europe PMC query for WISCA AND EARS-Net returned an error/timeout, and no hit in other searches; none known to exist from searches.
- Surveillance-bias / blood-culture-rate topic: searches returned only Gagliotti 2021 (adjusts for blood culture set rate) and Pezzani 2021 / Tornimbene 2022 (representativeness). No dedicated paper on blood-culture sampling bias was found, so coverage of that sub-theme is thin.
- Fréchet bounds in epidemiology: no PubMed-indexed epidemiology paper found; the two partial-identification entries (Fan 2017, Manski 2003) are Crossref-only.
- Beta-binomial hierarchical models for resistance proportions: no relevant paper found; Hamza 2008 (binomial random-effects meta-analysis of proportions) is the closest and is not a beta-binomial paper.
- WHO GLASS reports themselves (grey literature) are not in PubMed/Crossref as papers; only GLASS-based papers are included.

## Candidates seen and dropped (not in matrix)
| PMID/DOI | Item | Reason |
|---|---|---|
| 40038606 | WISCA for VAP, Mexico (BMC ID 2025) | Hospital-level VAP, near duplicate of WISCA application papers already included; theme 1 already above target |
| 39458169 | WISCA infected ischemic leg ulcers | Not BSI; narrow clinical setting |
| 42201006 | Bayesian WISCA infective endocarditis | Not BSI surveillance focus; narrow |
| 41340722 | WISCA septic arthritis | Orthopaedic, narrow |
| 31555835 | Condition-specific surveillance HA-UTI modelling | UTI, hospital-level |
| 43012519 | Facility variability, LTC homes Ontario | Setting not relevant |
| 32712674 | RCT clinical decision support stewardship | Not WISCA/coverage |
| 27885969 | ISICEM 2016 abstract supplement | Conference proceedings, not a paper |
| 37500506 | Evidence-Based Nursing commentary on GRAM 2019 | Commentary duplicate of PMID 35065702 |
| 34643578, 34605781 | Other publications of SSC 2021 | Duplicates; PMID 34599691 kept |
| 37014868 | Correction to Cramer 2022 | Erratum |
| 24404633 | Record without title in PubMed output | Unusable |
| 38640940, 38636536 | GBD 85 pathogens; lower respiratory infections | Not BSI/AMR coverage |
| 41082884, 42318043, 42960186, 42404779, 42674241 | GRAM regional/child sub-analyses | Regional repeats of already included GRAM papers |
| 37822743, 34419741, 27469416, 39335068, 22677465 (EARS-Net-related regional items) | Single-country or single-pathogen EARS-Net-related papers | Narrow or national only |
| 39958398 | Burden of AMR in Spain, three nationwide studies | Single country |
| 42931218, 41994280 | Sepsis uropathogen atlas; ML early warning for CRKP BSI | Single-centre |
| 41421781 | Global prediction of AMR trends with ML | Seen only in title; not retrieved/read for abstract, dropped to avoid unverified claims |
| 40812455 | Haematology/HCT EARS-Net review | Narrow population |
| 25792457 | Global antimicrobial use in food animals | Not human BSI |
| Crossref SSRN/CRAN/book chapter hits (beta-binomial, Walter 1988 Frechet bounds) | Various | Not relevant or not epidemiological; Walter 1988 Frechet bounds ("Statistics") seen only as title |
