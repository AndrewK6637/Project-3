"""Separate, provisional December 4 DCF. Does not alter the September capstone baseline.

USD millions except shares (millions) and USD/share. Inputs are explicitly sourced or
analyst assumptions in docs/provisional-valuation-2026-12-04.md.
"""
from __future__ import annotations

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AS_OF = date(2026, 12, 4)
FY_END = date(2027, 1, 31)
Q4_START = date(2026, 10, 25)
REMAINING = (FY_END - AS_OF).days / (FY_END - Q4_START).days
FIRST_TIME = (FY_END - AS_OF).days / 365
NINE_MONTH_REVENUE = 293_681
Q3_REVENUE = 115_844
Q3_BALANCE = {
    "cash": 29_089, "debt_securities": 24_423,
    "public_equity": 44_219 + 4_669,
    "nonmarketable_securities": 65_528, "debt": 32_371,
    "ar": 81_033, "inventory": 39_724, "prepaid": 3_506,
    "ap": 21_074, "accrued": 33_287,
}
SHARES = 24_186  # Q3 weighted-average diluted shares; proxy, not period-end outstanding.
TAX = 0.17  # Management FY27 guidance: 16%-18% excluding discrete items.
RISK_FREE = .0508  # U.S. Treasury 10-year par yield, December 3, 2026.
REFERENCE_PRICE = 138.81  # December 4 close, for capital weighting/comparison only.
BASIC_SHARES = 24_106  # Q3 weighted-average basic shares; capital-weight proxy.
DEBT_WEIGHT = Q3_BALANCE["debt"] / (REFERENCE_PRICE * BASIC_SHARES + Q3_BALANCE["debt"])
BASE_WACC = (RISK_FREE + 1.8 * .05) * (1 - DEBT_WEIGHT) + (RISK_FREE + .01) * (1 - TAX) * DEBT_WEIGHT

CASES = {
    "low": {"q4_revenue": 126_100, "q4_gross_margin": .71,
            "growth": [.15, .10, .07, .05, .03],
            "ebit_margin": [.60, .58, .55, .53, .50],
            "wacc_add": .02, "terminal_growth": .025, "nwc_sales": .20},
    "base": {"q4_revenue": 130_000, "q4_gross_margin": .715,
             "growth": [.30, .20, .12, .08, .05],
             "ebit_margin": [.63, .62, .60, .58, .56],
             "wacc_add": 0, "terminal_growth": .03, "nwc_sales": .165},
    "high": {"q4_revenue": 133_900, "q4_gross_margin": .72,
             "growth": [.40, .25, .15, .10, .06],
             "ebit_margin": [.65, .64, .62, .60, .58],
             "wacc_add": -.01, "terminal_growth": .03, "nwc_sales": .12},
}

# Student-requested non-graded research stress (2026-12-06): reduce every
# post-guidance base growth assumption, including terminal growth, BY 70%.
# No empirical causal estimate links the investigation to this magnitude.
CASES["governance_growth_stress"] = {
    **CASES["base"],
    "growth": [rate * .30 for rate in CASES["base"]["growth"]],
    "terminal_growth": CASES["base"]["terminal_growth"] * .30,
}

# Student-adopted provisional December research path, 2026-12-06.
# This is an analyst judgment, not management guidance or an empirical
# estimate of the investigation's effect. Preserve the earlier base for audit.
CASES["student_adopted_provisional"] = {
    **CASES["base"],
    "growth": [.50, .25, .15, .10, .05],
}

# Student-selected rounded company-specific beta, December 6. Keep the earlier
# beta-1.8 growth case for a clean before/after comparison.
CASES["student_adopted_provisional_beta2"] = {
    **CASES["student_adopted_provisional"],
    "beta_override": 2.0,
}


def calculate(name: str) -> dict:
    s = CASES[name]
    beta = s.get("beta_override", 1.8)
    wacc = ((RISK_FREE + beta * .05) * (1 - DEBT_WEIGHT)
            + (RISK_FREE + .01) * (1 - TAX) * DEBT_WEIGHT
            + s["wacc_add"])
    assert wacc > s["terminal_growth"] >= 0
    # Q3 filing amounts are not a December balance sheet. Carry forward as a proxy.
    b = Q3_BALANCE
    bridge = (b["cash"] - 15_000 + b["debt_securities"]
              + b["public_equity"] * .85
              + b["nonmarketable_securities"] * .65
              - b["debt"] - 11_794)
    q4_rev = s["q4_revenue"]
    q4_ebit = q4_rev * s["q4_gross_margin"] - 11_000
    # D&A and capex ratios approximate Q3 filing: 1,254 / 115,844 and
    # 4,422 / 115,844. Working-capital intensity is scenario judgment.
    da_ratio = 1_254 / Q3_REVENUE
    capex_ratio = 4_422 / Q3_REVENUE
    q4_nwc = s["nwc_sales"] * (q4_rev - Q3_REVENUE)
    q4_fcff = q4_ebit * (1 - TAX) + q4_rev * (da_ratio - capex_ratio) - q4_nwc
    q4_remaining = q4_fcff * REMAINING
    rows = [{"period": "remaining Q4 FY27", "revenue": q4_rev,
             "ebit": q4_ebit, "fcff": q4_remaining,
             "time_years": FIRST_TIME,
             "pv": q4_remaining / (1 + wacc) ** FIRST_TIME}]
    annual_revenue = NINE_MONTH_REVENUE + q4_rev
    prev_revenue = annual_revenue
    for i, (growth, margin) in enumerate(zip(s["growth"], s["ebit_margin"]), start=1):
        annual_revenue *= 1 + growth
        ebit = annual_revenue * margin
        nwc_investment = s["nwc_sales"] * (annual_revenue - prev_revenue)
        fcff = ebit * (1 - TAX) + annual_revenue * (da_ratio - capex_ratio) - nwc_investment
        t = FIRST_TIME + i
        rows.append({"period": f"FY{2027+i}", "revenue": annual_revenue,
                     "ebit": ebit, "fcff": fcff, "time_years": t,
                     "pv": fcff / (1 + wacc) ** t})
        prev_revenue = annual_revenue
    # Terminal FCFF uses the inherited 30% terminal ROIC as an explicit,
    # unverified assumption; reinvestment = NOPAT * g / ROIC.
    terminal_nopat = rows[-1]["ebit"] * (1 + s["terminal_growth"]) * (1 - TAX)
    terminal_fcff = terminal_nopat * (1 - s["terminal_growth"] / .30)
    terminal_pv = (terminal_fcff / (wacc - s["terminal_growth"])) / (1 + wacc) ** rows[-1]["time_years"]
    explicit_pv = sum(row["pv"] for row in rows)
    per_share = (explicit_pv + terminal_pv + bridge) / SHARES
    return {"case": name, "as_of": AS_OF.isoformat(), "units": "USD millions except USD/share",
            "first_interval_fraction": REMAINING, "q4_full_fcff": q4_fcff,
            "fiscal_2027_revenue": NINE_MONTH_REVENUE + q4_rev,
            "wacc": wacc, "beta": beta, "terminal_growth": s["terminal_growth"],
            "nwc_sales": s["nwc_sales"], "rows": rows,
            "explicit_pv": explicit_pv, "terminal_pv": terminal_pv,
            "bridge": bridge, "diluted_shares_proxy": SHARES,
            "per_share": per_share, "terminal_pv_fraction": terminal_pv / (explicit_pv + terminal_pv)}


if __name__ == "__main__":
    result = {name: calculate(name) for name in CASES}
    target = ROOT / "outputs/provisional-valuation-2026-12-04.json"
    target.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print({name: round(row["per_share"], 2) for name, row in result.items()})
