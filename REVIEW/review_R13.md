# Review R13: busy-reader test

Scope of Step 1: title, Abstract, figure legends, the Discussion paragraph "The contribution is methodological and specific", and Figures 1-8 (PNG). Step 2: Section 3 (Results) and Section 5 (Conclusions).

## Step 1. Busy-reader summary (about 125 words)

The paper claims that computing combination-antibiotic coverage for bloodstream-infection pathogens from European surveillance aggregates (EARS-Net, 416 country-years, 31 countries, 2012-2025) under independence of resistances overstates coverage. In E. coli, joint cephalosporin-aminoglycoside resistance is about 3.8 times its independence value. Independence coverage exceeds the highest value consistent with the data by a median 2.0 points (excess above zero in 88.7% of country-years). In 34 of 246 country-years where independence gave at least 90% coverage, the data exclude this. Median lower-bound coverage runs from 67% (cephalosporin alone) to 97% (carbapenem plus vancomycin). Trends, threshold rules and forecasts are fragile, and forecasts do not beat the last value. Action: bound joint resistance rather than assume independence, apparently for combination regimens in general.

## Step 2. Comparison with the real contribution

**What the paper itself says is the real, robust contribution** (Discussion, Results 3.1, Conclusions): the contribution is "methodological and specific". It is a quantification of how far independence goes wrong for the one combination (3GC plus aminoglycoside) where a published combined-resistance indicator makes the joint resistance nearly identifiable. The remedy is to report the identified interval, tightened by any indicator. For single agents and regimens dominated by one agent, "bounds add nothing". Everything else (trend decomposition, rule agreement, forecasting, early warning) is secondary or exploratory and the Conclusions say it is "sensitive to analytic choices".

**Where the busy-reader summary differs materially:**

1. **Generality.** The title and abstract read as a finding about "combination antibiotic coverage" and "five empiric regimens". The tested claim is about one regimen. R1, R3-R5 have near-zero bound widths by the paper's own account, so they cannot test the claim. A reader does not learn that a single combined indicator (apparently a three-class one) exists only for this pair, or that for most other combinations bounds are too wide (Fréchet width median 7.2 points, 26.4% above 10 points).
2. **Mixed bases.** The headline "2.0 points" is on the all-eight-pathogen base. That base is diluted by intrinsically resistant species and is a lower bound on the error, because it is measured against U, not the truth. The decision-relevant "34 of 246" is on a different base (spectrum coverage, exploratory D9). The abstract does not say it is exploratory, uses the undefined phrase "the combination's target pathogens", and gives no percentage. The Discussion's "one in seven" and "more than a quarter" (118 of 416, mixed denominators) are not in the abstract. A reader cannot tell which base each number sits on.
3. **Secondary and descriptive material looks primary.** Of the eight figures, only Fig. 2 shows the central claim. Figs 3-4 are descriptive regimen levels, mostly for regimens where bounds add nothing. Figs 5-8 (half the set) are secondary or exploratory, three of them null or negative. Fig. 1 gives the largest box to forecasting. The abstract's 67.2% and 97.1% sit next to the main claim. They are not tests of it, and they depend strongly on rules (S13 drops 3GC to 51.0%).
4. **Missing caveat on L.** Everything plotted and quoted (Figs 3-5, abstract medians) is the lower bound. The isolate-level check shows L alone was less accurate than independence for E. coli (4.8 and 5.4 versus 4.2 and 3.1 points). Only the interval or midpoint beat independence. The abstract reports "the same dependence" but not this.
5. **Pre-registration status.** The abstract labels only secondary analyses as pre-registered. It does not say that the pre-registered rule hypothesis was formally met but degenerate, that the forecasting criterion was not met, or that the headline threshold result is exploratory.

**Base of each number (all eight pathogens versus spectrum):**

| Number | Base | Stated in abstract? |
|---|---|---|
| 3.8x ratio | E. coli, within species | yes |
| 2.0 pp excess, 88.7% | all eight pathogens | partly ("across the eight pathogens") |
| 246 and 34 | spectrum (D2, exploratory) | no |
| 67.2 and 97.1 | all eight, lower bound | partly |

**Figures without text:** Fig. 3 and Fig. 1 are self-explanatory. Figs 2, 5, 6 and 8 need the text (see the table).

## Issues table

| ID | Severity | Location | Evidence | Why it matters | Exact fix | New experiment |
|---|---|---|---|---|---|---|
| R13-1 | MAJOR | Title; Abstract Methods; Conclusions "show that independence overstates combination coverage" | The central evidence is one regimen (3GC plus aminoglycoside). Discussion: for single agents and dominated regimens "bounds add nothing". The abstract says "five empiric regimens" and the title says "combination antibiotic coverage". | The reader generalises to all combinations. The real claim is specific. | Retitle, e.g. "...overstates cephalosporin-aminoglycoside coverage...". In the abstract Methods, state that only one combination has a combined-resistance indicator and that bounds are uninformative for the other four regimens. Qualify the Conclusions to "the combination examined". | no |
| R13-2 | MAJOR | Abstract Results sentences 2-3 | The 2.0 pp excess is on the all-pathogen base. "246 / 34" is on the spectrum base ("target pathogens", undefined) and is exploratory D9 (Results 3.1). No % is given. | The reader mixes bases and does not know the second figure is exploratory. | Write: "On the all-pathogen base ... On the 3GC-spectrum base (exploratory), independence gave at least 90% in 246 country-years; the data excluded this in 34 (13.8%)." Define "spectrum" (pathogens in D2) once. Add that the 2.0 pp is a minimum error because it is measured against U. | no |
| R13-3 | MAJOR | Abstract (67.2% / 97.1%); Figs 3-8 overall; Fig. 1 | Descriptive regimen medians appear beside the main claim. Four of eight figures (5-8) are secondary or exploratory, and Fig. 1 devotes the largest box to forecasting. | Secondary results look primary and dilute the message. | Either drop the 67.2/97.1 sentence or label it "descriptive, rule-dependent (51.0% if MSSA is counted as not covered)". Move Figs 5-8 to supplementary or retitle them "Exploratory". Shrink the forecasting box in Fig. 1 and mark it "secondary". | no |
| R13-4 | MODERATE | Abstract; Figs 3-5; Results 3.1 isolate-level check | L alone was worse than independence for E. coli at the isolate level (4.8, 5.4 vs 4.2, 3.1). Midpoint MAE was 1.3, 1.4 vs 3.0, 4.1. L is what is reported and plotted. | Readers will treat L as the coverage estimate. | Add to the abstract: "the interval or midpoint, not the lower bound alone, outperformed independence in isolate-level data". Add a note to the Fig. 3 and 4 legends: "L is a conservative bound, not a point estimate". | no |
| R13-5 | MODERATE | Abstract Methods; Fig. 2 legend | The pre-registration sentence covers only the secondary analyses. The pre-registered rule hypothesis was formally met but degenerate, and the forecasting criterion was not met (Results 3.4-3.5). | Pre-registration status of the headline is unclear, and outcomes of the pre-registered tests are hidden. | State the status of the primary analysis. Add: "the pre-registered discordance criterion was met only because the rule flagged every country-year; the forecasting criterion was not met". | no |
| R13-6 | MODERATE | Abstract (3.8x vs 2.0 pp) | A 3.8-fold joint-resistance ratio sits beside a 2-point coverage effect with no bridge. | The two numbers look inconsistent. | Add one clause, e.g. "joint resistance is small in absolute terms (x% to y%), so a 3.8-fold ratio shifts coverage by about 2 points". Report the median absolute joint resistance. | no (re-tabulation) |
| R13-7 | MODERATE | Fig. 2 and legend | Panel (a) shows 416 thin lines with orange dots overlapping. Panel (b) shows about 15 country-years with negative excess (to about -5) that the legend does not explain. The legend uses "posterior medians" without explanation. | A figure-only reader cannot tell what negative excess means or what the claim is. | Add the headline numbers on the panel (median 2.0, 88.7% above zero, n negative). Explain negative values ("independence inside [L,U]"). Replace "posterior medians" with "median of Monte Carlo draws". Consider a zoom or a binned panel (a). | no |
| R13-8 | MODERATE | Fig. 8 vs Fig. 7; Results 3.5 | In Fig. 8 external, P exceeds persistence (about 0.50 vs 0.44 at 0.1), while Fig. 7 external shows ARIMA best and P worse than ARIMA. The text discusses only the internal decision curve. Event prevalence (alert-all about 0.69) and "17 of 171 changed status" are not shown. | A figure-only reader infers P adds value externally and cannot see that the event is near-constant. | Add to the Fig. 8 legend: prevalence of the event in each panel, n cases, "17 of 171 changed status", and "P does not outperform persistence". Report the external result in the text. | no |
| R13-9 | MODERATE | Fig. 7 | The model of interest, P, is drawn thickest, although it is not best (persistence internally, ARIMA externally). Axis and legend say "Model names as in Table 4". | Emphasis suggests success. The legend is not self-contained. | Thin P, or bold the best performer. Add to the legend: "persistence best internally, ARIMA externally; no model clearly beats persistence". Define the abbreviations in the legend. | no |
| R13-10 | MODERATE | Figs 3-5 axes/titles | Fig. 4 has no "all-pathogen" in the axis or title. Fig. 5 x-axis lacks "all-pathogen". Fig. 5 intervals are binomial only, while the text cites overdispersed counts (15 vs 13). Fig. 4 colours (orange vs amber) and overlapping bands are hard to separate. | Base ambiguity and weak legibility. | Put "all eight pathogens" in every axis title. Use a distinct palette or separate panels for Fig. 4. Add the overdispersion result to Fig. 5, or add the sentence "intervals understate uncertainty" to the legend. | no |
| R13-11 | MODERATE | Figures overall; Fig. 1 | The only ground-truth check (DRIAMS isolate-level) has no figure, and Fig. 1 gives no isolate counts for it. | The strongest evidence that independence is wrong is invisible. | Add a small panel (true vs independence vs midpoint error by species and laboratory). Add n to the Fig. 1 box. | no |
| R13-12 | MINOR | Fig. 6 | The legend does not say that "flags" means below 90% or above 10%. Light-grey and dark-grey "neither" and "both" are hard to tell apart. One orange square sits at x = 0, y = 90 without explanation. | Needs the text to be read. | Define the flag direction in the legend. Use distinct colours for the 118 and 252 groups. Label the outlier or state its country. | no |
| R13-13 | MINOR | Abstract; Discussion | The abstract omits the 28.4% carbapenem-ranking result that the Discussion headlines. The Discussion's "one in seven" and "more than a quarter" use different denominators (246 vs 416) without saying so. | The headline decision consequences differ between sections. | Align the two. State the denominators in the Discussion. | no |
| R13-14 | MINOR | Abstract Conclusions | The practical ask to surveillance systems (publish combined indicators for other pairs) is in the Discussion but not the abstract. | The reader does not learn what to do differently beyond "bound". | Add a final clause to the abstract Conclusions. | no |

## Scores (1-10)

Based on the abstract, legends, figures, Results and Conclusions only. Methods were not read.

| Criterion | Score | Note |
|---|---|---|
| Novelty | 5 | Honestly framed as methodological and specific. Coverage indices and co-resistance are not new. |
| Rigour | 7 | Many sensitivity checks and an isolate-level validation. Weakened by exploratory-versus-primary blurring. |
| Statistics | 7 | Honest about nulls. The excess is measured against U, so the effect is a lower bound. |
| Reproducibility | 7 | Judged only from legends and Results, not the code. |
| Clarity | 5 | The busy-reader summary diverges materially from the real contribution (R13-1 to R13-3). |
| Journal fit | 6 | Suits a surveillance or methods journal if reframed as specific. |

## Recommendation

Major revision for presentation only. No new experiments are needed. The core finding appears sound and appropriately qualified in the body, but the title, abstract and figure set do not convey the paper's own scoping. The headline needs to state that it concerns one combination, the bases need to be explicit, and secondary results need to be visibly secondary. Satisfy R13-1 to R13-3 before submission.
