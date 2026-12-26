"""Daily source files -> dated monthly endpoints and predictive pairs."""
import json
import os
import re
import subprocess
from datetime import datetime, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw"
URLS = {
    "gold.xlsx": "https://api.spdrgoldshares.com/api/v1/historical-archive?product=gld&exchange=NYSE&lang=en",
    "ung": "https://query1.finance.yahoo.com/v8/finance/chart/UNG?period1=1196467200&period2=1714521600&interval=1d&events=div%2Csplits",
    "gld": "https://query1.finance.yahoo.com/v8/finance/chart/GLD?period1=1196467200&period2=1714521600&interval=1d&events=div%2Csplits",
    "gas.html": "https://www.eia.gov/dnav/ng/hist/rngwhhdd.htm",
    "f1.html": "https://www.eia.gov/dnav/ng/hist/rngc1d.htm",
    "f2.html": "https://www.eia.gov/dnav/ng/hist/rngc2d.htm",
}


def download():
    RAW.mkdir(parents=True, exist_ok=True)
    for name, url in URLS.items():
        path = RAW / name
        if not path.exists():
            temp = path.with_suffix(".part")
            subprocess.run(["curl.exe" if os.name == "nt" else "curl",
                            "-fLsS", "--retry", "2", "--max-time", "90",
                            url, "-o", str(temp)], check=True)
            temp.replace(path)


def eia(path):
    """EIA weekly HTML rows contain Monday's date then five weekday cells."""
    rows = re.findall(r"<td class='B([63])'>(.*?)</td>", path.read_text(), re.S)
    values = {}
    for kind, cell in rows:
        if kind == "6":
            monday = cell.replace("&nbsp;", "").split(" to ")[0]
            date = pd.Timestamp(datetime.strptime(monday, "%Y %b-%d"))
            if date.weekday() != 0:
                raise ValueError(f"Unexpected week in {path}: {monday}")
        else:
            if cell.strip() not in {"", "NA", "-", "--", "W"}:
                if date in values:
                    raise ValueError(f"Duplicate {date}")
                values[date] = float(cell)
            date += timedelta(days=1)
    return pd.Series(values, dtype=float)


def fund(path):
    result = json.loads(path.read_bytes())["chart"]["result"][0]
    if result["meta"]["symbol"].lower() != path.name:
        raise ValueError("Ticker mismatch")
    dates = pd.to_datetime(result["timestamp"], unit="s", utc=True)
    days = dates.tz_convert("America/New_York").normalize().tz_localize(None)
    return pd.Series(result["indicators"]["adjclose"][0]["adjclose"], index=days)


def bullion(path):
    frame = pd.read_excel(path, sheet_name="US GLD Historical Archive", usecols=[0, 2, 3])
    frame.index = pd.to_datetime(frame.pop("Date"), format="%d-%b-%Y")
    ounces, nav = frame.apply(pd.to_numeric, errors="coerce").to_numpy().T
    return pd.Series(nav / ounces, index=frame.index)


def validate(frame):
    if not frame.index.is_unique or not frame.index.is_monotonic_increasing:
        raise ValueError("Repeated or unordered dates")
    if not np.isfinite(frame).all().all() or (frame <= 0).any().any():
        raise ValueError("Missing or nonpositive prices")


def endpoints(daily, lag):
    complete = daily.dropna()
    target = complete.index + pd.Timedelta(days=lag)
    eligible = complete.loc[target.month == complete.index.month]
    chosen = eligible.groupby(eligible.index.to_period("M")).tail(1).copy()
    chosen.insert(0, "date", chosen.index)
    chosen.index = chosen.index.to_period("M")
    if not chosen.index.equals(pd.period_range(daily.index.min(), daily.index.max(), freq="M")):
        raise ValueError("Missing monthly endpoint")
    age = (chosen.index.to_timestamp("M") - chosen.date).dt.days
    if not age.between(lag, lag + 7).all():
        raise ValueError("Stale or future endpoint")
    return chosen


def load():
    download()
    series = {"ung": fund(RAW/"ung"), "gld": fund(RAW/"gld"),
              "gold": bullion(RAW/"gold.xlsx")}
    for key in ["gas", "f1", "f2"]:
        series[key] = eia(RAW / f"{key}.html")
    for values in series.values():
        validate(values.dropna())
    combined = pd.DataFrame(series).loc["2007-12":"2024-03"]
    audit = pd.DataFrame({
        "first": [s.first_valid_index() for s in series.values()],
        "last": [s.last_valid_index() for s in series.values()],
        "window_N": combined.count(),
        "missing_on_union": combined.isna().sum(),
    })
    futures = combined[["f1", "f2"]].dropna()
    validate(futures)
    # Rank changes can move prices even on days with little change in gas demand.
    # Keep large moves for inspection. They are not a reason to trim the sample.
    moves = futures.pct_change(fill_method=None) * 100
    switches = futures.index.to_series().groupby(futures.index.to_period("M")).tail(3)
    audit["moves_ge_10pct"] = moves.abs().ge(10).sum()
    audit["late_month_moves_ge_10pct"] = moves.loc[switches].abs().ge(10).sum()
    prices = endpoints(combined[["ung", "gas", "gld", "gold"]], 0)
    curve = endpoints(combined[["f1", "f2"]], 14).iloc[:-1]
    curve = curve.rename(columns={"date": "signal_date"})
    validate(curve[["f1", "f2"]])
    if (curve.signal_date.dt.day > 17).any():
        raise ValueError("Check expiry before inferring delivery months")
    curve["slope_pp"] = 100 * (curve.f2 / curve.f1 - 1)
    curve["slope_asof_month"] = curve.index
    curve["F1_delivery"] = curve.index + 1
    curve["F2_delivery"] = curve.index + 2
    curve.index = curve.index + 1
    return prices, curve, audit


def contract_log(curve):
    """Return a local provenance table with separate observation and release assumptions."""
    quotes = curve[["signal_date", "f1", "f2", "F1_delivery", "F2_delivery"]].copy()
    quotes["source_f1"] = URLS["f1.html"]
    quotes["source_f2"] = URLS["f2.html"]
    quotes["close_ET"] = "14:30"
    quotes["publication"] = "Weekly EIA archive, original release time unverified"
    quotes["calendar_days_to_month_end"] = (
        curve.slope_asof_month.dt.to_timestamp("M") - curve.signal_date
    ).dt.days
    return quotes.set_index("signal_date")


if __name__ == "__main__":
    prices, curve, audit = load()
    print(audit, curve.tail(2), sep="\n")
