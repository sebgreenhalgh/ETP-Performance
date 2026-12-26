"""All monthly returns are percentages. Differences are percentage points."""
import numpy as np
import pandas as pd
import statsmodels.api as sm

from src.prepare_data import validate

# Boca Juniors
PAIRS = {"ung": "gas", "gld": "gold"}


def performance(levels):
    validate(levels)
    if not levels.index.equals(pd.period_range(levels.index[0], levels.index[-1], freq="M")):
        raise ValueError("Returns require consecutive months")
    returns = levels.pct_change(fill_method=None).iloc[1:] * 100
    growth = levels / levels.iloc[0]
    gaps = pd.DataFrame(index=returns.index)
    cumulative = pd.DataFrame(index=growth.index)
    for fund, ref in PAIRS.items():
        gaps[fund] = returns[fund] - returns[ref]
        cumulative[fund] = growth[fund] - growth[ref]
    return returns, growth, gaps, cumulative


def align(prices, curve):
    returns, growth, gaps, cumulative = performance(prices.drop(columns="date"))
    starts = prices.date.shift().iloc[1:]
    if not curve.index.equals(gaps.index) or not (curve.slope_asof_month == gaps.index - 1).all():
        raise ValueError("Incorrect outcome month")
    if not (curve.signal_date.dt.to_period("M") == curve.slope_asof_month).all():
        raise ValueError("Incorrect observation month")
    if not (curve.signal_date <= starts).all():
        raise ValueError("Late predictor")
    pairs = curve.assign(start=starts, end=prices.date, next_month_gap=gaps.ung)
    pairs["regime"] = np.select([pairs.slope_pp > 0, pairs.slope_pp < 0],
                                ["Contango", "Backwardation"], "Flat")
    return returns, growth, gaps, cumulative, pairs


def fit(train):
    return sm.OLS(train.next_month_gap, sm.add_constant(train.slope_pp),
                  missing="raise").fit(cov_type="HAC", cov_kwds={"maxlags": 3})


def evaluate(pairs):
    train, test = pairs.loc[:"2018-12"], pairs.loc["2019-01":]
    model = fit(train)
    forecast = model.predict(sm.add_constant(test.slope_pp))
    errors = pd.DataFrame({"Slope": test.next_month_gap - forecast,
                           "Training mean": test.next_month_gap - train.next_month_gap.mean(),
                           "Zero": test.next_month_gap})
    mse = errors.pow(2).mean()
    scores = pd.DataFrame({"RMSE_pp": np.sqrt(mse), "R2_vs_mean": 1 - mse / mse["Training mean"]})
    regimes = pairs.groupby("regime").next_month_gap.agg(["size", "mean", "median", "std"])
    return model, scores, regimes
