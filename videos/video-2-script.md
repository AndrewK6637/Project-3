# Video 2 — How the integrated app reaches its answer

**Rehearsal script, not an actual transcript. Maximum 10:00; aim for about 8:45.** Webcam on. Read only quoted speech. Show code at a readable zoom. Do not claim a test was run during the recording unless you actually run it.

**Before recording:** Open these tabs in VS Code: [corporate inputs](../corporate/inputs.json), [DCF model](../corporate/model.mjs), [independent audit](../outputs/engineering-finance-audit.json), [integration](../src/integrated.py), [mandate](../config/mandate.json), [test suite](../tests/test_integration.py), [validation record](../docs/validation-and-ai-use.md), and [README](../README.md). Have the live app open as well. Do not change the signed Purdue review or replay your graded locked experiment.

## 0:00 — Architecture and disclosures

**SHOW:** App **Overview**. **SAY:** “OpenAI Codex helped recover and integrate my earlier code, build engineering tests, and draft documentation. I used Purdue GenAI Studio for the filing-risk classification and signed my own review. I am responsible for the financial analysis and decision. This is educational work, not investment advice.”

**POINT:** The tabs. **SAY:** “This is one decision workflow: a NVIDIA DCF value goes into Cedar's portfolio stress, and the mandate check determines whether the illustration can become an authorized allocation. The live tabs are Overview, Valuation, Portfolio impact, AI review, and Sources and methods.”

## 0:55 — Corporate valuation

**SHOW:** [corporate inputs](../corporate/inputs.json), then [DCF model](../corporate/model.mjs). Point to scenario growth, margins, WACC, terminal growth, projected cash flows, and equity bridge. **SAY:** “The September 1 NVIDIA model projects revenue and free cash flow, discounts the forecast and terminal value, adjusts enterprise value for balance-sheet items, and divides by shares. Low, base, and high are $54.05, $133.97, and $220.58 per share. They are analyst scenarios, not probabilities.”

**POINT:** WACC and growth inputs. **SAY:** “My Project 1 feedback challenged the 13.73% base WACC and 40/25/15/10 growth path. The calculation is reproducible, but reproducibility is not the same as independent support. The project documents a dated equity-risk-premium benchmark and company-specific beta checks near 2.00; the original beta was 1.80. Forecast growth and the debt spread still involve judgment. I keep those limits visible rather than tuning the DCF to the stock price.”

**SHOW:** [independent arithmetic audit](../outputs/engineering-finance-audit.json). **SAY:** “A separate Python audit recomputes cash flows and present values without calling the production JavaScript valuation function. Its purpose is to catch an arithmetic or unit error, not to certify that every forecast assumption will occur.”

## 3:05 — The material bridge to Cedar

**SHOW:** [integration code](../src/integrated.py), then app **Portfolio impact**. **SAY:** “The typed bridge carries the DCF value and frozen price in dollars per share, their dates and source IDs, and the chosen scenario. The app blocks a wrong price scale, mismatched basis, invalid date, or invalid weight before calculating stress.”

**POINT:** 100% allocation chart and table. **SAY:** “Cedar's fund-only research weights are 77.04% BIL and 22.96% VT. The illustration moves 2 percentage points from BIL to NVIDIA: 75.04% BIL, 22.96% VT, and 2.00% NVDA. Both sets total 100%. The direct NVIDIA contribution equals its 2% weight times the scenario stock return. For the accepted LOW case, $54.05 divided by $217.44 minus one is about negative 75.14%; times 2% is negative 1.50 percentage points. Because BIL's one-time scenario return is assumed zero, the overlay difference is also negative 1.50 points. This is not a total portfolio forecast.”

**POINT:** Annual estimates separately. **SAY:** “The 5.50% fund-only annual mean estimate and 3.53% volatility come from Cedar's earlier research. They are different measures from this one-time NVIDIA stress.”

## 5:30 — Dates, rules, and AI safety

**SHOW:** [mandate](../config/mandate.json), then app **Sources and methods** and authorization status. **SAY:** “The NVIDIA DCF and price are dated September 1; Cedar's research date is November 2. The December provisional valuation is another vintage and does not silently enter this historical overlay. No displayed price is a live execution quote. Cedar's documented universe contains BIL, IEF, LQD, and VT. NVDA is outside it, and required approvals and holdings evidence are missing, so authorization stays blocked regardless of the DCF value or AI output.”

**SHOW:** [test suite](../tests/test_integration.py). **SAY:** “The engineering tests cover the cross-component flow, malformed financial inputs, wrong price scale, unauthorized securities, AI response validation, and service failure. In the documented clean Windows environment, 10 tests passed. The wrong-scale fixture used a price of 21,744 instead of 217.44; the runner and app blocked stress and showed no stale metrics. That matters because a 100-times price error could otherwise make the downside look credible.”

## 7:35 — Reproduction, limits, close

**SHOW:** [README](../README.md) exact setup commands and [validation record](../docs/validation-and-ai-use.md). **SAY:** “The repository includes inputs, source register, build and run commands, baseline outputs, tests, and the locked changed-input record. A fresh Windows environment reproduced the saved base JSON and passed the tests. The saved app review activates LOW on a new session; the AI-free runner reproduces the unreviewed BASE baseline. Those are different states, and the documentation says so.”

**SAY:** “The model still cannot measure indirect NVIDIA ownership inside VT, actual transition costs, or the probability of each DCF case. I confirmed the pictured Purdue response was pasted into the app, and the corrected record identifies `gemma4:26b-a4b`; the original mistaken model entry is preserved. I would use this app for research and committee discussion, then refresh date-aligned evidence and approvals before any live allocation decision.”

**After recording:** Attach a transcript of actual speech and note any demonstration that differed from this rehearsal script.
