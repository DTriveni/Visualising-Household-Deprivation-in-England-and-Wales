"""Check that the published result files support the figures in the README.

Run from the repository root with:  pytest
"""

from pathlib import Path

import numpy as np
import pandas as pd
import pytest

DATA = Path(__file__).resolve().parents[1] / "Data Files"


@pytest.fixture(scope="module")
def main():
    """One row per local authority and Census year."""
    return pd.read_excel(DATA / "Main.xlsx")


@pytest.fixture(scope="module")
def predictions():
    """Leave-one-out predictions for 2021, one row per local authority."""
    return pd.read_excel(DATA / "ML Predictions.xlsx")


def test_coverage_is_complete(main):
    assert main.groupby("year")["LA"].nunique().to_dict() == {2011: 175, 2021: 175}
    assert len(main) == 350
    assert main.notna().all().all()


def test_deprivation_levels_sum_to_100_percent(main):
    levels = ["Not Deprived %"] + [
        f"Deprived {n} Dimension{'s' if n > 1 else ''} %" for n in range(1, 5)
    ]
    assert main[levels].sum(axis=1).between(99.9, 100.1).all()


def test_average_deprivation_fell(main):
    unweighted = main.groupby("year")["Deprivation Score"].mean()
    assert unweighted[2011] == pytest.approx(58.7, abs=0.05)
    assert unweighted[2021] == pytest.approx(52.4, abs=0.05)

    national = main.groupby("year")["National Rate %"].first()
    assert national[2011] == pytest.approx(57.7, abs=0.05)
    assert national[2021] == pytest.approx(51.7, abs=0.05)


def test_every_authority_improved(main):
    rates = main.pivot(index="LA", columns="year", values="Deprivation Score")
    assert (rates[2021] < rates[2011]).all()


def test_regression_performance(predictions):
    actual = predictions["dep_score_2021"]
    error = actual - predictions["bayes_predicted"]
    r2 = 1 - (error**2).sum() / ((actual - actual.mean()) ** 2).sum()
    assert r2 == pytest.approx(0.928, abs=0.001)
    assert error.abs().mean() == pytest.approx(1.011, abs=0.001)
    assert np.sqrt((error**2).mean()) == pytest.approx(1.308, abs=0.001)


def test_nine_authorities_fall_outside_the_interval(predictions):
    outside = predictions[predictions["outside_ci"]]
    assert len(outside) == 9
    assert (outside["bayes_residual"] > 0).sum() == 1
    assert 1 - len(outside) / len(predictions) == pytest.approx(0.949, abs=0.001)
