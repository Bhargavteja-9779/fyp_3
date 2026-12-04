# Datasets (F.3), accessed 2026-12-01

## 1. EARS-Net (primary)
- Source: European Centre for Disease Prevention and Control (ECDC), European Antimicrobial Resistance Surveillance Network, via the ECDC Surveillance Atlas of Infectious Diseases export service (atlas.ecdc.europa.eu, AtlasService/rest/GetMeasuresResultsExportFile).
- Version: Atlas dataset id 2080, label "2025.AMR.YEARLY.SDW9" (release containing data years 2000-2025). Pinned id; SHA-256 in data/checksums.json; re-download verified identical on 2026-12-01.
- Licence: ECDC website content licensed CC BY 4.0 (https://www.ecdc.europa.eu/en/copyright, accessed 2026-12-01): acknowledge ECDC as creator, link the licence, indicate modifications.
- Access: open, no registration. Script: scripts/get_data.py.
- Unit: country x year x pathogen-antimicrobial group. Indicators: number tested, number R, number I ("susceptible, increased exposure"), number S, %R, completeness of age and sex fields. No individual-level data.
- Coverage: 31 countries (EU/EEA + UK to 2019; Liechtenstein from 2022); 8 pathogens: E. coli, K. pneumoniae, P. aeruginosa, Acinetobacter spp., S. aureus, S. pneumoniae, E. faecalis, E. faecium; 30 pathogen-antimicrobial groups with tested counts (incl. 4 combined-resistance indicators). Gram-negative non-E. coli groups from 2005; Acinetobacter from 2012.
- Specimens: invasive isolates (blood and cerebrospinal fluid). Deduplication by ECDC protocol: first isolate per patient per pathogen per reporting year (to be confirmed against the EARS-Net reporting protocol; human checklist).
- Testing and breakpoints: national laboratories report S/I/R interpreted with the guideline in use (EUCAST adopted by nearly all countries over 2011-2019; some CLSI use earlier); EUCAST changed the definition of "I" in 2019 and revised several breakpoints over time. Breakpoint version per country-year is not available in the Atlas export (limitation; sensitivity analyses in PREREGISTRATION).
- Sampling design: passive, laboratory-based; participating laboratories and population coverage vary by country and year; blood-culturing rates vary between countries (testing/ascertainment bias).
- Known biases: hospital-oriented sample; differential blood-culture practices; changes in participating laboratories; small numbers in small countries (CY, IS, LI, LU, MT).
- Prior benchmark protocol: none for regimen coverage. Prior uses: trend reports (ECDC annual reports), age/sex analyses (PLoS Med 2024), ecological analyses.

## 2. World Bank population (secondary, denominators/covariates)
- Source: World Bank WDI indicator SP.POP.TOTL via api.worldbank.org; licence CC BY 4.0. Years 2000-2025 for the 31 countries. Used only for descriptive isolates-per-population (ascertainment) covariates.

## 3. ESAC-Net antimicrobial consumption (optional covariate)
- Source: ECDC ESAC-Net; the interactive dashboard (amc.ecdc.europa.eu) is an embedded Power BI report without export API (checked 2026-12-01). Downloadable annex tables exist for past annual reports (xlsx on www.ecdc.europa.eu, listed on data.europa.eu dataset "antimicrobial-consumption-data"). Use only if a consistent multi-year table can be assembled; otherwise forecasting models run without consumption covariates (decision recorded in PREREGISTRATION).

## Not used
- Credentialed clinical databases (MIMIC-IV, eICU): would require PhysioNet credentialing (human); not needed for this question.
- Release vintages of EARS-Net: deliberately not analysed (sibling project fyp_1 studies revisions).

## DRIAMS-B and DRIAMS-C (isolate-level checks D5/D9)
Weis et al., DRIAMS, Zenodo record 5640517 (CC0); also Dryad doi:10.5061/dryad.bzkh1899q. DRIAMS-B: one Swiss hospital laboratory (Kantonsspital Baselland), 2018; DRIAMS-C: one Swiss hospital laboratory (Kantonsspital Aarau), 2018. Only the `*/id/*/*_clean.csv` susceptibility-category tables are used (no spectra, no patient data). Archives are verified against the MD5 checksums Zenodo publishes (B: 86ef245c53b1a2cf547d04dee1dc79ea; C: b11fd90a8986bc679434ab9468759f9c) by `python3 scripts/get_data.py --driams`. Raw archives are not committed (size).
