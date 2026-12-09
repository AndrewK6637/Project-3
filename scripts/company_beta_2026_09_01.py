"""Reproduce NVDA's pre-September-2026 company-specific market beta.

Public Yahoo Finance daily adjusted closes; complete Friday-ending weeks only.
This script is research evidence, not a change to the frozen valuation inputs.
"""

from __future__ import annotations

import datetime as dt
import json
import math
import statistics
import urllib.parse
import urllib.request
from collections import defaultdict
from pathlib import Path

AS_OF = dt.date(2026, 9, 1)
LAST_COMPLETE_WEEK = dt.date(2026, 8, 28)
START = dt.date(2021, 8, 1)
OUT = Path(__file__).resolve().parents[1] / "outputs" / "company-beta-2026-09-01.json"


def fetch(symbol: str):
    params = urllib.parse.urlencode({
        "period1": int(dt.datetime.combine(START, dt.time(), dt.timezone.utc).timestamp()),
        "period2": int(dt.datetime.combine(AS_OF + dt.timedelta(days=1), dt.time(), dt.timezone.utc).timestamp()),
        "interval": "1d", "events": "history", "includeAdjustedClose": "true",
    })
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{urllib.parse.quote(symbol)}?{params}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 FIN439 research"})
    with urllib.request.urlopen(req, timeout=30) as response:
        result = json.load(response)["chart"]["result"][0]
    dates = [dt.datetime.fromtimestamp(t, dt.timezone.utc).date() for t in result["timestamp"]]
    prices = result["indicators"]["adjclose"][0]["adjclose"]
    daily = {day: price for day, price in zip(dates, prices) if price and day <= AS_OF}
    return daily, url


def weekly(daily):
    weeks = defaultdict(list)
    for day, price in daily.items():
        friday = day + dt.timedelta(days=4 - day.weekday())
        if friday <= LAST_COMPLETE_WEEK:
            weeks[friday].append((day, price))
    return {friday: max(items)[1] for friday, items in weeks.items()}


def regression(x, y):
    n = len(x)
    mx, my = statistics.mean(x), statistics.mean(y)
    sxx = sum((v - mx) ** 2 for v in x)
    syy = sum((v - my) ** 2 for v in y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    beta = sxy / sxx
    alpha = my - beta * mx
    residual = [b - alpha - beta * a for a, b in zip(x, y)]
    se = math.sqrt(sum(e * e for e in residual) / (n - 2) / sxx)
    return {"observations": n, "beta": beta, "weekly_alpha": alpha,
            "r_squared": sxy * sxy / (sxx * syy), "standard_error": se,
            "approx_95pct_ci": [beta - 1.96 * se, beta + 1.96 * se],
            "market_weekly_mean": mx, "nvda_weekly_mean": my}


def main():
    nvda, nvda_url = fetch("NVDA")
    spy, spy_url = fetch("SPY")
    nweek, mweek = weekly(nvda), weekly(spy)
    dates = sorted(nweek.keys() & mweek.keys())
    rows = []
    for before, after in zip(dates, dates[1:]):
        rows.append({"week_ending": after.isoformat(), "nvda_return": nweek[after] / nweek[before] - 1,
                     "spy_return": mweek[after] / mweek[before] - 1})
    estimates = {}
    for years in (2, 3, 5):
        start = LAST_COMPLETE_WEEK.replace(year=LAST_COMPLETE_WEEK.year - years)
        selected = [r for r in rows if dt.date.fromisoformat(r["week_ending"]) > start]
        estimates[f"{years}y_weekly"] = regression([r["spy_return"] for r in selected],
                                                     [r["nvda_return"] for r in selected])
        estimates[f"{years}y_weekly"]["first_week"] = selected[0]["week_ending"]
        estimates[f"{years}y_weekly"]["last_week"] = selected[-1]["week_ending"]
    result = {"as_of": AS_OF.isoformat(), "last_complete_week": LAST_COMPLETE_WEEK.isoformat(),
              "retrieved_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
              "source_urls": {"NVDA": nvda_url, "SPY": spy_url},
              "method": "OLS: beta = sum((SPY return - mean SPY)*(NVDA return - mean NVDA))/sum((SPY return - mean SPY)^2); Friday-ending adjusted-close simple returns",
              "estimates": estimates,
              "public_output_note": "Aggregate regression statistics only; do not publish paired market-return observations"}
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(OUT), "estimates": estimates}, indent=2))


if __name__ == "__main__":
    main()
