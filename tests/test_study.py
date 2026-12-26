import numpy as np
import pandas as pd
import pytest

from src.performance import align, fit, performance
from src.prepare_data import endpoints, validate


def fixture():
    index = pd.period_range("2018-12", periods=3, freq="M")
    return pd.DataFrame({"ung": [100, 110, 99], "gas": [10, 10, 10],
                         "gld": [50, 50, 50], "gold": [5, 5, 5]}, index=index)


def test_simple_and_compound():
    returns, wealth, gaps, cumulative = performance(fixture())
    np.testing.assert_allclose(returns.ung, [10, -10])
    assert gaps.ung.sum() == pytest.approx(0)
    assert wealth.ung.iloc[-1] == pytest.approx(.99)
    assert cumulative.ung.iloc[-1] == pytest.approx(-.01)
    assert (gaps.gld == 0).all()


def test_bad_levels():
    prices = fixture()
    for bad in [prices.iloc[[0, 0]], prices.iloc[::-1], prices.iloc[[0, 2]],
                prices.assign(ung=np.nan), prices.assign(gas=0)]:
        with pytest.raises(ValueError):
            performance(bad)


def test_common_date_and_lag():
    dates = pd.to_datetime(["2018-12-17", "2018-12-31", "2019-01-16", "2019-01-31"])
    daily = pd.DataFrame({"a": [1, 2, 3, 4], "b": [1, 2, 3, 4]}, index=dates)
    assert endpoints(daily, 14).a.tolist() == [1, 3]
    daily.iloc[1, 1] = np.nan
    with pytest.raises(ValueError):
        endpoints(daily, 0)


def test_timing_and_sign():
    prices = fixture()
    prices["date"] = prices.index.to_timestamp("M")
    curve = pd.DataFrame({"signal_date": pd.to_datetime(["2018-12-17", "2019-01-16"]),
                          "slope_pp": [2, -1], "slope_asof_month": prices.index[:-1]},
                         index=prices.index[1:])
    pairs = align(prices, curve)[-1]
    assert pairs.regime.tolist() == ["Contango", "Backwardation"]
    assert pairs.next_month_gap.iloc[0] == pytest.approx(10)
    with pytest.raises(ValueError):
        align(prices, curve.assign(signal_date=prices.date.iloc[-1]))
    with pytest.raises(ValueError):
        align(prices, curve.assign(slope_asof_month=curve.index))


def test_known_beta():
    x = np.arange(-4, 5)
    model = fit(pd.DataFrame({"slope_pp": x, "next_month_gap": 3 - 2*x}))
    np.testing.assert_allclose(model.params, [3, -2])


def test_source_alignment():
    from src.prepare_data import contract_log, load
    prices, curve, _ = load()
    log = contract_log(curve)
    assert log.index.is_unique and log.index.is_monotonic_increasing
    assert log.calendar_days_to_month_end.between(14, 21).all()
    assert (log.F1_delivery == log.index.to_period("M") + 1).all()
    assert (log.F2_delivery == log.index.to_period("M") + 2).all()
    validate(prices.drop(columns="date"))
    pairs = align(prices, curve)[-1]
    assert len(pairs) == 195
    np.testing.assert_allclose(pairs.slope_pp, 100*(pairs.f2-pairs.f1)/pairs.f1)
    assert pairs.iloc[-1].signal_date == pd.Timestamp("2024-02-15")
    assert pairs.iloc[-1].f1 == 1.581
    assert pairs.iloc[-1].f2 == 1.647
    assert (pairs.start < pairs.end).all()
