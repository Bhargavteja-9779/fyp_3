import sys
from pathlib import Path
import numpy as np
import pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from amrproj.estimand import _union, coverage_draws, Options, PATHOGENS


def cell(rows):
    return pd.DataFrame(rows, columns=["pathogen", "group", "N", "R", "I", "S"])


def test_frechet_bounds_basic():
    a = np.array([0.3]); b = np.array([0.2])
    lo, hi = _union(None, None, None, a, b)
    assert np.isclose(lo, 0.8) and np.isclose(hi, 1.0)   # joint in [0, 0.2]


def test_frechet_tightened_by_combined():
    a = np.array([0.3]); b = np.array([0.2]); m = np.array([0.15])
    lo, hi = _union(None, None, m, a, b)
    assert np.isclose(lo, 0.8) and np.isclose(hi, 0.85)


def test_frechet_lower_overlap():
    a = np.array([0.7]); b = np.array([0.6])
    lo, hi = _union(None, None, None, a, b)
    assert np.isclose(hi, 1 - 0.3) and np.isclose(lo, 1 - 0.6)


def test_bounds_ordered_and_in_unit_interval():
    rng = np.random.default_rng(1)
    rows = []
    for p in PATHOGENS:
        for g in ["3GC", "AG", "CARB", "MRSA", "PEN", "VAN", "AMP", "COMB"]:
            rows.append([p, g, 100, rng.integers(0, 100), 0, 0])
    c = cell(rows)
    counts = {p: 50 + i for i, p in enumerate(PATHOGENS)}
    res, comp, w = coverage_draws(c, counts, np.random.default_rng(2), nd=500)
    for reg, (L, U) in res.items():
        assert np.all(L <= U + 1e-12), reg
        assert np.all(L >= -1e-12) and np.all(U <= 1 + 1e-12), reg


def test_intrinsic_rules_r1():
    # only P. aeruginosa and enterococci present -> 3GC coverage exactly 0
    rows = [["PAE", "CARB", 50, 5, 0, 45], ["EFA", "VAN", 50, 1, 0, 49], ["EFM", "VAN", 50, 10, 0, 40]]
    res, _, _ = coverage_draws(cell(rows), {"PAE": 50, "EFA": 50, "EFM": 50}, np.random.default_rng(0), nd=200)
    L, U = res["R1"]
    assert np.allclose(L, 0) and np.allclose(U, 0)


def test_monotone_in_resistance():
    base = [["ECO", "3GC", 1000, 100, 0, 900], ["KPN", "3GC", 1000, 300, 0, 700], ["SAU", "MRSA", 1000, 100, 0, 900]]
    worse = [["ECO", "3GC", 1000, 300, 0, 700], ["KPN", "3GC", 1000, 300, 0, 700], ["SAU", "MRSA", 1000, 100, 0, 900]]
    cnt = {"ECO": 1000, "KPN": 1000, "SAU": 1000}
    a, _, _ = coverage_draws(cell(base), cnt, np.random.default_rng(0), nd=2000)
    b, _, _ = coverage_draws(cell(worse), cnt, np.random.default_rng(0), nd=2000)
    assert np.median(b["R1"][0]) < np.median(a["R1"][0])


def test_expected_value_r1():
    rows = [["ECO", "3GC", 10000, 1000, 0, 9000], ["SAU", "MRSA", 10000, 2000, 0, 8000]]
    res, _, _ = coverage_draws(cell(rows), {"ECO": 10000, "SAU": 10000}, np.random.default_rng(0), nd=4000)
    assert abs(np.median(res["R1"][0]) - 0.85) < 0.005


def test_independence_inside_bounds_when_combined_small():
    rows = [["ECO", "3GC", 1000, 150, 0, 850], ["ECO", "AG", 1000, 100, 0, 900], ["ECO", "COMB", 1000, 5, 0, 0]]
    cnt = {"ECO": 1000}
    r, _, _ = coverage_draws(cell(rows), cnt, np.random.default_rng(0), nd=2000)
    ri, _, _ = coverage_draws(cell(rows), cnt, np.random.default_rng(0), nd=2000, opt=Options(independence=True))
    assert np.median(r["R2"][0]) <= np.median(ri["R2"][0]) <= np.median(r["R2"][1])


def test_independence_can_violate_combined_indicator():
    # combined 3GC+FQ+AG resistance 5% implies joint 3GC&AG >= 5%, but independence gives 1.5%
    rows = [["ECO", "3GC", 100000, 15000, 0, 85000], ["ECO", "AG", 100000, 10000, 0, 90000], ["ECO", "COMB", 100000, 5000, 0, 0]]
    cnt = {"ECO": 100000}
    r, _, _ = coverage_draws(cell(rows), cnt, np.random.default_rng(0), nd=2000)
    ri, _, _ = coverage_draws(cell(rows), cnt, np.random.default_rng(0), nd=2000, opt=Options(independence=True))
    assert np.median(ri["R2"][0]) > np.median(r["R2"][1])


def test_spectrum_restriction_r1():
    # E. coli 10% R (weight 1/2), P. aeruginosa intrinsic (weight 1/2): all-pathogen 3GC coverage 0.45,
    # spectrum-restricted coverage (P. aeruginosa outside 3GC spectrum) 0.90
    rows = [["ECO", "3GC", 100000, 10000, 0, 90000], ["PAE", "CARB", 100000, 1000, 0, 99000]]
    cnt = {"ECO": 100000, "PAE": 100000}
    a, _, _ = coverage_draws(cell(rows), cnt, np.random.default_rng(0), nd=2000)
    b, _, _ = coverage_draws(cell(rows), cnt, np.random.default_rng(0), nd=2000, opt=Options(spectrum=True))
    assert abs(np.median(a["R1"][0]) - 0.45) < 0.005 and abs(np.median(b["R1"][0]) - 0.90) < 0.005


def test_s1_mrsa_falls_back_to_R():
    rows = [["SAU", "MRSA", 1000, 100, np.nan, np.nan]]
    r, _, _ = coverage_draws(cell(rows), {"SAU": 1000}, np.random.default_rng(0), nd=2000, opt=Options(i_as_resistant=True))
    assert abs(np.median(r["R1"][0]) - 0.9) < 0.01
