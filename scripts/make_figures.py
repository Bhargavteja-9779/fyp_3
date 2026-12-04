#!/usr/bin/env python3
"""All figures, generated only from results files (H.1).
Usage: python scripts/make_figures.py [results/release|results/rehearsal] [out_dir]
Palette: validated categorical palette (dataviz reference instance; validator PASS, contrast WARN ->
every figure has a companion table and direct labels). Sequential: single blue ramp."""
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "results" / "release"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "figures"
OUT.mkdir(parents=True, exist_ok=True)
STATS = json.loads((SRC.parent / "statistics.json" if (SRC.parent / "statistics.json").exists() and SRC.name == "release"
                    else SRC / "statistics.json").read_text())

CAT = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17", "#6a4ce2", "#ec4647"]  # regimens / generic
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"
SEQ = LinearSegmentedColormap.from_list("blue", ["#cce3fd", "#84b9f3", "#338ced", "#1b64be", "#0e3d7e"])
# Okabe-Ito colour-blind-safe palette; one fixed colour/marker per forecasting model, used in Figures 7 and 8 (R09-5)
OI = {"blue": "#0072B2", "orange": "#E69F00", "green": "#009E73", "pink": "#CC79A7", "sky": "#56B4E9",
      "verm": "#D55E00", "yellow": "#F0E442", "black": "#000000", "grey": "#7F7F7F"}
REG_LABEL = {"R1": "3GC", "R2": "3GC + aminoglycoside", "R3": "Carbapenem", "R4": "3GC + vancomycin",
             "R5": "Carbapenem + vancomycin", "R6": "Aminopenicillin + aminoglycoside"}
# labels identical to Table 4 (P renamed per R09-6)
MODEL_LABEL = {"B1": "Persistence", "B2": "Mean of last 3 years", "B3": "Local linear trend",
               "B4": "Damped-trend ETS", "B5": "ARIMA (AICc)", "B6": "Gradient boosting (LightGBM)",
               "P": "Component damped-trend model, pooled drift (P)"}
MODEL_COL = {"B1": OI["blue"], "B2": OI["orange"], "B3": OI["green"], "B4": OI["pink"], "B5": OI["sky"],
             "B6": OI["black"], "P": OI["verm"]}
MODEL_MK = {"B1": "o", "B2": "s", "B3": "^", "B4": "D", "B5": "v", "B6": "X", "P": "o"}
COUNTRY_NAME = {"BE": "Belgium", "DE": "Germany", "ES": "Spain", "FI": "Finland", "IS": "Iceland", "IT": "Italy"}

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.edgecolor": INK2, "axes.labelcolor": INK,
                     "xtick.color": INK2, "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6, "legend.frameon": False,
                     "savefig.dpi": 300, "figure.dpi": 100})


def save(fig, name):
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight")
    fig.savefig(OUT / f"{name}.png", bbox_inches="tight")
    from PIL import Image  # R00-10: RGB TIFF without alpha for production
    Image.open(OUT / f"{name}.png").convert("RGB").save(OUT / f"{name}.tiff", compression="tiff_lzw", dpi=(300, 300))
    plt.close(fig)


def fig_heatmap(obs):
    o = obs[obs.regimen == "R1"].pivot(index="country", columns="year", values="L") * 100
    o = o.loc[o.mean(axis=1).sort_values().index]
    fig, ax = plt.subplots(figsize=(6.8, 6.2))
    vmin = np.nanmin(o.values)
    im = ax.imshow(o.values, aspect="auto", cmap=SEQ, vmin=vmin, vmax=100)

    def lum(c):  # relative luminance of a cell colour -> dark text on light cells
        r, g, b = [(x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4) for x in c[:3]]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    ax.set_xticks(range(o.shape[1])); ax.set_xticklabels(o.columns, rotation=90)
    ax.set_yticks(range(o.shape[0])); ax.set_yticklabels(o.index)
    ax.grid(False)
    for (i, j), v in np.ndenumerate(o.values):
        if np.isfinite(v):
            ax.text(j, i, f"{v:.0f}", ha="center", va="center", fontsize=5.5, color=INK if lum(SEQ((v - vmin) / (100 - vmin))) > 0.35 else "white")
    cb = fig.colorbar(im, ax=ax, shrink=0.6); cb.set_label("Lower bound of 3GC coverage (%), eight pathogens")
    ax.set_title("Third-generation cephalosporin coverage of the eight EARS-Net pathogens", loc="left", fontsize=9)
    save(fig, "Fig3_R1_coverage_heatmap")


def fig_eu_trend(eu):
    fig, ax = plt.subplots(figsize=(6.8, 3.6))
    for i, r in enumerate(["R1", "R2", "R3", "R4", "R5"]):
        g = eu[eu.regimen == r].sort_values("year")
        ax.plot(g.year, g.median_L * 100, color=CAT[i], lw=2, label=REG_LABEL[r])
        ax.fill_between(g.year, g.q1_L * 100, g.q3_L * 100, color=CAT[i], alpha=0.12, lw=0)
        if r == "R2":
            ax.plot(g.year, g.median_U * 100, color=CAT[i], lw=1, ls="--")
    ax.set_ylabel("Coverage, lower bound (%)"); ax.set_xlabel("Year")
    ax.set_xticks(range(int(eu.year.min()), int(eu.year.max()) + 1, 2))
    from matplotlib.lines import Line2D
    h, l = ax.get_legend_handles_labels()
    h.append(Line2D([], [], color=CAT[1], lw=1, ls="--")); l.append("Upper bound U, 3GC + aminoglycoside (median)")
    ax.legend(h, l, loc="lower left", fontsize=6.5, ncol=2)
    ax.set_title("Median across countries (solid: lower bound L; band: interquartile range)", loc="left", fontsize=8)
    save(fig, "Fig4_EU_median_coverage")


def fig_change(ch, kg):
    c = ch[ch.regimen == "R1"].sort_values("diff_pp")
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 5.6), sharey=True, gridspec_kw={"width_ratios": [1.3, 1]})
    ax = axes[0]
    y = np.arange(len(c))
    ax.errorbar(c.diff_pp, y, xerr=[c.diff_pp - c.diff_lo, c.diff_hi - c.diff_pp], fmt="o", ms=4,
                color=CAT[0], ecolor=CAT[0], elinewidth=1, capsize=0)
    ax.axvline(0, color=INK2, lw=0.8)
    ax.set_yticks(y); ax.set_yticklabels(c.country)
    ax.set_xlabel("Change in 3GC coverage lower bound,\n2023-2025 vs 2012-2014 (percentage points, 95% UI)")
    k = kg.set_index("country").reindex(c.country)
    miss = [x for x in c.country if not np.isfinite(k.loc[x, "mix_pp"]) or not np.isfinite(k.loc[x, "resistance_pp"])]
    print(f"[Fig5] countries in change panel: {len(c)}; lacking decomposition bars: {miss}")
    ax2 = axes[1]
    ax2.barh(y - 0.2, k.mix_pp, height=0.38, color=CAT[1], label="Pathogen mix")
    ax2.barh(y + 0.2, k.resistance_pp, height=0.38, color=CAT[6], label="Within-pathogen resistance")
    ax2.axvline(0, color=INK2, lw=0.8)
    ax2.set_xlabel("Decomposition of change (percentage points)")
    ax2.legend(loc="lower center", bbox_to_anchor=(0.5, 1.0), fontsize=6.5, ncol=2)
    save(fig, "Fig5_change_and_decomposition")


def fig_agreement(flag_csv, t_eco):
    f = pd.read_csv(flag_csv).merge(t_eco, on=["country", "year"], how="left")
    # colour-blind-safe, strongly contrasting hues (Okabe-Ito); discordant groups drawn last and larger (R09-15)
    groups = [((False, False), "Neither rule flags", OI["grey"], "o", 10, 0.35, 1),
              ((True, True), "Both rules flag", OI["black"], "o", 10, 0.35, 2),
              ((True, False), "Coverage only", OI["verm"], "s", 26, 0.75, 3),
              ((False, True), "E. coli rule only", OI["sky"], "^", 30, 0.9, 4)]
    fig, ax = plt.subplots(figsize=(5.6, 4.4))
    axin = ax.inset_axes([0.66, 0.68, 0.32, 0.30])
    for a_ in (ax, axin):
        for (cf, rf), lab, col, mk, sz, al, z in groups:
            g = f[(f.cov_flag == cf) & (f.res_flag == rf)]
            a_.scatter(g.eco3gc * 100, g.L * 100, s=sz, color=col, marker=mk, alpha=al, zorder=z,
                       edgecolor="white" if a_ is ax else INK, linewidth=0.3 if a_ is ax else 0.4,
                       label=f"{lab} (n={len(g)})" if a_ is ax else None)
        a_.axvline(10, color=INK2, lw=0.8, ls="--"); a_.axhline(90, color=INK2, lw=0.8, ls="--")
    axin.set_xlim(5, 18); axin.set_ylim(84, 96); axin.tick_params(labelsize=6); axin.set_title("Zoom at thresholds", fontsize=6.5, loc="left")
    ax.indicate_inset_zoom(axin, edgecolor=INK2)
    ax.set_xlabel("3GC-resistant E. coli (% of invasive isolates); dashed: 10% rule")
    ax.set_ylabel(("3GC coverage lower bound (%), eight pathogens" if "A4s" not in str(flag_csv)
                   else "Spectrum-restricted 3GC coverage, lower bound (%)") + "; dashed: 90% rule")
    h, l = ax.get_legend_handles_labels()
    order = [3, 2, 0, 1]  # discordant groups first
    ax.legend([h[i] for i in order], [l[i] for i in order], fontsize=6.5, loc="lower left")
    save(fig, "Fig6_rule_agreement")


def fig_forecast(summ, byh, stats):
    fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.2), sharey=True)
    models = ["B1", "B2", "B3", "B4", "B5", "B6", "P"]
    for ax, s in zip(axes, ["internal", "external"]):
        d = byh[(byh.set == s) & (byh.regimen == "R1")]
        for m in models:
            g = d[d.model == m].sort_values("h")
            ax.plot(g.h, g.crps, marker=MODEL_MK[m], ms=4, lw=2.6 if m == "P" else 1.2, color=MODEL_COL[m],
                    label=MODEL_LABEL[m], zorder=5 if m == "P" else 3)
        ax.set_xticks([1, 2, 3]); ax.set_xlabel("Horizon (years after origin)")
        ax.set_title({"internal": "Locked temporal test, internal countries (n = 135)",
                      "external": "External countries (n = 36)"}[s], loc="left", fontsize=8)
    axes[0].set_ylabel("Mean CRPS (percentage points; lower is better)")
    axes[1].legend(fontsize=6, loc="upper left", bbox_to_anchor=(1.0, 1.0))
    save(fig, "Fig7_forecast_crps_by_horizon")


def fig_decision(stats=None):
    """R04-8: decision curves from release run 3 predictions (smoothed probabilities; P vs probabilistic persistence)."""
    rs = json.loads((ROOT / "results/release3/rescore.json").read_text())
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.0), sharey=True)
    for ax, s in zip(axes, ["internal", "external"]):
        nb = rs[s]["net_benefit"]; pts = sorted(float(k) for k in nb)
        ax.plot(pts, [nb[str(p)]["pP"] for p in pts], color=MODEL_COL["P"], lw=2.6, marker=MODEL_MK["P"], ms=4,
                label=MODEL_LABEL["P"], zorder=5)
        ax.plot(pts, [nb[str(p)]["pB1"] for p in pts], color=MODEL_COL["B1"], lw=1.4, marker=MODEL_MK["B1"], ms=3,
                label=MODEL_LABEL["B1"] + " (probabilistic)")
        ax.plot(pts, [nb[str(p)]["all"] for p in pts], color=INK2, lw=1.2, ls="-.", label="Alert all")
        ax.plot(pts, [0 for _ in pts], color=INK2, lw=1, ls=":", label="Alert none")
        ax.set_xlabel("Threshold probability"); ax.set_title(s.capitalize(), loc="left", fontsize=8)
    axes[0].set_ylabel("Net benefit"); axes[1].legend(fontsize=6.5)
    save(fig, "Fig8_decision_curve")


def fig_independence(s8_csv, base_csv):
    """R09-7: per-country-year interval [L, U] with independence marker; paired excess distribution."""
    a = pd.read_csv(base_csv); b = pd.read_csv(s8_csv)
    m = a[a.regimen == "R2"].merge(b[b.regimen == "R2"][["country", "year", "L"]], on=["country", "year"], suffixes=("", "_ind"))
    m["excess"] = (m.L_ind - m.U) * 100
    n = len(m)
    below = m[m.L_ind < m.L - 1e-12]
    print(f"[Fig2] country-years: {n}; independence value below own L: {len(below)}; above own U: {int((m.L_ind > m.U).sum())}; "
          f"inside [L, U]: {int(((m.L_ind >= m.L) & (m.L_ind <= m.U)).sum())}; median excess {m.excess.median():.2f} pp")
    if len(below):
        print(below[["country", "year", "L", "U", "L_ind"]].to_string())
        print("Explanation: independence is a Monte Carlo median of a different quantity (product of marginals) than L, so medians can cross.")
    else:
        print("Explanation: no independence value lies below L for its own country-year (a*b >= Frechet lower bound, and the Monte Carlo "
              "medians keep that order). The apparent points below the band in the old figure came from the filled area interpolating "
              "L and U between neighbouring country-years after sorting by U.")
    m = m.sort_values("U").reset_index(drop=True)
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(7.4, 3.4), gridspec_kw={"width_ratios": [1.7, 1]})
    x = np.arange(n)
    ax.vlines(x, m.L * 100, m.U * 100, color=OI["blue"], lw=0.9, label="Identified interval [L, U]")
    ax.scatter(x, m.L_ind * 100, s=4, color=OI["verm"], zorder=3, label="Independence assumption")
    ax.set_xlabel(f"Country-years (n = {n}), ordered by upper bound U")
    ax.set_ylabel("Coverage (%): 3GC + aminoglycoside,\nall eight pathogens")
    ax.set_xticks([]); ax.legend(fontsize=7, loc="lower right"); ax.set_title("(a) Interval and independence value", loc="left", fontsize=8)
    ax2.hist(m.excess, bins=30, color=OI["sky"], edgecolor="white")
    med = m.excess.median()
    ax2.axvline(med, color=OI["verm"], lw=1.5); ax2.axvline(0, color=INK2, lw=0.8, ls="--")
    ax2.text(med, ax2.get_ylim()[1] * 0.95, f" median {med:.1f}", color=OI["verm"], fontsize=7, va="top")
    ax2.set_xlabel(f"Independence minus U (percentage points)\n3GC + aminoglycoside, all eight pathogens, n = {n}")
    ax2.set_ylabel("Country-years"); ax2.set_title("(b) Paired excess over upper bound", loc="left", fontsize=8)
    fig.tight_layout()
    save(fig, "Fig2_independence_vs_bounds")


def fig_flow(inc, SRC=None):
    cases = pd.read_csv(SRC / "A5_forecast_cases.csv"); ew = pd.read_csv(SRC / "A6_early_warning_cases.csv")
    P = cases[(cases.model == "P") & (cases.regimen == "R1")]
    ni, ne = (P.set == "internal").sum(), (P.set == "external").sum()
    ci, ce = P[P.set == "internal"].country.nunique(), sorted(P[P.set == "external"].country.unique())
    ewi, ewe = (ew.set == "internal").sum(), (ew.set == "external").sum()
    n_all = len(inc); n_inc = int(inc.included.sum()); ex = inc[~inc.included]
    fig, ax = plt.subplots(figsize=(7.4, 5.4)); ax.axis("off"); ax.set_xlim(0, 1); ax.set_ylim(0, 1)

    def box(x, y, t, fs=7, ec=INK2, fc="white", va="center"):
        ax.text(x, y, t, ha="center", va=va, fontsize=fs, bbox=dict(boxstyle="round,pad=0.5", fc=fc, ec=ec), linespacing=1.3)

    def arr(x0, y0, x1, y1):
        ax.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="->", color=INK2))
    box(0.36, 0.93, f"EARS-Net country-years 2012-2025\n(release 2025.AMR.YEARLY.SDW9): n = {n_all}", 7.5)
    box(0.36, 0.72, f"Included country-years: n = {n_inc}\n({inc[inc.included].country.nunique()} countries)", 7.5)
    lines = ["Excluded: n = %d (fewer than 6 of 8 pathogens reported)" % len(ex)] + [
        f"{r.country} {r.year}: {int(r.n_pathogens)} of 8 pathogens, {int(r.total_isolates):,} isolates" for r in ex.itertuples()]
    box(0.82, 0.83, "\n".join(lines), 6.5, fc="#f7f7f7")
    arr(0.36, 0.88, 0.36, 0.77); arr(0.36, 0.83, 0.565, 0.83)
    xs = [0.11, 0.37, 0.63, 0.89]
    tx = [f"Coverage and\nindependence\n(3.1-3.2)\nall {n_inc} included\ncountry-years",
          f"Change over time\n(3.3)\n2012-2014 vs 2023-2025\nincluded country-years",
          f"Rule agreement\n(3.4)\nall {n_inc} included\ncountry-years",
          f"Forecasting and\nearly warning (3.5)\ndevelopment <= 2022\nInternal ({ci} countries): locked\ntest 2023-2025, {ni} forecast\ncases, {ewi} early-warning\ncases\nExternal (6 countries: {', '.join(COUNTRY_NAME[c] for c in ce)}): {ne} forecast cases,\n{ewe} early-warning cases"]
    import textwrap
    tx[3] = ("Forecasting and early warning (3.5)\nDevelopment <= 2022\nInternal, %d countries: locked test\n2023-2025; %d forecast cases,\n%d early-warning cases\n"
             "External, 6 countries:\n%s;\n%d forecast cases,\n%d early-warning cases") % (
        ci, ni, ewi, "\n".join(textwrap.wrap(", ".join(COUNTRY_NAME[c] for c in ce), 30)), ne, ewe)
    for x, t in zip(xs, tx):
        box(x, 0.50, t, 6.5, va="top")
        arr(0.36, 0.66, x, 0.53)
    box(0.50, 0.04, "Isolate-level checks: DRIAMS-B and DRIAMS-C (Switzerland)", 7, fc="#f7f7f7")
    ax.plot([0.5, 0.5], [0.09, 0.115], color=INK2, lw=0.8, ls=":")
    print(f"[Fig1] n_all={n_all} included={n_inc} excluded={[(r.country, int(r.year), int(r.n_pathogens), int(r.total_isolates)) for r in ex.itertuples()]} "
          f"internal cases={ni} ({ci} countries) external cases={ne} ({ce}) early warning={ewi}+{ewe}")
    save(fig, "Fig1_flow")


def main():
    obs = pd.read_csv(SRC / "A1_coverage_country_year.csv")
    fig_flow(pd.read_csv(SRC / "inclusion.csv"), SRC)
    fig_heatmap(obs)
    fig_eu_trend(pd.read_csv(SRC / "A1_eu_median_by_year.csv"))
    kg_path = SRC.parent / "revision1" / "A3_decomposition_R1_corrected.csv"  # R03-1 fix: included country-years only
    fig_change(pd.read_csv(SRC / "A2_change_2012_14_vs_2023_25.csv"), pd.read_csv(kg_path if kg_path.exists() else SRC / "A3_decomposition_R1.csv"))
    sys.path.insert(0, str(ROOT / "src"))
    from amrproj.data import load_tidy
    t = load_tidy(); e = t[(t.pathogen == "ECO") & (t.group == "3GC")]
    e = e.assign(eco3gc=e.R / e.N)[["country", "year", "eco3gc"]]
    R2D = SRC.parent / "release2"
    if R2D.exists():
        fig_agreement(R2D / "A4s_flags_R1s_cov90_ECO10.csv", e)
        S2 = json.loads((R2D / "statistics.json").read_text())
        fig_decision()
        fig_independence(SRC / "S_S8_independence.csv", SRC / "A1_coverage_country_year.csv")
        global OUT
        o = OUT; OUT = OUT / "supplementary"; OUT.mkdir(exist_ok=True)
        fig_agreement(SRC / "A4_flags_primary_R1_cov90_ECO10.csv", e)
        import shutil
        for ext in ("png", "tiff"):
            shutil.move(OUT / f"Fig6_rule_agreement.{ext}", OUT / f"FigS1_rule_agreement_all_pathogen.{ext}")
        OUT = o
    fig_forecast(pd.read_csv(SRC / "A5_forecast_summary.csv"), pd.read_csv(SRC / "A5_forecast_by_horizon.csv"), STATS)
    print("figures written to", OUT)


if __name__ == "__main__":
    main()
