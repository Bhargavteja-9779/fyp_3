import sys
from pathlib import Path
import numpy as np
import pandas as pd
import pytest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from amrproj.forecast import ComponentForecaster, PConfig, crps_samples, stable_id

RAW = ROOT / "data" / "raw" / "earsnet_2080.csv"


def synth_panel(countries=("AA", "BB", "CC", "DD"), years=range(2005, 2023), seed=0):
    rng = np.random.default_rng(seed)
    comps = ["ECO|3GC", "ECO|AG", "ECO|CARB", "ECO|COMB", "KPN|3GC", "KPN|AG", "KPN|CARB", "KPN|COMB",
             "PAE|AG", "PAE|CARB", "ACI|AG", "ACI|CARB", "SAU|MRSA", "SPN|PEN", "EFA|VAN", "EFM|VAN"]
    rows = []
    for c in countries:
        for y in years:
            for comp in comps:
                n = 500.0; rows.append((c, y, comp, n, float(rng.binomial(500, 0.1))))
            for k, n in zip(["ECO", "KPN", "PAE", "ACI", "SAU", "SPN", "EFA", "EFM"], [3000, 800, 400, 100, 1500, 300, 400, 300]):
                rows.append((c, y, f"W:{k}", float(n), np.nan))
    return pd.DataFrame(rows, columns=["country", "year", "comp", "N", "R"])


def test_crps_point_mass():
    assert abs(crps_samples(np.full(100, 0.5), 0.7) - 0.2) < 1e-9


def test_crps_matches_normal_closed_form():
    from scipy.stats import norm
    x = np.random.default_rng(0).normal(0, 1, 200000)
    y = 0.3
    exact = 1 * (y * (2 * norm.cdf(y) - 1) + 2 * norm.pdf(y) - 1 / np.sqrt(np.pi))
    assert abs(crps_samples(x, y) - exact) < 0.01


def test_stable_id_deterministic():
    assert stable_id("AT") == stable_id("AT") and stable_id("AT") != stable_id("TA")


def test_P_ignores_future_data():
    panel = synth_panel()
    f1 = ComponentForecaster(PConfig(), 500, 0).fit(panel, ["AA", "BB", "CC", "DD"], 2018)
    a = f1.predict(panel, "AA", 2018, 2, ("R1", "R2"))
    future = panel.copy()
    m = future.year > 2018
    future.loc[m & ~future.comp.str.startswith("W:"), "R"] = 400.0   # corrupt post-origin data
    future.loc[m & future.comp.str.startswith("W:"), "N"] *= 7
    f2 = ComponentForecaster(PConfig(), 500, 0).fit(future, ["AA", "BB", "CC", "DD"], 2018)
    b = f2.predict(future, "AA", 2018, 2, ("R1", "R2"))
    for r in a:
        assert np.allclose(a[r], b[r])


def test_P_deterministic():
    panel = synth_panel()
    f = ComponentForecaster(PConfig(), 300, 0).fit(panel, ["AA", "BB", "CC", "DD"], 2019)
    assert np.allclose(f.predict(panel, "BB", 2019, 1)["R1"], f.predict(panel, "BB", 2019, 1)["R1"])


@pytest.mark.skipif(not RAW.exists(), reason="raw data not downloaded")
def test_splits_disjoint_and_complete():
    ext = (ROOT / "data/splits/external_countries.txt").read_text().split()
    internal = (ROOT / "data/splits/internal_countries.txt").read_text().split()
    assert len(ext) == 6 and not set(ext) & set(internal)


@pytest.mark.skipif(not RAW.exists(), reason="raw data not downloaded")
def test_loader_no_duplicates():
    from amrproj.data import load_tidy
    t = load_tidy()
    assert not t.duplicated(["country", "year", "pathogen", "group"]).any()
    assert (t.R <= t.N).all()
