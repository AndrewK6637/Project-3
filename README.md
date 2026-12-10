OpenAI Codex assisted development and this pre-submission audit. I used Purdue GenAI Studio through the documented manual-paste route on December 8, 2026; my signed app review is preserved in redacted form, and the Studio screenshot identifies the responding model as `gemma4:26b-a4b`. I confirmed on December 9 that this was the response pasted into the app; Codex prepared a corrected app record while preserving the original.
I own the financial analysis and final decisions. This is educational work, not investment advice.

# Cedar × NVIDIA | FIN 439 capstone

**Submission status, December 10:** I reviewed the written deliverables, three videos, transcripts, and automatic captions for submission. The default app uses a compact historical Cedar calculation snapshot, not redistributed Yahoo observations. I authorized Codex to rewrite the published branch and tags to remove the earlier Yahoo observation files. The new reachable history excludes them, but GitHub still serves an old commit by its former SHA; see the [cleanup record](docs/history-cleanup-2026-12-10.md). This remains an open publication issue until the old cached view is purged. Three Unlisted [video links](docs/submission-manifest.csv) and transcripts that I reviewed and accepted now exist. English automatic captions are exposed for all three, and I checked their accuracy and the full videos. The [video upload audit](docs/video-upload-audit-2026-12-09.md) records the visual checks and corrections. The [independent AI comparison](docs/independent-ai-comparison.md) records the Purdue and user-provided Gemini responses and my judgment; its native Gemini screenshot is not yet in this repository. Brightspace-only details and the public market-data history issue remain open. A Codex-run clean clone is documented; no separate-person run is claimed. See the [pre-submission audit](docs/pre-submission-audit-2026-12-09.md).

The Cedar committee is considering a **hypothetical** 2% NVDA sleeve funded from BIL. This integrates my NVIDIA DCF with Cedar's investment workflow. NVDA is outside Cedar's documented four-fund universe, so the system blocks authorization. The two research dates differ: NVIDIA valuation and close are September 1, 2026; Cedar's research decision is November 2, 2026. This is a historical scenario comparison, not a current executable trade.

## Clone to app

Requires Python 3.13, Node.js 20+, internet for installation only. No key is needed for the deterministic published snapshot mode.

PowerShell:

```powershell
git clone https://github.com/AndrewK6637/Project-3.git
cd <CLONED_FOLDER>
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe runner.py --output outputs/local-baseline.json
.\.venv\Scripts\python.exe -m streamlit run app.py
```

macOS/Linux (commands supplied, not yet platform tested):

```bash
git clone https://github.com/AndrewK6637/Project-3.git
cd <CLONED_FOLDER>
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python runner.py --output outputs/local-baseline.json
.venv/bin/python -m streamlit run app.py
```

For this local checkout, omit clone and `cd`. App opens at Streamlit's printed localhost URL. No API key is needed to display the [previously completed Purdue review](evidence/purdue-review-corrected-model-2026-12-09.json). The editable review is loaded in each new app session and selects **low**: $54.05/share and −1.50 percentage points for the hypothetical 2% sleeve. Rejecting or clearing that review returns the app to **base**: $133.97/share and −0.77 percentage point. The AI-free `runner.py` and [baseline JSON](outputs/baseline.json) still reproduce the original unreviewed base case. Authorization stays **BLOCKED**. [Visible executed baseline and worked example](outputs/baseline.md) and [engineering low preview](outputs/engineering-low-preview.json) are also included.

Use the app tabs in order: **Overview** for the two committee decisions and dated snapshot; **Valuation** for low/base/high DCF; **Portfolio impact** for the BIL-funded sleeve math; **AI review** for the guarded Purdue interpretation; and **Sources & methods** for dates, units and provenance. The sidebar controls change only hypothetical research inputs. See the [app requirement review](docs/app-requirements-review-2026-12-08.md) for the public course brief mapped to the interface and its remaining evidence gaps.

The Valuation tab displays a **separate September guidance-aligned research sensitivity** at $117.45/share. It corrects the H2 gross-margin and expense anchors, aligns the Treasury/ERP convention, and uses a reported diluted-share proxy. It does not replace the frozen Project 1 baseline or feed Cedar stress. Reproduce with `node scripts/guidance_aligned_september.mjs` and independently verify with `python scripts/verify_guidance_aligned.py`. See [inputs and bridge](docs/guidance-aligned-september.md).

The Valuation tab also displays the **separate December provisional research cases**, including my selected 50/25/15/10/5% growth path and beta 2.00. Those dated cases are read-only and do not flow into the frozen September/November portfolio comparison. The sidebar can change the illustrative NVDA sleeve and BIL one-time return; the price/date fields deliberately block mismatches. A material corporate-input change is available through the AI-free `runner.py` procedure, but my graded changed-input prediction must be committed before its selected run. See the [locked guide](00_PROJECT3_COMPLETION_CENTER/LOCKED_EXPERIMENT_GUIDE.md).

## Code and provenance

- `corporate/model.mjs`, `inputs.json`, and `bridge.mjs`: Project 1 DCF, executed via Node from Python. Project 1 public commit `9156ffa230c7578cd0555a5f0baf5e61abfabbec`; `sources/register.json` recovered from preserved local Project 1 because absent from public tree. `src/integrated.py` validates the typed USD/share/date interface and calculates the one-time sleeve effect.
- `src/{data,engine,signal,workflow}.py`, `config/mandate.json`, `data/`: Project 2 Cedar logic and snapshots from commit `17e4551ab66b618ecaec89239494e8fbe42d7205`. The candidate remains 77.04% BIL / 22.96% VT before the illustrative sleeve. The original adjusted-price download occurred October 20; September 2026 is the last price month. The raw Yahoo chart responses and monthly adjusted-price table are excluded from the current tracked tree. The default app reads only data/processed/cedar_research_snapshot.json, which preserves aggregate calculated weights, mean, volatility and decision gates. Full Cedar re-optimization requires a locally obtained adjusted-price CSV and the environment settings below. The historical holdout in Cedar is a later-download diagnostic, not a point-in-time backtest.
- `src/ai_review.py`, `corporate/filing_excerpt.json`: Purdue API prompt, call, exact-quote/source/fingerprint/date guard, and human disposition. An accepted or corrected relevant mapping selects the existing low case in the **actual portfolio calculation**; rejection, no mapping, invalid output or unavailable API leaves base selected. The Q2 FY2027 filing language cannot set shocks or approve trades. `tests/engineering_ai_fixture.json` is labeled development evidence only and cannot be downloaded from the app as a live response.
- `runner.py`: AI-free single-input runner; `app.py`: committee interface. `tests/`: integration/guard engineering tests. `docs/`: memo, validation, video outlines, manifest and locked-record instructions.

The source register names NVIDIA [SEC annual filing](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000021/nvda-20260125.htm), [quarterly filing](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm), [management guidance](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Second-Quarter-Fiscal-2027/), September 1 close and Treasury yield. The $217.44 unadjusted close is preserved in Project 1 `inputs.json` and `sources/register.json` and independently corroborated in [Yahoo's historical row](https://finance.yahoo.com/quote/NVDA/history/) and [FinanceCharts](https://www.financecharts.com/stocks/NVDA/stock/price). Yahoo's later-adjusted close can change with subsequent dividends; the model uses the September 1 unadjusted close $217.44. Cedar's source URLs and retrieval timestamps remain in `data/raw`. Assumed policy settings are labeled in `config/mandate.json`; none is a newly approved Cedar mandate. The 62 days between September 1 and November 2 equal Cedar's analyst price-age limit; a historical comparison remains informative but does not establish a live November trade price.

## Optional full Cedar recomputation with locally obtained prices

The default app and runner are usable without market-data files because they use the frozen aggregate Cedar research snapshot. This reproduces the historical committee view but **does not independently re-estimate** Cedar from monthly prices. If you have lawful access to adjusted monthly prices for BIL, IEF, LQD and VT, create a private CSV with columns Date,BIL,IEF,LQD,VT, one positive adjusted price per month from September 2021 through September 2026. Do not commit the CSV. Set FIN439_LOCAL_PRICES_CSV to its path and FIN439_RECOMPUTE_CEDAR=1, then run python runner.py. The full workflow checks dates, missing values and price metadata. A changed source or adjustment convention may change the optimizer output; label those results as a new research version. The original locked exercise is historical evidence and remains unchanged. See [data-rights note](docs/data-rights-and-reproduction.md).

## AI and manual route

Purdue [API documentation](https://docs.rcac.purdue.edu/services/genai/api/) specifies an OpenAI-compatible chat endpoint, bearer key and account-specific model ID. Set `GENAI_API_KEY` and `GENAI_MODEL_ID` privately in the process environment; `.env.example` has blank names only. The app does **not** automatically load `.env.local`. Do not put a key into the app or evidence. Follow the click-by-click [Purdue walkthrough](docs/purdue-review-walkthrough.md): export the exact prompt, call Purdue or paste its raw output, record model/date, challenge its semantic relevance, and save your review. Guard failures or no human review leave base selected. The checked-in test fixture is not a live call.

## Limits and decision

A separate [December 4 provisional DCF sensitivity](docs/provisional-valuation-2026-12-04.md) uses later unaudited Q3 information and disclosure of internal-control weaknesses. It is **not** the app's frozen September baseline, not a graded locked changed-input experiment, and not trade authorization. Reproduce it with `python scripts/provisional_valuation_2026_12_04.py`.

No verified NVDA holdings look-through in VT, current Cedar holdings, issuer approval, numeric risk limit, approved reserve proxy, approved CPI signal, current aligned NVDA price, or verified trading costs. **Direct NVDA contribution** is `sleeve weight × NVDA scenario return`; **overlay minus keeping BIL** is `sleeve weight × (NVDA return − BIL scenario return)`. These are equal only under the explicit BIL 0% assumption. The one-time stress cannot be combined with annual return/volatility or interpreted as total NVDA exposure. The mechanical result is research-only; a valuation input cannot override Cedar's fund-universe or missing-approval gates. My final action and system-use judgment are in [the memo](docs/decision-memo.md). The completed student [locked changed-input record](docs/validation-and-ai-use.md) is supported by [prediction](https://github.com/AndrewK6637/Project-3/commit/1cbd895) and [result](https://github.com/AndrewK6637/Project-3/commit/dede4da) commits.
