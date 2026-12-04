"""Syndromic coverage estimand with partial identification (PREREGISTRATION section 6).

All functions work on Monte Carlo draws: arrays of shape (n_draws,).
Interval convention: (lo, hi) arrays with lo <= hi.
"""
from dataclasses import dataclass, field
import numpy as np
import pandas as pd

PATHOGENS = ["ECO", "KPN", "PAE", "ACI", "SAU", "SPN", "EFA", "EFM"]
REGIMENS = ["R1", "R2", "R3", "R4", "R5", "R6"]
# D2 (exploratory, post hoc; PREREGISTRATION Deviations): intended spectrum of each regimen
_GN6 = {"ECO", "KPN", "PAE", "ACI", "SAU", "SPN"}
SPECTRUM = {"R1": {"ECO", "KPN", "SAU", "SPN"}, "R2": _GN6, "R3": _GN6,
            "R4": {"ECO", "KPN", "SAU", "SPN", "EFA", "EFM"}, "R5": set(PATHOGENS),
            "R6": set(PATHOGENS)}  # R6 not restricted (not part of D2)


@dataclass
class Options:
    i_as_resistant: bool = False      # S1
    aci_3gc_unknown: bool = False     # S2
    efa_carb_if_amp_s: bool = False   # S3
    sau_van: float = 1.0              # S4 (0.99)
    independence: bool = False        # S8 reference: P(both R) = a*b (point)
    fixed_weights: dict = field(default=None)  # S5: pathogen -> mean count, overrides weights
    spectrum: bool = False            # D2 (exploratory): renormalise weights over the regimen's spectrum
    i_as_r_cells: tuple = ()          # review (R05-6): count I as resistant only for these (pathogen, group) cells


def _beta(rng, r, n, nd):
    return rng.beta(r + 0.5, n - r + 0.5, size=nd)


def resistance_draws(cell: pd.DataFrame, rng, nd: int, opt: Options) -> dict:
    """cell: rows for one country-year with columns pathogen, group, N, R, I, S.
    Returns {(pathogen, group): draws of resistant proportion} for available cells."""
    out = {}
    for row in cell.itertuples(index=False):
        n = float(row.N)
        if n <= 0:
            continue
        if (opt.i_as_resistant and row.group != "COMB") or (row.pathogen, row.group) in opt.i_as_r_cells:
            if pd.isna(row.S):
                r = float(row.R)  # D1: groups without I/S reporting (MRSA, HLG) keep R
            else:
                r = n - float(row.S)
        else:
            r = float(row.R)
        if pd.isna(r):
            continue
        out[(row.pathogen, row.group)] = _beta(rng, min(max(r, 0.0), n), n, nd)
    return out


def _union(sa, sb, joint_r_lo=None, a=None, b=None, opt=None):
    """Coverage by A or B. sa, sb: (lo, hi) susceptible intervals. If a,b (resistance draws) are
    given, use Frechet bounds on P(R_A and R_B), tightened by joint_r_lo (combined-resistance draw)."""
    if a is not None and b is not None:
        if opt is not None and opt.independence:
            q = 1 - a * b
            return q, q
        j_hi = np.minimum(a, b)
        j_lo = np.maximum(0.0, a + b - 1.0)
        if joint_r_lo is not None:
            j_lo = np.maximum(j_lo, joint_r_lo)
        j_lo = np.minimum(j_lo, j_hi)
        return 1 - j_hi, 1 - j_lo
    lo = np.maximum(sa[0], sb[0])
    hi = np.minimum(1.0, sa[1] + sb[1])
    return lo, hi


def pathogen_q(p: str, reg: str, rd: dict, nd: int, opt: Options):
    one, zero = np.ones(nd), np.zeros(nd)
    UNK = (zero, one)

    def s(g):  # susceptible interval for single agent g
        r = rd.get((p, g))
        return (1 - r, 1 - r) if r is not None else UNK

    def r_(g):
        return rd.get((p, g))

    # single-agent coverage per pathogen
    def cov(agent):
        if agent == "3GC":
            if p in ("ECO", "KPN"):
                return s("3GC")
            if p in ("PAE", "EFA", "EFM"):
                return (zero, zero)
            if p == "ACI":
                return UNK if opt.aci_3gc_unknown else (zero, zero)
            if p == "SAU":
                return s("MRSA")
            if p == "SPN":
                lo = s("PEN")[0]
                return (lo, one)
        if agent == "CARB":
            if p in ("ECO", "KPN", "PAE", "ACI"):
                return s("CARB")
            if p == "SAU":
                return s("MRSA")
            if p == "SPN":
                return (s("PEN")[0], one)
            if p == "EFA" and opt.efa_carb_if_amp_s:
                return s("AMP")
            return (zero, zero)
        if agent == "AG":
            if p in ("ECO", "KPN", "PAE", "ACI"):
                return s("AG")
            return (zero, zero)
        if agent == "VAN":
            if p == "SAU":
                return (one * opt.sau_van, one * opt.sau_van)
            if p == "SPN":
                return (one, one)
            if p in ("EFA", "EFM"):
                return s("VAN")
            return (zero, zero)
        if agent == "AMP":
            if p in ("ECO", "EFA", "EFM"):
                return s("AMP")
            if p == "SPN":
                return (s("PEN")[0], one)
            return (zero, zero)
        raise ValueError(agent)

    def combo(A, B):
        ca, cb = cov(A), cov(B)
        # if one agent gives zero coverage for this pathogen, coverage = the other
        if np.all(ca[1] == 0):
            return cb
        if np.all(cb[1] == 0):
            return ca
        # both active and both point-identified from resistance draws -> Frechet
        ga = {"3GC": "3GC", "AG": "AG", "CARB": "CARB", "AMP": "AMP"}.get(A)
        gb = {"3GC": "3GC", "AG": "AG", "CARB": "CARB", "AMP": "AMP", "VAN": "VAN"}.get(B)
        a, b = r_(ga) if ga else None, r_(gb) if gb else None
        point_a = np.all(ca[0] == ca[1]); point_b = np.all(cb[0] == cb[1])
        if a is not None and b is not None and point_a and point_b and p in ("ECO", "KPN", "PAE", "ACI"):
            m = rd.get((p, "COMB")) if (p in ("ECO", "KPN") and {A, B} == {"3GC", "AG"}) else None
            return _union(ca, cb, m, a, b, opt)
        return _union(ca, cb)

    if reg == "R1":
        return cov("3GC")
    if reg == "R2":
        return combo("3GC", "AG")
    if reg == "R3":
        return cov("CARB")
    if reg == "R4":
        return combo("3GC", "VAN")
    if reg == "R5":
        return combo("CARB", "VAN")
    if reg == "R6":
        ca, cb = cov("AMP"), cov("AG")
        if p == "ECO" and rd.get(("ECO", "AMP")) is not None and rd.get(("ECO", "AG")) is not None:
            return _union(ca, cb, None, rd[("ECO", "AMP")], rd[("ECO", "AG")], opt)
        return _union(ca, cb) if not (np.all(ca[1] == 0) or np.all(cb[1] == 0)) else (cb if np.all(ca[1] == 0) else ca)
    raise ValueError(reg)


def weight_draws(counts: dict, rng, nd: int):
    """Dirichlet(n_k + 0.5) over pathogens with n_k > 0; zero weight otherwise."""
    present = [k for k in PATHOGENS if counts.get(k, 0) > 0]
    alpha = np.array([counts[k] + 0.5 for k in present])
    w = rng.dirichlet(alpha, size=nd)
    out = {k: np.zeros(nd) for k in PATHOGENS}
    for i, k in enumerate(present):
        out[k] = w[:, i]
    return out


def coverage_from_components(rd: dict, w: dict, present: list, nd: int, opt: Options = None,
                             regimens=REGIMENS):
    """rd: {(pathogen, group): resistance draws}; w: {pathogen: weight draws}; present: pathogens with
    weight > 0. Returns {regimen: (L, U)} and per-pathogen intervals."""
    opt = opt or Options()
    res, comp = {}, {}
    for reg in regimens:
        L, U = np.zeros(nd), np.zeros(nd)
        use = [p for p in present if (not opt.spectrum) or p in SPECTRUM[reg]]
        tot = sum(w[p] for p in use) if opt.spectrum else 1.0
        for p in use:
            lo, hi = pathogen_q(p, reg, rd, nd, opt)
            L += w[p] * lo / tot; U += w[p] * hi / tot
            comp[(reg, p)] = (lo, hi)
        res[reg] = (L, U)
    return res, comp


def coverage_draws(cell: pd.DataFrame, counts: dict, rng, nd: int = 4000, opt: Options = None,
                   regimens=REGIMENS):
    """Returns {regimen: (L_draws, U_draws)}, per-pathogen q intervals and weight draws."""
    opt = opt or Options()
    rd = resistance_draws(cell, rng, nd, opt)
    cnt = opt.fixed_weights if opt.fixed_weights is not None else counts
    w = weight_draws(cnt, rng, nd)
    present = [p for p in PATHOGENS if (cnt.get(p, 0) > 0)]
    res, comp = coverage_from_components(rd, w, present, nd, opt, regimens)
    return res, comp, w
