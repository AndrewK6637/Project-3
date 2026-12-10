# Video 2 — How the integrated app reaches its answer

**Maximum 10:00. Aim for 6–8 minutes.** This is a rehearsal guide, not a transcript. Keep your face on camera. Speak naturally; the short cues below are enough.

## Set up before pressing Record

1. Start the app and leave it on **Overview**. Do not rerun the locked experiment.
2. Open [src/integrated.py](../src/integrated.py) in one code tab, positioned at `evaluate`. Open the [README](../README.md) at **Code and provenance** and the [locked record](../docs/validation-and-ai-use.md) at **Locked Changed-Input Record** in two other tabs.
3. During the video, use the app tabs, then switch to the one prepared code file, README, and locked record. No searching or live typing is needed.

## 1. Overview — architecture

**Show:** The live Overview.

**Say:** “OpenAI Codex helped integrate my earlier code, test the result, and draft documentation. I used Purdue GenAI Studio for the filing-risk review. I own the financial analysis and decision. This is educational work, not investment advice. The flow is NVIDIA DCF value, then Cedar sleeve stress, then a mandate check. The DCF can change the illustration, but it cannot authorize an out-of-universe asset.”

## 2. Valuation — one app-tab click

**Click:** **Valuation**. Point to the dated LOW/BASE/HIGH values and $217.44 comparison price.

**Say:** “The September 1 DCF projects free cash flow, discounts the forecast and terminal value, adjusts for balance-sheet items, and divides by shares. LOW, BASE, and HIGH are $54.05, $133.97, and $220.58 per share. These are analyst scenarios, not probabilities. The $217.44 price is a frozen same-day comparison, not a live quote. The later $132.19 December research case is separate and does not feed this historical portfolio stress.”

**Say:** “The cash-flow arithmetic was independently recalculated in Python, but that does not prove the growth, WACC, or terminal assumptions will occur. I kept the alternative cases and documented those limits.”

## 3. Portfolio impact — one app-tab click

**Click:** **Portfolio impact**. Point to the allocation bars, stress, and **BLOCKED** label.

**Say:** “Cedar's fund-only research mix is 77.04% BIL and 22.96% VT. The hypothetical 2% NVIDIA sleeve comes from BIL, leaving 75.04% BIL, 22.96% VT, and 2% NVDA. Both allocations total 100%. In the reviewed LOW case, $54.05 divided by $217.44 minus one is about negative 75.14%; multiplied by 2% gives negative 1.50 percentage points. BIL is assumed to return zero for this one-time comparison, so the overlay difference is also negative 1.50 points. The 5.50% annual mean and 3.53% annual volatility are separate Cedar estimates, not total returns for this stress.”

## 4. Sources & methods — one app-tab click

**Click:** **Sources & methods**. Point to dates and the universe restriction.

**Say:** “The NVIDIA valuation and price are from September 1; Cedar's research date is November 2. Cedar allows BIL, IEF, LQD, and VT, not direct NVDA. The app also blocks a wrong price scale, date, basis, or weight before stress. The accepted AI mapping selects an existing LOW case, while an invalid or rejected response leaves BASE. Neither response changes eligibility. Current holdings, indirect VT exposure, approved risk limits, and trading costs are still unavailable.”

## 5. Actual integration code — one browser-tab switch

**Switch:** To pre-opened [src/integrated.py](../src/integrated.py) at `evaluate`. Point to the input checks and the valuation-to-sleeve calculation. No scrolling is needed if you position this before recording.

**Say:** “This is the actual bridge. `evaluate` checks the value, price, units, dates, and allocation before it passes the selected DCF scenario into Cedar stress. Authorization is computed separately, so a changed DCF cannot erase the fund-universe block. The tests also send an intentionally wrong price scale through this path; it blocks the calculation instead of showing a plausible-looking stress.”

## 6. README — one browser-tab switch

**Switch:** To the pre-opened [README](../README.md) at **Code and provenance**. Point to the four code groups. Scroll up once to **Clone to app**.

**Say:** “Here are the exact files: Project 1 DCF in `corporate/model.mjs` and `inputs.json`; Project 2 Cedar logic in `src/engine.py`, `src/workflow.py`, and `config/mandate.json`; the cross-component `evaluate` function in `src/integrated.py`; and `validate` and `disposition` in `src/ai_review.py`. The README gives the clone, install, baseline, and Streamlit commands. In a fresh public clone, the baseline matched the saved JSON and all 10 tests passed. That was a Codex-run check, not a separate person's review. The public snapshot reproduces the committee view; re-estimating Cedar from monthly prices requires a lawful local CSV.”

## 7. Locked record — one browser-tab switch

**Switch:** To the pre-opened [locked changed-input record](../docs/validation-and-ai-use.md). Point to the prediction and observed-result headings; do not rerun it.

**Say:** “Before the locked run, I predicted that cutting the requested NVIDIA sleeve from 2% to 1% would leave standalone DCF unchanged, halve the direct stress, and leave authorization blocked. The saved BASE runner outputs show $133.97 unchanged and the contribution improving from about negative 0.77 to negative 0.38 percentage points. The 2% app screenshot used reviewed LOW, which explains why its starting stress was different. The prediction was committed before the result. This demonstrates the funding arithmetic, while the mandate still excludes NVIDIA.”

**After recording:** Save the real video link. Correct the transcript from your actual speech; note any demonstration that differed from this guide.
