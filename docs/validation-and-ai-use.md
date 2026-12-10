OpenAI Codex assisted development and draft preparation. I used Purdue GenAI Studio on December 8, 2026 through the manual-paste route. The Studio screenshot identifies `gemma4:26b-a4b`; I confirmed the pictured response was the one I pasted. A dated corrected app record fixes the original record's mistaken model label while preserving the original evidence.
I own the financial analysis and final decisions. This is educational work, not investment advice.

# Validation and AI use | dated record

## Source dates, units and reuse

Project 1 public commit `9156ffa230c7578cd0555a5f0baf5e61abfabbec`: `inputs.json`, `model.mjs` (`historical`, `forecast`, `value`). The public tree omitted `sources/register.json`; it was recovered from preserved local Project 1 commit `a2096954c775bf7bbfb53bc253ab77d0b8084c17`. The model uses USD millions, millions of shares and USD/share output. FY2026 history comes from the [10-K](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm), released February 25, 2026. H1 FY2027 financials/opening balance sheet come from the [Q2 10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm), released August 27. [Q3 guidance](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Second-Quarter-Fiscal-2027/) was released August 26. September 1 Treasury 10-year par yield 4.79% and the unadjusted NVDA close $217.44 are registered in `corporate/sources/register.json`. The exact $217.44 historical row is independently corroborated by [Yahoo Finance](https://finance.yahoo.com/quote/NVDA/history/) (later-adjusted close is excluded because it can change with subsequent dividends) and [FinanceCharts](https://www.financecharts.com/stocks/NVDA/stock/price). The live price pages may update; the frozen model's original price input and register remain preserved. All cited corporate release dates are at or before the September 1 valuation cutoff. Analyst forecast ratios, haircuts and terminal assumptions are judgments, not filing facts.

Project 2 commit `17e4551ab66b618ecaec89239494e8fbe42d7205`: `src/{data,engine,signal,workflow}.py`, `config/mandate.json`, monthly adjusted price and CPI snapshots. Cedar's research date is **2026-11-02**, last fund-price month **2026-09-30**, price download **2026-10-20**. The recovered fund-only constrained candidate is **77.04% BIL / 22.96% VT**. The four-fund universe is documented; actual current weights, BIL reserve acceptance, numeric risk limit, benchmark/signal approval and trade costs are not. No Aidan/partner artifacts were reused.

The September 1 price is **62 days** before November 2, exactly Cedar's `max_price_age_days` of 62. The interface verifies source release/date and age, and visibly labels the comparison historical. It supports a dated sensitivity of a hypothetical direct sleeve to the inherited DCF; it cannot establish a November execution price, total NVDA exposure through VT or authorization. A valuation input cannot change the fund universe or Cedar's missing approvals. To reconsider eligibility, Cedar must explicitly approve NVDA or revise its permitted universe. To reconsider authorization, obtain current aligned price/filings, actual holdings/look-through, risk/reserve/turnover/cost evidence and committee sign-off.

## Independent finance and interface audit

`tests/independent_finance.py` independently reconstructs annual revenue, operating cash flow, NWC, D&A, capex, terminal value, asset/debt bridge and diluted shares from `corporate/inputs.json`. It does not import the JS DCF. Its low/base/high values match executed JS at **$54.054478/$133.972736/$220.576526 per share** to < $0.00000001/share; detailed PV/FCFF values are in [engineering-finance-audit.json](../outputs/engineering-finance-audit.json). The original Project 1 evidence reports the same rounded range. `scripts/render_baseline.py` compares calculations and produces the visible [baseline](../outputs/baseline.md).

The Python `ValuationSignal` carries ticker, scenario, value and comparison price in USD/share, valuation/price dates, source IDs, version and validity. `src/integrated.py::evaluate` blocks wrong scale, wrong date, changed close basis, stale age, post-cutoff source, invalid weights and unsupported scenarios before stress. It passes the selected DCF/share value to the Cedar overlay arithmetic. Both weight sets sum to 100%.

At 2% weight, low-case NVDA return is `$54.054478 / $217.44 − 1 = −75.1405%`. **NVDA contribution** = `0.02 × −75.1405% = −1.5028 percentage points`. **Overlay minus keeping BIL** = `0.02 × (−75.1405% − R_BIL)`. At the declared BIL one-time return of 0%, the two figures coincide. An engineering check with `R_BIL = +1%` leaves NVDA contribution −1.5028 points but makes overlay difference −1.5228 points. No returns are specified for VT or other holdings, so neither result is a total portfolio scenario return. Cedar's 5.50% fund-only annual mean and 3.53% annual volatility are separate metrics.

| Claim | Input → computation → evidence | Decision limit / owner |
|---|---|---|
| DCF range | K26/Q27/guidance and analyst inputs → JS `value` → independent Python audit | I own forecast choices; I did not assign case probabilities |
| One-time direct sleeve effect | Same-date PX close, typed signal, 2% funding from BIL → `evaluate` → baseline/engineering low preview | I review funding assumptions; the committee must approve eligibility |
| Authorization blocked | Cedar four-fund JSON plus inherited `stop_decision` unknown approvals → app committee screen | Cedar committee alone can approve policy/mandate |
| AI-selected risk channel | Q27 excerpt → bounded Purdue JSON → exact guard → human disposition → selected low/base DCF and overlay | I challenge semantic relevance; AI has no approval authority |

## Engineering tests and cold run

Wrong-scale fixture `tests/engineering_wrong_scale.json` sets a $217.44 close to `21744`. Command: `python runner.py --input tests/engineering_wrong_scale.json`. Expected and observed: `BLOCKED: NVDA comparison price date/scale invalid; stress and action blocked`; no overlay result. In Streamlit, the same input removes all finance metrics and displays `INTEGRATION BLOCKED`, with no stale case. Wrong date and adjusted-price basis also block. This fixture differs from, and cannot substitute for, the student locked record.

Purdue engineering fixture `tests/engineering_ai_fixture.json` is labeled **NOT LIVE**. Streamlit AppTest verified: no response → base $133.97 and −0.77%; valid accepted quote → low $54.05 and −1.50%; corrected to `no_mapping` → base; corrected to `export_demand` → low; rejected → base; unsupported quote → AI review error and base; cleared/unavailable response → base. Every path retains `BLOCKED` authorization. The fixture cannot be downloaded as a live review record. I supplied a signed acceptance with model/date and challenged the unknown shock magnitude; see the December 8 update below. [Exact prompt and manual steps](purdue-review-walkthrough.md).

On 2026-11-30, a fresh Windows Python 3.13 environment at a sibling path was created with `python -m venv ../capstone_clean_venv`; `pip install -r requirements.txt` succeeded. The README's `runner.py --output outputs/cold-readme-baseline.json` reproduced the checked-in base baseline byte-for-byte as parsed JSON. `python -m pytest tests -q -p no:cacheprovider --basetemp tests/tmp_cold` returned **10 passed** in that clean environment. The fresh Streamlit server started on local port 8766; `/_stcore/health` returned `ok`. Streamlit AppTest in the suite exercised the committee screen, accepted/corrected/rejected fixture, unsupported quote, unavailable response and wrong-scale price with no stale finance metrics. This was a Codex-run clean-environment check. I have not recorded a separate person?s browser review; the public course checklist asks for a clean-user check, not a named outside reviewer. Earlier install conflict between Streamlit 1.52.2 and pandas 3.1.1 was repaired by aligning to the inherited compatible Project 2 lock. Inherited Project 2 `test_engine.py` passed **29** tests. Isolated Project 1 run with the recovered register passed **19/19**, resolving the public package's sole missing-file test. The current rubric and official manifest template were not found in the local course checkout; the capstone brief/checklist/architecture require Markdown and 14 manifest rows. Brightspace deadline, tier rules and grading access remain for student confirmation.

Top failure risks: (1) treating dated September value as a current November trade signal; (2) mistaking a mathematical sleeve for Cedar issuer permission/actual exposure; (3) treating an exact AI quote as proof that a particular shock magnitude is justified. Remedies are the date/age gate and visible warning, hard authorization block, and human mapping review with fixed model parameters. Owners: me for valuation and AI review, the Cedar committee for policy, and a clean user for the README reproduction check.

## AI-use disclosure and locked record

| Tool | Model/version | Date | Actual use and disposition |
|---|---|---|---|
| OpenAI Codex | Model/version not exposed | 2026-11-30 and 2026-12-09 | Development, engineering checks, audit and draft prose. I accepted the final memo wording after review; Codex-run arithmetic remains a technical check, not an independent AI comparison. |
| Purdue GenAI Studio | `gemma4:26b-a4b` in screenshot and corrected app record; original app record mistakenly says `gpt-oss:120b` | 2026-12-08; correction 2026-12-09 | Manual-paste Q27 response and signed review. I confirmed the pictured response was pasted into the app; Codex prepared a dated corrected derivative. |
| Engineering JSON fixture | No model | Engineering test | Guard and app-flow evidence only; explicitly excluded from live AI evidence. |

**Purdue Studio attribution correction (December 9):** The unedited [Studio screenshot](../evidence/purdue-genai-studio-screenshot-2026-12-08.png) shows the Q27 prompt, matching fingerprint/source/channel and response, a December 8, 4:52 p.m. conversation timestamp, and the responding model **`gemma4:26b-a4b`**. The [original app review record](../evidence/purdue-review-app-default-2026-12-08.json) incorrectly says **`gpt-oss:120b | 2026-12-08`**. On December 9, I confirmed in this project conversation that the screenshot shows the response I pasted into the app. Codex prepared a [dated corrected derivative](../evidence/purdue-review-corrected-model-2026-12-09.json), which the app now loads by default. The original screenshot, signed record, and redacted derivative were not altered. The screenshot's cropped view alone does not prove the entire pasted response; my confirmation supplies the exact-response link. This correction settles the model attribution for this review. The later [independent two-system comparison](independent-ai-comparison.md) documents the comparable Gemini response, my different classification, and the remaining native-evidence limitation.

## Locked Changed-Input Record — completed with AI closed

**Status: completed student record.** The [prediction commit](https://github.com/AndrewK6637/Project-3/commit/1cbd895a5d31a4f06052852ef0e0e912900accbb) precedes the [result commit](https://github.com/AndrewK6637/Project-3/commit/dede4da). The [AI-closed procedure](locked-record-powershell.md) and Week 15 formative case are separate. Commit order and output contents are verifiable; the AI-off condition is the student's attestation.

### Part A — frozen student prediction (committed before the changed run)

- Prediction date and time: [December 8, 2026 at 8:30pm]
- Analysis as-of date: [9/1/26]
- Input name and unit: [NVIDIA Allocation (%)]
- Original value: [2%]
- New value: [1%]
- My financial reason for this change: [NVIDIA's August 2026 SEC filing stated  that export rules could hurt demand and earnings. Cutting the NVIDIA position from 2% to 1% lowers our risk from this uncertainty.]
- My predicted direction for corporate valuation and why: [No Change; NVIDIA's value depends on the company's own cash flows and risk and not how much stock the Cedar fund decides to model in the portfolio.]
- My predicted direction for Cedar portfolio stress and why: [Becomes less negative; The portfolio stress depends directly on the size of the NVIDIA position, cutting the weight in half reduces the negative impact on the fund by half.]
- My predicted effect on the investment action and why: [No Change; Lowering the position size reduces the risk but it doesn't change the fund's rules.]
- Prediction commit SHA and GitHub link: [1cbd895a5d31a4f06052852ef0e0e912900accbb — https://github.com/AndrewK6637/Project-3/commit/1cbd895a5d31a4f06052852ef0e0e912900accbb]

### Part B — student-observed result and independent analysis

- Baseline output file and changed-run output file: [outputs/locked-before.json (baseline at 2%) and outputs/locked-after.json (changed run at 1%)]
- Actual corporate valuation result: [It did not change at all. NVIDIA stayed at $133.97 per share in the base case, with a -38.39% return. Low and high cases stayed the same.]
- Actual Cedar stress result: [The stress improved and the loss was cut in half, going from -0.77 percentage points down to -0.38 percentage points. The 1% I took out of NVIDIA went right back into safe BIL cash (moving BIL from 75.04% to 76.04%)]
- Actual action or block result: [Nothing Changed. The investment is still blocked (Reject, 0% allowed) because NVIDIA is not on the Cedar fund's approved list.]
- Where my prediction matched or differed: [I got all the directions right. Valuation stayed the same, portfolio stress was cut in half, and the action stayed blocked. The only difference was the starting numbers: I used the LOW scenario numbers from the app (-1.50 to -0.75 percentage points), while the PowerShell script used the base scenario numbers (-0.77 to -0.38 percentage points)]
- My own diagnosis of any difference: [The website app switched to the low case because I had accepted the AI risk warning on the site, whereas the PowerShell runner automatically runs in the BASE case by default. Since the base case drop is about half as bad as the low case drop, the stress numbers in PowerShell were half as big, even though cutting the weight from 2% to 1% still cut the stress in half just like I predicted.]
- My independent calculation or evidence check: [Before the change, taking the 2% weight times the -38.39% return gives -0.77%, which matches the overlay_minus_no_overlay in locked-before.json. After lowering the weight to 1%, taking 1% times -38.39% gives -0.38%, which matches overlay_minus_no_overlay in locked-after.json and proves the stress was cut in half.] 
- Screenshot or other evidence path: [../evidence/locked-experiment/baseline_2pct.png, ../outputs/locked-before.json, ../outputs/locked-after.json, and ../locked-input.json]
- My name or initials and completion date: [Andrew Klaich (AK), December 8, 2026]

Evidence: [2% baseline screenshot](../evidence/locked-experiment/baseline_2pct.png) · [single changed input](../locked-input.json) · [runner before](../outputs/locked-before.json) · [runner after](../outputs/locked-after.json).

My Part A prediction and Part B interpretation above are preserved in my original words. The baseline screenshot shows the reviewed LOW app view; the two runner outputs use the unreviewed BASE case, as my diagnosis explains. No changed-screen screenshot is currently in the repository.

## December 8 student AI review and DCF audit

The [redacted app record](../evidence/ai-review-record-redacted-2026-12-08.json) preserves my accepted Q27 export-demand mapping, exact quote, model/date and own limitation: the filing does not quantify future impact. The original is saved privately outside the public repo; original SHA-256 is `211B59EB1C15EAD8DBCC7FE45AA44EF87586CB6DF00673FB4C320CE8CEC32FD1`. The production guard validates the proposal and human acceptance selects LOW; I observed a −1.50 percentage-point hypothetical direct sleeve effect and blocked allocation. The app record does not independently verify a Purdue session; keep a separate private screenshot/export. The [financial audit](dcf-audit-2026-12-08.md) independently reproduces all DCF cases and concludes LOW is a severe conditional stress, not a quantified forecast derived from this risk-factor passage. Production inputs remain unchanged.

## December 9 supplemental audit

Codex reran the 10 integration tests, checked Streamlit health from a fresh process, compared the CPI reserve rule on and off under identical inputs, and tested a 4% BIL positive control. The methods, numeric results, data-rights gap, and the original Purdue attribution discrepancy are in [the dated audit](pre-submission-audit-2026-12-09.md). These supplemental checks do not alter my frozen prediction or locked outputs. I accepted the final memo wording; the Codex-run checks are labeled as such and do not become my independent actions.

## December 9 market-data publication route

After I reported having no separate Yahoo redistribution permission, Codex removed the monthly Yahoo response files and adjusted-price table from the current tracked tree. The default app now replays aggregate Cedar optimizer outputs in data/processed/cedar_research_snapshot.json, while DCF, sleeve arithmetic, AI guards, and mandate block still execute. A lawful local-price CSV can trigger full Cedar recomputation. Codex tested both routes and found the default runner output identical to the preserved baseline and the local-price recomputation identical on weights, mean, and volatility. The beta output now publishes aggregate regression statistics without the 264 weekly return pairs; the original paired data are retained privately. This does not clear the old public Git history. See [data rights and reproduction](data-rights-and-reproduction.md).

## Independent AI comparison status

The [comparison worksheet](independent-ai-comparison.md) records the preserved Purdue response, the Gemini response I supplied, SEC verification criteria, and my disposition. I supplied Gemini's actual response on December 9, reported the displayed label `Hydrogen`, and chose to retain `export_demand` after comparing the causal sequence. The native Gemini screenshot/export remains to be preserved. Codex arithmetic checks do not count as an independent AI system.


## December 9 public-repository cold run

Codex cloned the public repository URL with `git clone --depth 1 https://github.com/AndrewK6637/Project-3.git` after the audit and data-rights commits were pushed. The clone originally resolved to **`04ad7c3ab974e93bc6682070cb303adbb67c23c2`** (rewritten equivalent `1b5541a450eff6ba337513a1864dac55efb08736`). Using the separate Windows Python 3.13 clean environment, `python -m pytest tests -q -p no:cacheprovider` returned **10 passed in 14.11 seconds**; `python runner.py --output outputs/public-cold-baseline.json` produced parsed JSON exactly equal to the checked-in `outputs/baseline.json`. No failure was observed. The generated output was removed from the audit clone after comparison. This verifies the published revision's test and command-line reproduction, but it is a Codex-run check, not a separate person's browser review. The subsequent documentation-only commit does not change the tested app code or data.

## What AI contributed and what I checked

Codex helped connect the DCF to the Cedar stress calculation, test input guards, and organize the documentation. Purdue GenAI identified export demand as a relevant risk channel and returned a quote I could trace to Q27. Gemini identified the competing inventory interpretation. Those outputs made the disagreement visible and gave me a specific classification to decide.

The AI work also exposed limits: the original Purdue app record mislabeled the model, a qualitative filing passage did not measure a LOW-case shock, and old status language persisted after the review was completed. I challenged the demand-versus-inventory mapping and retained `export_demand` for the causal reason in the [comparison](independent-ai-comparison.md). Codex checked formulas and app behavior; I do not present its checks as a second independent AI opinion or as a separate human cold run. My investment judgment remains to defer an NVDA allocation under Cedar's four-fund mandate.

## December 9 fresh public-clone check

Codex cloned the public GitHub repository into a new sibling directory and tested published pre-cleanup commit `baefa38215fe579bf89bd6a949e2ff2384cde996` (rewritten equivalent `d631bbd934eb127a8dd92ff3554f7d40e824b734`) on Windows with Python 3.13.15 and Node.js 24.19.0. Following the README, virtual-environment creation took 5.14 seconds and `pip install -r requirements.txt` completed in 42.22 seconds. `python runner.py --output outputs/local-baseline.json` completed in 2.00 seconds; parsed JSON matched `outputs/baseline.json` exactly. `python -m pytest tests -q -p no:cacheprovider` returned **10 passed in 15.26 seconds**. Streamlit started on port 8777, and `/_stcore/health` returned `200 ok`; the root page returned HTTP 200 with Streamlit HTML. No install, runner, test, or server-start failure was observed. Browser control was unavailable, so this check does not establish the time until a person sees and can use the first screen. It is a Codex-run clean-user reproduction, not a separate person's test. Later local documentation commits were not part of this published clone.

## December 10 history-cleanup addendum

I authorized a targeted Git-history rewrite for the Yahoo observation files. Codex preserved a private full-history bundle and remapped the prediction and result commit links above without altering their order or the locked input/output bytes. The rewritten prediction commit remains earlier than the rewritten result commit. The same 10 integration tests passed and the baseline runner matched the saved JSON after cleanup. GitHub still served one old raw file by its former commit SHA on December 10, so I do not claim that the public host is fully purged. The details are in [the cleanup record](history-cleanup-2026-12-10.md).
