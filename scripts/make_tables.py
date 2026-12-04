#!/usr/bin/env python3
"""Tables (tables/*.md, *.csv) and results/numbers.json (manuscript placeholders) from results files only."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
R1D, R2D = ROOT / "results" / "release", ROOT / "results" / "release2"
TAB = ROOT / "tables"; TAB.mkdir(exist_ok=True)
S1 = json.loads((ROOT / "results" / "statistics.json").read_text())
S2 = json.loads((R2D / "statistics.json").read_text())
REG = {"R1": "3GC", "R2": "3GC + aminoglycoside", "R3": "Carbapenem", "R4": "3GC + vancomycin",
       "R5": "Carbapenem + vancomycin", "R6": "Aminopenicillin + aminoglycoside (exploratory)"}
MOD = {"B1": "Persistence", "B2": "Mean of last 3 years", "B3": "Local linear trend", "B4": "Damped-trend ETS",
       "B5": "ARIMA (AICc)", "B6": "Gradient boosting (LightGBM)", "P": "Component damped-trend model, pooled drift (P)"}
N = {}


def f1(x):
    return f"{x:.1f}"


def pct(x):
    return f"{100 * x:.1f}"


def put(k, v):
    N[k] = v
    return v


def write(df, name, caption):
    df.to_csv(TAB / f"{name}.csv", index=False)
    (TAB / f"{name}.md").write_text(f"{caption}\n\n" + df.to_markdown(index=False) + "\n")


def main():
    obs = pd.read_csv(R1D / "A1_coverage_country_year.csv")
    sp = pd.read_csv(R2D / "A1s_spectrum_coverage.csv")
    inc = pd.read_csv(R1D / "inclusion.csv")
    put("n_cy_all", str(len(inc))); put("n_cy", str(int(inc.included.sum())))
    put("n_cy_excluded", str(int((~inc.included).sum())))
    put("n_countries", str(obs.country.nunique()))
    put("n_isolates_total", f"{int(inc[inc.included].total_isolates.sum()):,}")
    # Table 2 coverage summary
    rows = []
    for r in REG:
        a = obs[obs.regimen == r]; b = sp[sp.regimen == r]
        cm = a.groupby("country").L.median(); cmb = b.groupby("country").L.median()
        rows.append({"Regimen": REG[r],
                     "All eight pathogens: median of country medians, L % (IQR across countries)": f"{pct(cm.median())} ({pct(cm.quantile(.25))}-{pct(cm.quantile(.75))})",
                     "Median bound width (pp)": pct(a.width.median()),
                     "Country-years with width > 10 pp (%)": pct((a.width > 0.10).mean()),
                     "Spectrum-restricted: median of country medians, L % (IQR)": f"{pct(cmb.median())} ({pct(cmb.quantile(.25))}-{pct(cmb.quantile(.75))})" if r != "R6" else "not defined",
                     "Spectrum-restricted L < 90% (% of country-years)": pct((b.L < .9).mean()) if r != "R6" else "-"})
        put(f"A1.{r}.median", pct(a.L.median())); put(f"A1.{r}.q1", pct(a.L.quantile(.25))); put(f"A1.{r}.q3", pct(a.L.quantile(.75)))
        put(f"A1.{r}.min", pct(a.L.min())); put(f"A1.{r}.max", pct(a.L.max()))
        put(f"A1.{r}.width_median", pct(a.width.median())); put(f"A1.{r}.width_gt10", pct((a.width > .1).mean()))
        put(f"A1s.{r}.median", pct(b.L.median())); put(f"A1s.{r}.below90", pct((b.L < .9).mean()))
    put("A1.incomplete_n", str(int(obs[obs.regimen == "R1"].incomplete_mix.sum())))
    put("A1.R1.below90_n", str(int((obs[obs.regimen == "R1"].L < .9).sum())))
    write(pd.DataFrame(rows), "Table2_coverage_summary",
          f"Table 2. Lower bound (L) of in vitro coverage of the eight EARS-Net pathogens, {N['n_cy']} included country-years, {N['n_countries']} countries, 2012-2025. Countries are the summary unit (median across countries of each country's median; IQR across countries); bound widths and shares are across country-years; pp = percentage points; spectrum-restricted = exploratory deviation D2; spectrum-restricted values use a different pathogen set for each regimen and are not comparable across regimens (Supplementary Table S2 gives a common base).")
    eu = pd.read_csv(R1D / "A1_eu_median_by_year.csv")
    for r in REG:
        for y in (2012, 2025):
            v = eu[(eu.regimen == r) & (eu.year == y)]
            if len(v):
                put(f"EU.{r}.{y}", pct(v.median_L.iloc[0]))
    # S8 independence
    ss = pd.read_csv(R1D / "S_summary.csv")
    s8 = ss[(ss.variant == "S8_independence") & (ss.regimen == "R2")].iloc[0]
    put("S8.R2.median_diff", f1(s8.median_diff_L_pp)); put("S8.R2.max_diff", f1(s8.max_abs_diff_L_pp))
    put("S8.R2.share_outside", pct(s8.share_outside_bounds))
    s8b = ss[(ss.variant == "S8_independence") & (ss.regimen == "R6")].iloc[0]
    put("S8.R6.median_diff", f1(s8b.median_diff_L_pp))
    # sensitivity table
    s1c = S2["S1_corrected"]
    VN = {"S1c": "S1 I counted as not covered (corrected, D1)", "S2_ACI_3GC_unknown": "S2 Acinetobacter 3GC coverage unknown",
          "S3_EFA_carb": "S3 carbapenem covers aminopenicillin-susceptible E. faecalis", "S4_SAU_van099": "S4 S. aureus vancomycin coverage 99%",
          "S5_fixed_mix": "S5 pathogen mix fixed at country average", "S8_independence": "S8 independence of joint resistance (reference)"}
    trows = []
    for v, lab in VN.items():
        rr = {"Sensitivity analysis": lab}
        for r in ["R1", "R2", "R3", "R4", "R5", "R6"]:
            if v == "S1c":
                md, mx = s1c[r]["median_diff_pp"], s1c[r]["max_abs_diff_pp"]
            else:
                x = ss[(ss.variant == v) & (ss.regimen == r)].iloc[0]; md, mx = x.median_diff_L_pp, x.max_abs_diff_L_pp
            rr[f"{REG[r].replace(' (exploratory)', '')}: median (max abs) change in L, pp"] = f"{md + 0:.1f} ({mx:.1f})".replace("-0.0 ", "0.0 ")
        trows.append(rr)
    V10 = json.loads((ROOT / "results/revision10/statistics.json").read_text())
    rr = {"Sensitivity analysis": "Pathogen weights from the smallest instead of the largest tested count (review)"}
    for r in ["R1", "R2", "R3", "R4", "R5", "R6"]:
        w = V10["weights_min"].get(r)
        rr[f"{REG[r].replace(' (exploratory)', '')}: median (max abs) change in L, pp"] = "-" if w is None else f"{w['median_diff']:.1f} ({w['max_abs_diff']:.1f})".replace("-0.0 ", "0.0 ")
    trows.append(rr)
    V4 = json.loads((ROOT / "results/revision4/statistics.json").read_text())
    for v in ("S_S2_ACI_3GC_unknown", "S_S4_SAU_van099"):
        lab = VN[v[2:]]
        for rr in trows:
            if rr["Sensitivity analysis"] == lab:
                rr["Change in U (R1), median (max abs), pp"] = f"{V4['S2_S4_L_and_U'][v]['R1']['dU']:.1f} ({V4['S2_S4_L_and_U'][v]['R1']['dU_max']:.1f})"
    write(pd.DataFrame(trows).fillna("L only"), "Table5_sensitivity",
          "Table 5. Sensitivity analyses (all-pathogen coverage of the eight pathogens): change in the lower bound of coverage versus the primary analysis, percentage points (pp), median across country-years (maximum absolute change). S6/S7 (exclusions) are reported in the text. The original S1 implementation treated R-only groups (MRSA, high-level gentamicin) as missing and is superseded (deviation D1; results/release/S_summary.csv).")
    for r in ["R1", "R2", "R3"]:
        put(f"S1c.{r}.median_diff", f1(s1c[r]["median_diff_pp"]))
    disc = ss[ss.regimen == "A4_discordance"].set_index("variant").median_diff_L_pp
    for k in ["S6_complete_mix", "S7_ge100_isolates"]:
        put(f"{k}.disc", pct(disc[k]))
    # A2/A3
    ch = pd.read_csv(R1D / "A2_change_2012_14_vs_2023_25.csv"); c1 = ch[ch.regimen == "R1"]
    put("A2.n", str(len(c1))); put("A2.decline", str(int((c1.diff_hi < 0).sum()))); put("A2.rise", str(int((c1.diff_lo > 0).sum())))
    put("A2.median", f1(c1.diff_pp.median())); put("A2.min", f1(c1.diff_pp.min())); put("A2.max", f1(c1.diff_pp.max()))
    put("A2.min_country", c1.loc[c1.diff_pp.idxmin(), "country"]); put("A2.max_country", c1.loc[c1.diff_pp.idxmax(), "country"])
    kg = pd.read_csv(R1D / "A3_decomposition_R1.csv")
    put("A3.n", str(len(kg)))
    put("A3.mix_abs_median", f1(kg.mix_pp.abs().median())); put("A3.res_abs_median", f1(kg.resistance_pp.abs().median()))
    put("A3.mix_dominant", str(int((kg.mix_pp.abs() > kg.resistance_pp.abs()).sum())))
    # A4 (pre-registered + D2)
    LAB = {"primary_R1_cov90_ECO10": ("Pre-registered (primary)", "3GC all-pathogen L < 90%", "E. coli 3GC-R > 10%"),
           "R1_cov90_ECO20": ("Pre-registered", "3GC all-pathogen L < 90%", "E. coli 3GC-R > 20%"),
           "R1_cov90_ECOorKPN10": ("Pre-registered", "3GC all-pathogen L < 90%", "E. coli or K. pneumoniae 3GC-R > 10%"),
           "R1_cov80_ECO10": ("Pre-registered", "3GC all-pathogen L < 80%", "E. coli 3GC-R > 10%"),
           "R1_cov95_ECO10": ("Pre-registered", "3GC all-pathogen L < 95%", "E. coli 3GC-R > 10%"),
           "R3_cov90_KPNcarb10": ("Pre-registered", "Carbapenem all-pathogen L < 90%", "K. pneumoniae carbapenem-R > 10%"),
           "R1s_cov90_ECO10": ("Exploratory (D2)", "3GC spectrum L < 90%", "E. coli 3GC-R > 10%"),
           "R1s_cov90_ECO20": ("Exploratory (D2)", "3GC spectrum L < 90%", "E. coli 3GC-R > 20%"),
           "R1s_cov90_ECOorKPN10": ("Exploratory (D2)", "3GC spectrum L < 90%", "E. coli or K. pneumoniae 3GC-R > 10%"),
           "R1s_cov80_ECO10": ("Exploratory (D2)", "3GC spectrum L < 80%", "E. coli 3GC-R > 10%"),
           "R1s_cov95_ECO10": ("Exploratory (D2)", "3GC spectrum L < 95%", "E. coli 3GC-R > 10%"),
           "R3s_cov90_KPNcarb10": ("Exploratory (D2)", "Carbapenem spectrum L < 90%", "K. pneumoniae carbapenem-R > 10%")}
    rows = []
    for src in (S1["A4"], S2["A4s"]):
        for name, d in src.items():
            a, b, c = LAB[name]
            rows.append({"Analysis": a, "Coverage rule": b, "Resistance rule": c, "Country-years": d["n_country_years"],
                         "Flagged by either": d["n_flagged_either"], "Coverage rule only": d["n_cov_only"],
                         "Resistance rule only": d["n_res_only"],
                         "Discordance, % (95% CI)": f"{100*d['discordance']:.1f} ({100*d['discordance_lo']:.1f}-{100*d['discordance_hi']:.1f})",
                         "Kappa (95% CI)": ("0 (not informative: one rule flags all)" if d["n_flagged_either"] == d["n_country_years"] and abs(d["kappa"]) < 1e-9
                                            else f"{d['kappa']:.2f} ({d['kappa_lo']:.2f} to {d['kappa_hi']:.2f})").replace("-0.00", "0.00")})
    write(pd.DataFrame(rows), "Table3_rule_agreement", "Table 3. Agreement between coverage-based and single-pathogen threshold rules. Discordance: country-years flagged by exactly one rule among those flagged by either; 95% CI from a country-cluster bootstrap (2,000 resamples). All-pathogen 3GC rules flag every country-year, so kappa is 0 by construction.")
    h = S1["A4"]["primary_R1_cov90_ECO10"]
    put("H1.disc", pct(h["discordance"])); put("H1.lo", pct(h["discordance_lo"])); put("H1.hi", pct(h["discordance_hi"]))
    put("H1.kappa", f"{h['kappa']:.2f}"); put("H1.n_either", str(h["n_flagged_either"]))
    g = S2["A4s"]["R1s_cov90_ECO10"]
    for k, v in g.items():
        put(f"A4s.{k}", pct(v) if k.startswith("discordance") else (f"{v:.2f}" if isinstance(v, float) else str(v)))
    g3 = S2["A4s"]["R3s_cov90_KPNcarb10"]
    put("A4s.R3.kappa", f"{g3['kappa']:.2f}"); put("A4s.R3.disc", pct(g3["discordance"]))
    # A5 forecasting tables
    rows = []
    for tag, st, summ_path in (("pre-registered (all-pathogen L)", S1["A5"], R1D / "A5_forecast_summary.csv"),
                               ("exploratory D2 (spectrum-restricted L)", S2["A5s"], R2D / "A5s_forecast_summary.csv")):
        sm = pd.read_csv(summ_path)
        for s in ("internal", "external"):
            for m in ["B1", "B2", "B3", "B4", "B5", "B6", "P"]:
                x = sm[(sm.set == s) & (sm.regimen == "R1") & (sm.model == m)].iloc[0]
                d = st[s].get(m)
                rows.append({"Target": tag, "Test set": s, "Model": MOD[m], "n": int(x.n), "CRPS (pp)": round(x.crps, 2),
                             "MAE (pp)": round(x.mae, 2), "95% PI coverage": round(x.cov95, 2), "Mean 95% PI width (pp)": round(x.width95, 1) if "width95" in x.index else "-",
                             "P minus model, CRPS (95% CI)": "-" if d is None else f"{d['diff']:.2f} ({d['lo']:.2f} to {d['hi']:.2f})",
                             "Holm p": "-" if d is None else ("descriptive" if not tag.startswith("pre") or s == "external" else
                                                              (f"{d['p_holm']:.3f}" + (" (floor)" if d["p_holm"] <= 6 / 2000 + 1e-9 else "")))})
                key = "A5" if tag.startswith("pre") else "A5s"
                put(f"{key}.{s}.{m}.crps", f"{x.crps:.2f}"); put(f"{key}.{s}.{m}.cov95", pct(x.cov95))
                if d is not None:
                    put(f"{key}.{s}.{m}.diff", f"{d['diff']:.2f}"); put(f"{key}.{s}.{m}.lo", f"{d['lo']:.2f}")
                    put(f"{key}.{s}.{m}.hi", f"{d['hi']:.2f}"); put(f"{key}.{s}.{m}.pholm", f"{d['p_holm']:.3f}")
            put(f"{'A5' if tag.startswith('pre') else 'A5s'}.{s}.n", str(int(x.n)))
    T4 = pd.DataFrame(rows)
    (ROOT / "supplementary" / "TableS8_forecasting_spectrum.md").write_text("Supplementary Table S8. Forecast performance for spectrum-restricted 3GC coverage (exploratory, deviation D2), descriptive.\n\n" + T4[~T4.Target.str.startswith("pre")].drop(columns=["Target"]).to_markdown(index=False) + "\n")
    rows = T4[T4.Target.str.startswith("pre")].drop(columns=["Target"]).to_dict(orient="records")
    put("CAP.holm_floor", f"6/{2000:,}")  # 6 Holm comparisons x 2,000 pre-registered bootstrap resamples
    write(pd.DataFrame(rows), "Table4_forecasting", "Table 4. Forecast performance for the lower bound of 3GC coverage (R1), horizons 1-3 years pooled. Negative differences favour P. CIs by country-cluster bootstrap (2,000 resamples); Holm correction over six comparisons for the pre-registered internal test only; (floor) = smallest attainable value " + N["CAP.holm_floor"] + ". P's selected settings (damping 0.5, shrinkage multiplier 4, window 8 years; Supplementary Material 2) amount to full pooling of drift. External rows (6 countries) are descriptive; the exact sign-flip test, per-country external differences, per-horizon and leave-one-country-out results were added during review (post hoc re-analyses of archived test predictions) and are reported in the text; exploratory spectrum-restricted results are in Supplementary Table S8.")
    abl = S1["A5"]["internal_ablations"]
    for a, d in abl.items():
        put(f"ABL.{a}", f"{d['diff']:.2f}"); put(f"ABL.{a}.lo", f"{d['lo']:.2f}"); put(f"ABL.{a}.hi", f"{d['hi']:.2f}")
    # A6
    for s in ("internal", "external"):
        e = S2["A6s"][s]; pr = S2["A6s_persistence_rule"][s]
        put(f"A6s.{s}.n", str(e["n"])); put(f"A6s.{s}.events", str(e["n_events"]))
        put(f"A6s.{s}.auroc", f"{e['auroc']:.2f}"); put(f"A6s.{s}.brier", f"{e['brier']:.3f}")
        put(f"A6s.{s}.cal_slope", f"{e['cal_slope']:.2f}"); put(f"A6s.{s}.cal_int", f"{e['cal_intercept']:.2f}")
        put(f"A6s.{s}.pers_brier", f"{pr['brier']:.3f}"); put(f"A6s.{s}.pers_auroc", f"{pr['auroc']:.2f}")
        put(f"A6s.{s}.nb02", f"{e['net_benefit']['0.2']['model']:.3f}"); put(f"A6s.{s}.pers_nb02", f"{pr['net_benefit']['0.2']['model']:.3f}")
        put(f"A6s.{s}.all_nb02", f"{e['net_benefit']['0.2']['treat_all']:.3f}")
    # drivers of coverage-only discordance (spectrum-restricted, D2)
    import sys
    sys.path.insert(0, str(ROOT / "src"))
    from amrproj.data import load_tidy
    t = load_tidy()
    fl = pd.read_csv(R2D / "A4s_flags_R1s_cov90_ECO10.csv")
    d = fl[fl.cov_flag & ~fl.res_flag][["country", "year"]]
    pv = t[t.group.isin(["3GC", "MRSA"])].assign(p=lambda x: x.R / x.N).pivot_table(index=["country", "year"], columns="pathogen", values="p")
    d = d.join(pv, on=["country", "year"])
    put("A4s.covonly_kpn_or_mrsa_gt20", str(int(((d.KPN > 0.2) | (d.SAU > 0.2)).sum())))
    s5 = ss[(ss.variant == "S5_fixed_mix") & (ss.regimen == "R1")].iloc[0]
    put("S5.R1.median_diff", f1(s5.median_diff_L_pp)); put("S5.R1.max_diff", f1(s5.max_abs_diff_L_pp))
    s3 = ss[(ss.variant == "S3_EFA_carb") & (ss.regimen == "R3")].iloc[0]
    put("S3.R3.median_diff", f1(s3.median_diff_L_pp))
    rules = pd.DataFrame([
        ["E. coli", "1 - R(3GC)", "1 - R(AG)", "1 - R(carbapenem)", "intrinsic R"],
        ["K. pneumoniae", "1 - R(3GC)", "1 - R(AG)", "1 - R(carbapenem)", "intrinsic R"],
        ["P. aeruginosa", "intrinsic R", "1 - R(AG)", "1 - R(carbapenem)", "intrinsic R"],
        ["Acinetobacter spp.", "not covered (S2: unknown)", "1 - R(AG)", "1 - R(carbapenem)", "intrinsic R"],
        ["S. aureus", "1 - R(MRSA)", "not counted", "1 - R(MRSA)", "covered (S4: 0.99)"],
        ["S. pneumoniae", "[1 - R(penicillin), 1]", "not counted", "[1 - R(penicillin), 1]", "covered"],
        ["E. faecalis", "intrinsic R", "not counted", "not covered (S3: 1 - R(aminopenicillin))", "1 - R(vancomycin)"],
        ["E. faecium", "intrinsic R", "not counted", "not covered", "1 - R(vancomycin)"]],
        columns=["Pathogen", "3GC", "Aminoglycoside", "Carbapenem", "Vancomycin"])
    write(rules, "Table1_rules", "Table 1. Probability that an isolate is covered by each agent (primary analysis). R(x): proportion resistant to x reported by EARS-Net; intrinsic R: not covered (EUCAST expert rules); combinations: Frechet bounds tightened by the combined-resistance indicator where available.")
    d3 = json.loads((ROOT / "results/extra/D3_ascertainment.json").read_text())
    put("D3.rho_asc", f"{d3['spearman_mix_vs_ascertainment']:.2f}"); put("D3.p_asc", f"{d3['p_asc']:.2f}")
    put("D3.rho_ent", f"{d3['spearman_mix_vs_enterococcal_change']:.2f}"); put("D3.p_ent", f"{d3['p_ent']:.3f}")
    put("D3.share_increase", pct(d3["share_countries_increase"])); put("D3.fold", f"{np.exp(d3['median_log_ratio']):.1f}")
    put("D3.n", str(d3["n"]))
    log = pd.read_csv(ROOT / "results" / "test_access_log.csv")
    put("n_test_access", str(len(log)))
    put("RQ4.best_dev", S1["RQ4_success"]["best_dev_baseline"])
    dev = pd.read_csv(ROOT / "results" / "dev_summary.csv")
    d1 = dev[(dev.regimen == "R1")].sort_values("crps").groupby("model").head(1).set_index("model")
    for m in ["B1", "B2", "B3", "B4", "B5", "B6", "P"]:
        put(f"DEV.{m}.crps", f"{d1.loc[m, 'crps']:.2f}")
    ext = (ROOT / "data/splits/external_countries.txt").read_text().split()
    put("external_list", ", ".join(ext))
    # ---- revision 1 / 2 / release 3
    V1 = json.loads((ROOT / "results/revision1/statistics.json").read_text())
    a3 = V1["A3_corrected"]
    put("A3.n", str(a3["n"])); put("A3.mix_dominant", str(a3["mix_dominant"]))
    put("A3.mix_abs_median", f1(a3["mix_abs_median"])); put("A3.res_abs_median", f1(a3["res_abs_median"]))
    put("A3.mix_ui_excl0", str(a3["mix_ui_excl0"])); put("A3.res_ui_excl0", str(a3["res_ui_excl0"]))
    s8c = V1["S8_corrected"]
    put("S8.R2.share_outside", pct(s8c["share_above_U_median"])); put("S8.R2.share_above_U975", pct(s8c["share_above_U975"]))
    put("S8.R2.excess_median", f1(s8c["excess_over_U_median_pp"])); put("S8.R2.excess_max", f1(s8c["excess_over_U_max_pp"]))
    put("S8.R2.minusL_median", f1(s8c["independence_minus_L_median_pp"]))
    put("empty_sets", str(V1["empty_identified_sets_point"]["n_empty"])); put("empty_cells", str(V1["empty_identified_sets_point"]["n_cells"]))
    cc = V1["combined_conservative"]
    put("cons.ECO", pct(cc["ECO"]["share_m_cons_gt_indep"])); put("cons.KPN", pct(cc["KPN"]["share_m_cons_gt_indep"]))
    put("cons.Nratio", f"{min(cc['ECO']['median_N_ratio'], cc['KPN']['median_N_ratio']):.3f}")
    od = V1["A2_overdispersion"]
    put("A2od.phi", f1(od["phi_median"])); put("A2od.decline", str(od["decline"])); put("A2od.rise", str(od["rise"]))
    for r, d in V1["A2_all_regimens"].items():
        put(f"A2all.{r}.decline", str(d["decline"])); put(f"A2all.{r}.rise", str(d["rise"])); put(f"A2all.{r}.median", f1(d["median"]))
    for r in ("R1", "R3", "R5"):
        for per, v in V1["S1_by_period"][r].items():
            put(f"S1p.{r}.{per}", f1(v))
    pis = V1["PAE_carb_I_share"]
    put("PAE_I.2019", pct(pis["2019"])); put("PAE_I.2020", pct(pis["2020"])); put("PAE_I.2025", pct(pis["2025"]))
    put("S9.median", f1(V1["S9_AG_not_alone"]["median_loss_pp"])); put("S9.max", f1(V1["S9_AG_not_alone"]["max_loss_pp"]))
    put("missing_cells", str(V1["missing_cells"]))
    for k, v in V1["subgroup_region_R1_median_L"].items():
        put("region." + ("CY" if k.startswith("Western Asia") else k), pct(v))  # R04-14
    for k, v in V1["subgroup_size_tertile_R1_median_L"].items():
        put(f"size.{k}", pct(v))
    for r, v in V1["A1_median_of_country_medians"].items():
        put(f"A1c.{r}", pct(v))
    sd = V1["A4s_discordant_straddling_90"]
    put("A4s.straddle", str(sd["n_ui_straddles"])); put("A4s.disc_countries", str(sd["n_countries"]))
    V2 = json.loads((ROOT / "results/revision2/statistics.json").read_text())
    put("U2.tight", f1(V2["U2"]["R2"]["median_tight_pp"])); put("U2.untight", f1(V2["U2"]["R2"]["median_untight_pp"]))
    put("U2.untight_gt10", pct(V2["U2"]["R2"]["share_untight_gt10"])); put("U2.tight_gt10", pct(V2["U2"]["R2"]["share_tight_gt10"]))
    put("U2.R6", f1(V2["U2"]["R6"]["median_tight_pp"]))
    for p_ in ("ECO", "KPN"):
        u = V2["U5"][p_]
        put(f"U5.{p_}.ratio", f1(u["median_ratio"])); put(f"U5.{p_}.q1", f1(u["q1"])); put(f"U5.{p_}.q3", f1(u["q3"]))
        put(f"U5.{p_}.lo_gt1", pct(u["share_lo_gt1"]))
    for k, v in V2["U3"].items():
        put(f"U3.{k}", str(v))
    U1 = json.loads((ROOT / "results/revision2/U1_driams.json").read_text())
    UC = json.loads((ROOT / "results/revision2/U1_driams_C.json").read_text())
    VC = json.loads((ROOT / "results/revision2/U1_driams_C_violations.json").read_text())
    put("UC.n_eco", str(UC["ECO"]["n_both"])); put("UC.n_kpn", str(UC["KPN"]["n_both"]))
    put("UC.ratio_eco", f1(UC["ECO"]["ratio_joint_indep"])); put("UC.ratio_kpn", f1(UC["KPN"]["ratio_joint_indep"]))
    put("UC.err_mid", f1(UC["pooled"]["err_mid_mean"])); put("UC.err_indep", f1(UC["pooled"]["err_ind_mean"]))
    put("UC.width_tight", f1(UC["pooled"]["width_tight_median"])); put("UC.width_untight", f1(UC["pooled"]["width_untight_median"]))
    put("UC.eco_missing3", str(UC["ECO"]["n_both"] - UC["ECO"]["n_all3"])); put("UC.viol_pct", f1(VC["pct"]))
    put("UC.viol_median", f"{VC['median_pp']:.2f}"); put("UC.viol_max", f"{VC['max_pp']:.2f}"); put("UC.viol_ind", f1(VC["ind_err_pp"]))
    put("U1.n_eco", str(U1["ECO"]["n_both"])); put("U1.n_kpn", str(U1["KPN"]["n_both"])); put("U1.n_units", str(U1["pooled"]["n_units"]))
    put("U1.ratio_eco", f1(U1["ECO"]["ratio_joint_indep"])); put("U1.ratio_kpn", f1(U1["KPN"]["ratio_joint_indep"]))
    put("U1.width_tight", f1(U1["pooled"]["width_tight_median"])); put("U1.width_untight", f1(U1["pooled"]["width_untight_median"]))
    put("U1.err_mid", f1(U1["pooled"]["err_mid_mean"])); put("U1.err_indep", f1(U1["pooled"]["err_ind_mean"]))
    put("U1.ind_above_U_eco", f1(U1["ECO"]["ind_above_U_pct"])); put("U1.inside", f1(U1["pooled"]["inside_pct"]))
    rr = []
    for site, UU in (("DRIAMS-B", U1), ("DRIAMS-C", UC)):
      for k, lab in (("ECO", "E. coli"), ("KPN", "K. pneumoniae")):
        u = UU[k]
        rr.append({"Site": site, "Species": lab, "Isolates tested (ceftriaxone and gentamicin)": u["n_both"], "Ceftriaxone R (%)": pct(u["a"]),
                   "Gentamicin R (%)": pct(u["b"]), "Joint R (%)": pct(u["joint"]), "Joint / independence": f1(u["ratio_joint_indep"]),
                   "Truth inside bounds (% of sub-samples)": f1(u["inside_pct"]), "Bound width, tightened / untightened (pp, median)": f"{u['width_tight_median']:.1f} / {u['width_untight_median']:.1f}",
                   "Mean abs. error, midpoint / independence (pp)": f"{u['err_mid_mean']:.1f} / {u['err_ind_mean']:.1f}",
                   "Independence above upper bound (% of sub-samples)": f1(u["ind_above_U_pct"])})
    pd.DataFrame(rr).to_csv(TAB / "TableS3_driams_check.csv", index=False)
    (ROOT / "supplementary" / "TableS3_driams_check.md").write_text("Supplementary Table S3. Isolate-level check of the bounds on DRIAMS-B and DRIAMS-C (2018), 500 random sub-samples of 100 isolates per species (exploratory, deviation D5). Pathogen-level coverage of ceftriaxone plus gentamicin; I counted as covered.\n\n" + pd.DataFrame(rr).to_markdown(index=False) + "\n")
    d25 = pd.read_csv(ROOT / "results/revision2/U3_decision_2025.csv")
    (ROOT / "supplementary" / "TableS2_decision_2025.md").write_text("Supplementary Table S2. Spectrum-restricted lower bounds of coverage in 2025 by country (exploratory), 3GC-resistant E. coli (%), and the 3GC decision under each rule.\n\n" + d25.to_markdown(index=False) + "\n")
    W3 = json.loads((ROOT / "results/revision3/statistics.json").read_text())
    for k, v in W3["U6"].items():
        put(f"U6.{k}.median", f1(v["median_per100k"])); put(f"U6.{k}.q1", f1(v["q1"])); put(f"U6.{k}.q3", f1(v["q3"]))
        put(f"U6.{k}.total2025", f"{int(round(v['total_2025'], -2)):,}")
    mi = W3["U6_independence_misclassified"]
    put("U6.mis2025", f"{int(round(mi['total_2025'], -2)):,}"); put("U6.mis_all", f"{int(round(mi['total_2012_2025'], -3)):,}")
    put("U6.iso2025", f"{int(round(mi['isolates_2025'], -3)):,}")
    u7 = W3["U7"]
    put("U7.n_near_2025", str(u7["n_near_2025"])); put("U7.n_2025", str(u7["n_2025"]))
    put("U7.margin_2012", f1(u7["median_margin_2012"])); put("U7.margin_2025", f1(u7["median_margin_2025"]))
    put("U7.share_2012", pct(u7["share_2012"]))
    V3 = json.loads((ROOT / "results/release3/statistics.json").read_text())
    for est in ("spectrum_R1", "spectrum_R2"):
        for sname in ("internal", "external"):
            d = V3[est][sname]
            for k in ("brier_P", "brier_B1", "auroc_P", "auroc_B1", "cal_slope_P", "citl_P", "n_events", "n"):
                if k in d:
                    put(f"D4.{est}.{sname}.{k}", f"{d[k]:.3f}" if isinstance(d[k], float) else str(d[k]))
            for k in ("brier_diff_ci", "auroc_diff_ci", "auroc_P_ci", "brier_P_ci"):
                if k in d:
                    put(f"D4.{est}.{sname}.{k}", f"{d[k][0]:.3f} to {d[k][1]:.3f}")
    lt = [x for x in V3["spectrum_R1"]["lead_time"] if x["lead"] is not None]
    put("D4.lead.n_countries", str(len(V3["spectrum_R1"]["lead_time"]))); put("D4.lead.n_alerted", str(len(lt)))
    put("D4.lead.median", f1(float(np.median([x["lead"] for x in lt]))) if lt else "NA")
    put("ABL.P_hist2012.internal", f"{S1['A5']['internal_ablations']['P_hist2012']['diff']:.2f}")
    put("A5.internal.B1.pholm_txt", f"{S1['A5']['internal']['B1']['p_holm']:.3f}")
    # ---- revision 4 + corrected D3
    V4 = json.loads((ROOT / "results/revision4/statistics.json").read_text())
    d3 = json.loads((ROOT / "results/extra/D3_ascertainment.json").read_text())
    put("D3.rho_asc", f"{d3['spearman_mix_vs_ascertainment']:.2f}"); put("D3.p_asc", f"{d3['p_asc']:.3f}")
    put("D3.ci_asc", f"{d3['ci_asc'][0]:.2f} to {d3['ci_asc'][1]:.2f}"); put("D3.rho_ent", f"{d3['spearman_mix_vs_enterococcal_change']:.2f}")
    put("D3.ci_ent", f"{d3['ci_ent'][0]:.2f} to {d3['ci_ent'][1]:.2f}"); put("D3.p_ent", "<0.001" if d3["p_ent"] < 0.001 else f"{d3['p_ent']:.3f}")
    lp = V4["mix_largest_abs_pathogen_counts"]
    for k in ("ECO", "SAU", "KPN", "SPN"):
        put(f"MIXP.{k}", str(lp.get(k, 0)))
    put("noSPN.mix_dominant", str(V4["no_SPN"]["mix_dominant"])); put("noSPN.n", str(V4["no_SPN"]["n"]))
    put("mixres.rho", f"{V4['mix_res_spearman']['rho']:.2f}"); put("mixres.p", f"{V4['mix_res_spearman']['p']:.2f}")
    put("S10.median", f1(V4["S10_AG_only_contribution_pp"]["median"])); put("S10.max", f1(V4["S10_AG_only_contribution_pp"]["max"]))
    put("S11.median", f1(V4["S11_SPN_RplusI"]["R1"]["median"])); put("S11.max", f1(V4["S11_SPN_RplusI"]["R1"]["max"]))
    ea = V4["ECO_AG_I_share"]; put("ECO_AG_I.2018", pct(ea["2018"])); put("ECO_AG_I.2020", pct(ea["2020"])); put("ECO_AG_I.2022", pct(ea["2022"]))
    for r in ("R1", "R3"):
        put(f"S6L.{r}", pct(V4["S6_median_L"][r])); put(f"S7L.{r}", pct(V4["S7_median_L"][r])); put(f"S0L.{r}", pct(V4["primary_median_L_country_years"][r]))
    put("S2.U.median", f1(V4["S2_S4_L_and_U"]["S_S2_ACI_3GC_unknown"]["R1"]["dU"])); put("S2.U.max", f1(V4["S2_S4_L_and_U"]["S_S2_ACI_3GC_unknown"]["R1"]["dU_max"]))
    sf = V4["external_signflip"]; put("SF.B5.p", f"{sf['B5']['p_exact']:.3f}"); put("SF.B1.p", f"{sf['B1']['p_exact']:.3f}")
    tr = V4["transitions"]
    for k in ("n_cases", "n_transitions", "n_new_crossings_below", "n_recoveries"):
        put(f"TR.{k}", str(tr[k]))
    put("TR.brier_P", f"{tr['brier_P']:.2f}"); put("TR.brier_B1", f"{tr['brier_B1']:.2f}"); put("TR.mean_pP", f"{tr['mean_pP_new_crossings']:.2f}")
    put("A4s.ecoli_straddle", str(V4["A4s_ecoli_side_straddle"]))
    for k in ("internal", "external"):
        dd = V3["spectrum_R1"][k]
        put(f"D4.{k}.citl_P", f"{dd['citl_P']:.2f}"); put(f"D4.{k}.slope_P", f"{dd['cal_slope_P']:.2f}")
        put(f"D4.{k}.auroc_P_ci", f"{dd['auroc_P_ci'][0]:.3f} to {dd['auroc_P_ci'][1]:.3f}")
    # supplementary tables
    SUP = ROOT / "supplementary"
    pd.read_csv(ROOT / "results/revision4/A2_all_regimens.csv").to_markdown(SUP / "TableS4_change_all_regimens.md", index=False)
    pk = pd.read_csv(ROOT / "results/revision4/mix_by_pathogen.csv").round(2)
    (SUP / "TableS5_mix_by_pathogen.md").write_text("Supplementary Table S5. Pathogen-level contributions to the mix component of the change in 3GC coverage (percentage points), 2012-2014 vs 2023-2025; P. aeruginosa, Acinetobacter and enterococci contribute 0 to the mix term because their 3GC coverage is 0 (their weight change acts through the other pathogens' shares). Greece excluded (no S. pneumoniae data before 2022).\n\n" + pk.to_markdown(index=False) + "\n")
    obs.round(4).to_csv(SUP / "TableS6_coverage_country_year.csv", index=False)
    ew = []
    for est in ("spectrum_R1", "spectrum_R2"):
        for k in ("internal", "external"):
            dd = V3[est][k]
            ew.append({"Target": est, "Set": k, "n": dd["n"], "events": dd["n_events"], "Brier P": round(dd["brier_P"], 3), "Brier persistence": round(dd["brier_B1"], 3),
                       "Brier diff 95% CI": " to ".join(f"{x:.3f}" for x in dd.get("brier_diff_ci", [np.nan, np.nan])),
                       "AUROC P": round(dd.get("auroc_P", np.nan), 3), "AUROC persistence": round(dd.get("auroc_B1", np.nan), 3),
                       "Calibration-in-the-large P": round(dd.get("citl_P", np.nan), 2), "Calibration slope P": round(dd.get("cal_slope_P", np.nan), 2)})
    (SUP / "TableS7_early_warning.md").write_text("Supplementary Table S7. Early-warning metrics (exploratory D2/D4) for spectrum-restricted coverage below 90%; P versus probabilistic persistence; probabilities smoothed (k+0.5)/(n+1); CIs by country-cluster bootstrap. All-pathogen targets: not estimable (all test cases below 90%). Calibration slopes far from 1 for R2 reflect near-perfect separation.\n\n" + pd.DataFrame(ew).to_markdown(index=False) + "\n")
    # ---- revision 5
    V5 = json.loads((ROOT / "results/revision5/statistics.json").read_text())
    ss_ = V5["stable_subset"]; put("STAB.n", str(ss_["n"])); put("STAB.mix_dominant", str(ss_["mix_dominant"])); put("STAB.fold", f1(ss_["cut_fold"]))
    im = V5["incomplete_mix"]; put("IM.n", str(im["n"])); put("IM.median", f"{im['median_share_missing_pp']:.2f}"); put("IM.max", f1(im["max_shift_pp"]))
    s67 = V5["S6S7_table"]
    put("S67.maxdiff", f1(max(abs(v[k] - v["primary"]) * 100 for v in s67.values() for k in ("S6", "S7"))))
    pcb5 = V5["external_per_country"]["B5"]; put("EXT.n_worse_B5", str(sum(v > 0 for v in pcb5.values())))
    SUP = ROOT / "supplementary"
    f2 = pd.read_csv(ROOT / "results/revision5/forecast_R2_R3.csv")
    pc = pd.read_csv(ROOT / "results/revision5/external_per_country_crps_diff.csv").rename(columns={"Unnamed: 0": "country", "B1": "P minus persistence", "B5": "P minus ARIMA"})
    (SUP / "TableS9_forecast_secondary.md").write_text("Supplementary Table S9. (a) Forecast performance for 3GC plus aminoglycoside (R2) and carbapenem (R3) lower bounds, locked test, pre-registered secondary targets (CRPS, MAE and interval width in percentage points). (b) Per-country mean CRPS difference for R1 in the six external countries (positive = P worse).\n\n(a)\n\n" + f2.to_markdown(index=False) + "\n\n(b)\n\n" + pc.to_markdown(index=False) + "\n")
    s67t = pd.DataFrame([{"Regimen": REG[r], "Primary (all country-years)": pct(v["primary"]), "S6 (complete mix)": pct(v["S6"]), "S7 (>= 100 isolates)": pct(v["S7"])} for r, v in s67.items()])
    mbt = pd.read_csv(ROOT / "results/revision5/incomplete_mix_bounds.csv").round(4)
    (SUP / "TableS10_S6_S7_incomplete_mix.md").write_text("Supplementary Table S10. (a) Median lower bound of coverage (%) across country-years, primary analysis and exclusions S6/S7. (b) Bounds for the bias from weight 0 for a missing pathogen in the " + N["A1.incomplete_n"] + " incomplete-mix country-years: the missing pathogen is given the country's average share with coverage 0 (worst) or 1 (best), R1.\n\n(a)\n\n" + s67t.to_markdown(index=False) + "\n\n(b)\n\n" + mbt.to_markdown(index=False) + "\n")
    om = pd.DataFrame([
        ["Enterobacter, Citrobacter, Serratia (AmpC producers)", "lower (intrinsic/derepressed AmpC)", "small", "small", "lower"],
        ["Proteus and other Enterobacterales", "mostly higher", "higher", "higher", "higher"],
        ["Beta-haemolytic and viridans streptococci", "higher", "unchanged (not counted)", "higher", "higher"],
        ["Coagulase-negative staphylococci", "lower (frequent meticillin resistance)", "unchanged", "lower", "higher (vancomycin)"],
        ["Anaerobes", "lower", "lower", "higher", "higher"],
        ["Candida species", "lower (not covered)", "lower", "lower", "lower"]],
        columns=["Omitted group", "3GC (R1)", "3GC + aminoglycoside (R2)", "Carbapenem (R3)", "Carbapenem + vancomycin (R5)"])
    (SUP / "TableS11_omitted_pathogens.md").write_text("Supplementary Table S11. Expected direction of change in coverage if pathogen groups absent from EARS-Net were included (qualitative, based on intrinsic activity spectra; typical shares are setting-dependent and not available from EARS-Net).\n\n" + om.to_markdown(index=False) + "\n")
    # ---- revision 6, dev fix, rescore
    V6 = json.loads((ROOT / "results/revision6/statistics.json").read_text())
    dv = V6["decomposition_variants"]
    for k, v in dv.items():
        put(f"DV.{k}.mixdom", str(v["mix_dominant"])); put(f"DV.{k}.n", str(v["n"])); put(f"DV.{k}.ndecl", str(v["n_decline"]))
        put(f"DV.{k}.total", f1(v["total_median"]))
    tc = V6["trend_constant_countries"]; put("TC.n", str(tc["n_countries"])); put("TC.2012", pct(tc["med_2012"])); put("TC.2025", pct(tc["med_2025"]))
    for th, v in V6["spectrum_agreement_thresholds"].items():
        k = str(int(round(float(th) * 100)))
        put(f"AGT.{k}.kappa", f"{v['kappa']:.2f}"); put(f"AGT.{k}.disc", pct(v["discordance"]))
    ie = V6["independence_excess"]; put("IE.median", f1(ie["median_of_medians"])); put("IE.lo_gt0", pct(ie["share_lo_gt0"])); put("IE.max", f1(ie["max_median"]))
    cb = V6["common_base_2025"]
    for r in ["R1", "R2", "R3", "R4", "R5"]:
        put(f"CB.{r}.n", str(cb[r]["n_ge90"])); put(f"CB.{r}.median", pct(cb[r]["median"]))
    put("CB.n", str(cb["n_countries"])); put("CB.none", str(cb["n_none_ge90"]))
    put("S12.median", f1(V6["S12_SPN_nonwildtype"]["R1"]["median_diff_pp"])); put("S12.max", f1(V6["S12_SPN_nonwildtype"]["R1"]["max_abs_pp"]))
    put("S13.R1.L", pct(V6["S13_MSSA_not_3GC"]["R1"]["median_L"])); put("S13.R1.diff", f1(V6["S13_MSSA_not_3GC"]["R1"]["median_diff_pp"]))
    cl = json.loads((ROOT / "results/revision6/clamp.json").read_text())
    put("CLAMP.median", f"{cl['median_clamp_freq'] * 100:.2f}"); put("CLAMP.gt5", pct(cl["share_cells_gt5pct"]))
    dfb = json.loads((ROOT / "results/dev_fix_best.json").read_text())
    put("DEVFIX.best", MOD[dfb["best_dev_baseline"]]); put("DEVFIX.best_crps", f"{dfb['best_dev_crps']:.2f}")
    bb = dfb["best_dev_baseline"]; dd = S1["A5"]["internal"][bb]
    put("DEVFIX.diff", f"{dd['diff']:.2f}"); put("DEVFIX.lo", f"{dd['lo']:.2f}"); put("DEVFIX.hi", f"{dd['hi']:.2f}"); put("DEVFIX.pholm", f"{dd['p_holm']:.3f}")
    rs = json.loads((ROOT / "results/release3/rescore.json").read_text())
    put("LEAD.n_new", str(len(rs["lead_new_crossings"]))); put("LEAD.n_alerted", str(sum(1 for x in rs["lead_new_crossings"] if x["lead"])))
    put("NB.int.P", f"{rs['internal']['net_benefit']['0.2']['pP']:.3f}"); put("NB.int.B1", f"{rs['internal']['net_benefit']['0.2']['pB1']:.3f}")
    od = V1["A2_overdispersion"]; put("A2od.mult", f"{od['ci_multiplier']:.2f}")
    V7 = json.loads((ROOT / "results/revision7/statistics.json").read_text())
    for lab in ("all", "spectrum"):
        for k in ("80", "85", "90"):
            d = V7[lab][k]
            put(f"DC.{lab}.{k}.meets", str(d["n_ind_meets"])); put(f"DC.{lab}.{k}.false", str(d["n_false_meet_medianU"]))
            put(f"DC.{lab}.{k}.false975", str(d["n_false_meet_U975"])); put(f"DC.{lab}.{k}.countries", str(d["n_countries_false_meet"]))
        put(f"DC.{lab}.rank_flip", str(V7[lab]["rank_flip"])); put(f"DC.{lab}.rank_flip_pct", pct(V7[lab]["rank_flip"] / V7[lab]["n"]))
    put("DC.spectrum.2025_90", ", ".join(V7["spectrum"]["false_meet_2025_90"]))
    put("DC.spectrum.90.false_pct", pct(V7["spectrum"]["90"]["n_false_meet_medianU"] / V7["spectrum"]["90"]["n_ind_meets"]))
    V8 = json.loads((ROOT / "results/revision8/statistics.json").read_text())
    put("R8.eco_share", pct(V8["ecoli_share_spectrum_median"])); put("R8.rho_eco", f"{V8['spearman_spectrumcov_vs_ecoliR']:.2f}")
    put("R8.multi_kappa", f"{V8['multi_rule_agreement']['kappa']:.2f}"); put("R8.multi_covonly", str(V8["multi_rule_agreement"]["n_cov_only"]))
    put("R8.multi_resonly", str(V8["multi_rule_agreement"]["n_res_only"]))
    put("R8.dep_ECO", f1(V8["dependence_ratio_AG_IasR"]["ECO"])); put("R8.dep_KPN", f1(V8["dependence_ratio_AG_IasR"]["KPN"]))
    put("R8.subsets", f"{V8['six_country_subsets']['n_subsets']:,}"); put("R8.subsets_worse", pct(V8["six_country_subsets"]["share_P_worse_than_ARIMA"]))
    for h, v in V8["P_minus_persistence_by_h"].items():
        put(f"R8.h{h}", f"{v:.2f}")
    put("R8.loo_lo", f"{V8['P_minus_persistence_loo_range'][0]:.2f}"); put("R8.loo_hi", f"{V8['P_minus_persistence_loo_range'][1]:.2f}")
    tf = V8["driams_tested_fraction"]
    for k, (a_, b_) in tf.items():
        put(f"R8.tf.{k}", f"{a_} of {b_}")
    put("R8.errL_B", f1(V8["driams_B_err_L"]["ECO"])); put("R8.errI_B", f1(V8["driams_B_err_ind"]["ECO"]))
    put("R8.errL_C", f1(V8["driams_C_err_L"]["ECO"])); put("R8.errI_C", f1(V8["driams_C_err_ind"]["ECO"]))
    put("R8.FR2023_iso", f"{V8['FR2023']['isolates']:,}")
    V9 = json.loads((ROOT / "results/revision9/statistics.json").read_text())
    put("R9.kmin", f"{V9['grid_kappa_range'][0]:.2f}"); put("R9.kmax", f"{V9['grid_kappa_range'][1]:.2f}")
    for r in ("R1", "R3"):
        w = V9["weights_min"][r]
        put(f"R9.w.{r}.max", f1(w["median_max"])); put(f"R9.w.{r}.min", f1(w["median_min"])); put(f"R9.w.{r}.diff", f1(w["abs_diff_median"]))
    grid = pd.read_csv(ROOT / "results/revision9/rule_grid.csv")
    (SUP / "TableS12_rule_grid.md").write_text("Supplementary Table S12. Agreement between the coverage rule (spectrum-restricted lower bound of 3GC coverage below the threshold) "
        "and the single-pathogen rule (3GC-resistant E. coli above 10%) across thresholds and spectra (exploratory, added during review). below = % of country-years "
        "with L below the threshold. Recomputed with fresh Monte Carlo draws, so the D2 row may differ from Table 3 by Monte Carlo error.\n\n" + grid.to_markdown(index=False) + "\n")
    s2 = pd.read_csv(ROOT / "results/revision8/TableS2_common_base_2025.csv")
    cols = ["country", "isolates"] + [f"{r}_{k}" for r in ("R1", "R2", "R3", "R5") for k in ("L", "90")]
    (ROOT / "supplementary" / "TableS2_decision_2025.md").write_text(
        "Supplementary Table S2. NOT A TREATMENT RECOMMENDATION. In vitro coverage (lower bound L, %) in 2025 on a common base of six pathogens "
        "(E. coli, K. pneumoniae, P. aeruginosa, Acinetobacter spp., S. aureus, S. pneumoniae) and classification at 90% using the 95% uncertainty interval: "
        "meets = 2.5th percentile of L >= 90%; does not meet = 97.5th percentile of U < 90%; otherwise uncertain. Full 85/90/95% classification in "
        "results/revision8/TableS2_common_base_2025.csv. Countries with < 100 isolates: " + ", ".join(s2[s2.isolates < 100].country) + " (interpret with caution).\n\n"
        + s2[cols].to_markdown(index=False) + "\n\nCountries per category at 85%, 90% and 95% (meets / uncertain / does not meet):\n\n"
        + pd.DataFrame([dict(regimen=r, **{f"{th}%": " / ".join(str(int((s2[f"{r}_{th}"] == k).sum())) for k in ("meets", "uncertain", "does not meet")) for th in (85, 90, 95)})
                        for r in ("R1", "R2", "R3", "R5")]).to_markdown(index=False) + "\n")
    for r, w in V10["weights_min"].items():
        put(f"R10.w.{r}.min", f1(w["min_count"])); put(f"R10.w.{r}.diff", f1(w["abs_diff_median"]))
    for lab, d in V10["S8"].items():
        put(f"R10.S8.{lab}.median", f1(d["median_excess"])); put(f"R10.S8.{lab}.pos", pct(d["share_pos"]))
    put("R10.S8.y1921", f1(V10["S8_2019_2021_vs_other"][0])); put("R10.S8.yother", f1(V10["S8_2019_2021_vs_other"][1]))
    put("R10.R2.agI", f1(V10["R2_median"]["AG_I_as_R"]))
    yy = V10["S8_by_year"]; put("R10.S8.ymin", f1(min(yy.values()))); put("R10.S8.ymax", f1(max(yy.values())))
    dy = V10["dep_ratio_ECO_by_year"]; put("R10.dep.ymin", f1(min(dy.values()))); put("R10.dep.ymax", f1(max(dy.values())))
    an = pd.read_csv(ROOT / "results/revision10/annual_S8_dependence.csv")
    (SUP / "TableS13_annual_independence.md").write_text("Supplementary Table S13. Annual median across included countries of the excess of independence-based coverage of 3GC plus aminoglycoside over the upper bound U (all-pathogen coverage, percentage points), primary and with aminoglycoside I results counted as resistant, and annual median dependence ratio m/(a b) for E. coli. 2019-2021: years of EUCAST breakpoint revisions affecting the I category (added during review).\n\n" + an.to_markdown(index=False) + "\n")
    RT = json.loads((ROOT / "results/revision10/runtime.json").read_text()); put("RT.seconds", f"{RT['seconds']:.0f}")
    s2u = pd.read_csv(ROOT / "results/revision8/TableS2_common_base_2025.csv")
    for r in ("R1", "R2", "R3", "R5"):
        put(f"CBU.{r}", str(int((s2u[f"{r}_90"] == "meets").sum())))
    ic = pd.read_csv(R1D / "inclusion.csv")
    for x in ic[~ic.included].itertuples():
        put(f"EXC.{x.country}{x.year}.npath", str(int(x.n_pathogens))); put(f"EXC.{x.country}{x.year}.iso", f"{int(x.total_isolates):,}")
    ex = pd.read_csv(R1D / "A5_forecast_summary.csv").query("set == 'external' and regimen == 'R1'")
    put("EXT.cov95.min", pct(ex.cov95.min())); put("EXT.cov95.max", pct(ex.cov95.max()))
    put("EXT.w95.min", f"{ex.width95.min():.0f}"); put("EXT.w95.max", f"{ex.width95.max():.0f}")
    R5C = json.loads((ROOT / "results/review_controls/r05_decomposition_controls.json").read_text())
    put("R5C.min.mixdom", str(R5C["weights=min N across groups"]["mix_dominant"])); put("R5C.min.n", str(R5C["weights=min N across groups"]["n"]))
    for k, v in list(N.items()):
        if isinstance(v, str) and v.startswith("-") and v[1:].replace(".", "", 1).isdigit():
            N[k + ".abs"] = v[1:]
    (ROOT / "results" / "numbers.json").write_text(json.dumps(N, indent=1, sort_keys=True))
    print(len(N), "numbers;", "tables written")


if __name__ == "__main__":
    main()
