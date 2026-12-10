# Video 2 — How the integrated app reaches its answer

**Maximum 10:00. Aim for about 9 minutes at your measured Video 1 pace.** This is a rehearsal guide, not a transcript. Keep your face on camera. Pause briefly at each screen so the viewer can see the number you are explaining.

## Set up before pressing Record

1. Start the app and leave it on **Overview**. Do not rerun the locked experiment.
2. Open [src/integrated.py](../src/integrated.py) in one code tab, positioned at `evaluate`. Open the [README](../README.md) at **Code and provenance** and the [locked record](../docs/validation-and-ai-use.md) at **Locked Changed-Input Record** in two other tabs.
3. During the video, use the app tabs, then switch to the one prepared code file, README, and locked record. No searching or live typing is needed.

## 1. Overview — architecture

**Show:** The live Overview.

**Say:** “OpenAI Codex helped integrate my earlier code, test the result, and draft documentation. I used Purdue GenAI Studio for the filing-risk review. I own the financial analysis and decision. This is educational work, not investment advice. The flow is NVIDIA DCF value, then Cedar sleeve stress, then a mandate check. The DCF can change the illustration, but it cannot authorize an out-of-universe asset.”

**Say:** “The system answers two linked questions: what range of intrinsic values my NVIDIA cash-flow assumptions produce, and what a small direct position would contribute to Cedar under one scenario. Valuation, portfolio impact, and authorization have separate roles. A stock can look attractive under one assumption set and still be ineligible. I will trace the displayed outputs through the model, integration code, source dates, reproduction steps, and a locked input-change test. That trace is how a committee or grader can challenge the answer instead of relying on one dashboard number.”

## 2. Valuation — one app-tab click

**Click:** **Valuation**. Point to the dated LOW/BASE/HIGH values and $217.44 comparison price.

**Say:** “The September 1 DCF projects free cash flow, discounts the forecast and terminal value, adjusts for balance-sheet items, and divides by shares. LOW, BASE, and HIGH are $54.05, $133.97, and $220.58 per share. These are analyst scenarios, not probabilities. The $217.44 price is a frozen same-day comparison, not a live quote. The later $132.19 December research case is separate and does not feed this historical portfolio stress.”

**Say:** “The cash-flow arithmetic was independently recalculated in Python, but that does not prove the growth, WACC, or terminal assumptions will occur. I kept the alternative cases and documented those limits.”

**Say:** “The app shows the BASE value of $133.97 and the frozen comparison price of $217.44. Subtracting them gives an $83.47 gap, about 38.39% below that price. The $83.47 is my arithmetic check; it is not a separate figure on this screen. LOW is about 75.14% below the price. HIGH is just $3.14 above, about 1.44%. The wide spread makes assumption risk visible. These values are not probability-weighted and do not tell the committee which future path is most likely. A DCF is also sensitive to terminal value and the discount rate, so I would refresh both the assumptions and price before using it for a live trade. Keeping the later December research case separate prevents me from combining a new estimate with an old market date and calling that a current margin of safety.”

## 3. Portfolio impact — one app-tab click

**Click:** **Portfolio impact**. Point to the allocation bars, stress, and **BLOCKED** label.

**Say:** “Cedar's fund-only research mix is 77.04% BIL and 22.96% VT. The hypothetical 2% NVIDIA sleeve comes from BIL, leaving 75.04% BIL, 22.96% VT, and 2% NVDA. Both allocations total 100%. In the reviewed LOW case, $54.05 divided by $217.44 minus one is about negative 75.14%; multiplied by 2% gives negative 1.50 percentage points. BIL is assumed to return zero for this one-time comparison, so the overlay difference is also negative 1.50 points. The 5.50% annual mean and 3.53% annual volatility are separate Cedar estimates, not total returns for this stress.”

**Say:** “Funding the sleeve from BIL matters. If I added 2% NVDA without reducing another holding, the weights would total 102%, which would misstate the decision. If BIL had a nonzero scenario return, the overlay difference would also reflect the return forgone on the BIL sold. Here the zero-return assumption makes the direct NVIDIA contribution and overlay difference equal. The stress excludes a simultaneous reaction in VT, indirect NVIDIA exposure through VT, and transaction costs. The annual mean and volatility are on a different time basis, so I do not add them to this one-time downside number. The visible BLOCKED status is a mandate result, not a judgment that negative 1.50 points is an approved risk budget.”

## 4. Sources & methods — one app-tab click

**Click:** **Sources & methods**. Point to dates and the universe restriction.

**Say:** “The NVIDIA valuation and price are from September 1; Cedar's research date is November 2. Cedar allows BIL, IEF, LQD, and VT, not direct NVDA. The app also blocks a wrong price scale, date, basis, or weight before stress. The accepted AI mapping selects an existing LOW case, while an invalid or rejected response leaves BASE. Neither response changes eligibility. Current holdings, indirect VT exposure, approved risk limits, and trading costs are still unavailable.”

**Say:** “The price is 62 days old at Cedar's research date, so I cannot describe it as executable then or now. The app guards against a common financial-model error: combining numbers that look compatible but use different units, dates, or share-price bases. The Purdue review has a narrower role. It classifies a qualitative filing passage as export-demand risk, which selects an existing stress case for discussion. Neither Purdue nor the filing quantified a future revenue loss. A classification is not a forecast, and the response cannot create a new eligible security or set Cedar's missing approvals.”

## 5. Actual integration code — one browser-tab switch

**Switch:** To pre-opened [src/integrated.py](../src/integrated.py) at `evaluate`. Point to the input checks and the valuation-to-sleeve calculation. No scrolling is needed if you position this before recording.

**Say:** “This is the actual bridge. `evaluate` checks the value, price, units, dates, and allocation before it passes the selected DCF scenario into Cedar stress. Authorization is computed separately, so a changed DCF cannot erase the fund-universe block. The tests also send an intentionally wrong price scale through this path; it blocks the calculation instead of showing a plausible-looking stress.”

**Say:** “This code is where the two earlier projects become one testable financial question. The input checks happen before the contribution is calculated. That sequence matters because an incorrect price scale might otherwise create a believable percentage and slip into a memo. The authorization check uses the mandate rather than the DCF result. I can therefore change scenario value or requested weight and see a changed illustration while the universe restriction stays in force. The test of a deliberately wrong scale checks a failure mode, not just a successful baseline. It establishes that this path refuses an invalid input; it does not validate the future cash-flow assumptions.”

## 6. README — one browser-tab switch

**Switch:** To the pre-opened [README](../README.md) at **Code and provenance**. Point to the four code groups. Scroll up once to **Clone to app**.

**Say:** “Here are the exact files: Project 1 DCF in `corporate/model.mjs` and `inputs.json`; Project 2 Cedar logic in `src/engine.py`, `src/workflow.py`, and `config/mandate.json`; the cross-component `evaluate` function in `src/integrated.py`; and `validate` and `disposition` in `src/ai_review.py`. The README gives the clone, install, baseline, and Streamlit commands. In a fresh public clone, the baseline matched the saved JSON and all 10 tests passed. That was a Codex-run check, not a separate person's review. The public snapshot reproduces the committee view; re-estimating Cedar from monthly prices requires a lawful local CSV.”

**Say:** “The code map identifies who owns each result: the corporate model owns the DCF, Cedar's engine and mandate own portfolio rules, the integrated function connects their outputs, and the AI review module validates the response before it can select a research scenario. The clone instructions give a reader a path from repository to running app. The clean check establishes that the saved baseline and automated tests work in that public copy; it is not evidence that an outside person independently ran the final submission. The saved snapshot lets the grader reproduce the committee view without a private data file. Rebuilding Cedar estimates from historical monthly prices is a separate exercise requiring a lawfully obtained local CSV. Publicly visible Yahoo information is not automatically licensed for redistribution as a raw response.”

## 7. Locked record — one browser-tab switch

**Switch:** To the pre-opened [locked changed-input record](../docs/validation-and-ai-use.md). Point to the prediction and observed-result headings; do not rerun it.

**Say:** “Before the locked run, I predicted that cutting the requested NVIDIA sleeve from 2% to 1% would leave standalone DCF unchanged, halve the direct stress, and leave authorization blocked. The saved BASE runner outputs show $133.97 unchanged and the contribution improving from about negative 0.77 to negative 0.38 percentage points. The 2% app screenshot used reviewed LOW, which explains why its starting stress was different. The prediction was committed before the result. This demonstrates the funding arithmetic, while the mandate still excludes NVIDIA.”

**Say:** “The original prediction, input, before output, after output, and chronology remain preserved. The weight change is a useful controlled test because the underlying valuation and comparison price stay fixed. The 2% app screenshot and the locked BASE runner are different scenario states, so their starting contribution figures should not be treated as a failed numerical match. The experiment shows that halving a requested weight roughly halves its direct contribution. It also shows the important limitation: changing portfolio weight does not change the company's standalone intrinsic cash flows. Because direct NVDA remains outside Cedar's universe, this test does not demonstrate an eligible trade becoming approved. I state exactly what it establishes and what it cannot establish.”

**Say:** “My technical conclusion is narrower than a claim that the whole investment strategy has been validated. The saved baseline, arithmetic checks, and test suite support a reproducible calculation from the documented inputs. The wrong-scale test shows an important failure is caught. The locked change shows that the expected output moves when a meaningful input moves. None of those checks proves that a future price will follow a DCF scenario, that the Cedar mix is optimal, or that the committee has approved a direct stock. To use this for a live decision, I would refresh the source dates, verify the current holdings and constraints, and get the missing approvals.”

**After recording:** Save the real video link. Correct the transcript from your actual speech; note any demonstration that differed from this guide.
