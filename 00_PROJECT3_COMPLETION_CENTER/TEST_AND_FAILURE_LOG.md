# Test and failure log

**December 8 student locked-record verification (read-only):** Inspected commits [6780ad1](https://github.com/AndrewK6637/Project-3/commit/6780ad1) and [71155c4](https://github.com/AndrewK6637/Project-3/commit/71155c4), plus `locked-input.json` and `outputs/locked-before.json`/`locked-after.json`. The first commit precedes the result commit. The input changes only `sleeve_weight` to 0.01. Both runner outputs use BASE $133.972736/share; weights change from 2% NVDA/75.0421% BIL to 1% NVDA/76.0421% BIL; overlay effect changes from -0.7677 to -0.3839 percentage points; authorization remains blocked. This was an inspection of the student's existing outputs, not a rerun of the graded experiment. No new automated tests were run for this documentation-only status update.

## December 8 guidance-aligned revision checks

`node scripts/guidance_aligned_september.mjs` produced a separate **$117.449821/share** research case while recalculating the unchanged original BASE **$133.972736/share**. `./.venv/Scripts/python.exe scripts/verify_guidance_aligned.py` independently reconstructed the revised DCF and matched to less than $0.00000001/share. After the final app copy and research panel, `./.venv/Scripts/python.exe -m pytest tests -q -p no:cacheprovider` returned **10 passed in 8.09 seconds on the final rerun**. The student graded locked experiment was not selected, predicted or run.

## December 8 checks

`./.venv/Scripts/python.exe -m pytest tests -q -p no:cacheprovider` returned **10 passed in 13.68 seconds**. `python tests/independent_finance.py` separately reproduced LOW/BASE/HIGH at $54.054478/$133.972736/$220.576526. The student-supplied downloaded AI proposal passed `src.ai_review.validate`; its accepted disposition selected LOW. These checks verify arithmetic and guarded flow, not economic probability or Purdue account provenance.

The first generic `python -m pytest` command used a parent Python environment without pytest and returned `No module named pytest`; rerunning with the repository's `.venv` resolved the environment selection. A public redacted evidence write initially failed because the `evidence/` folder did not exist; creating that folder and rerunning succeeded. Neither failure reflects a finance calculation or the student's graded locked experiment.

## December 8 app content follow-up

Added read-only December provisional cases and student-selected growth/beta rationale to the Valuation tab, while leaving the frozen DCF-to-Cedar stress unchanged. Clarified sidebar controls: sleeve weight and BIL one-time return recalculate; different comparison price/date fail closed. Updated the Streamlit test to require the 50/25/15/10/5% path and $132.19/share display. Executed `..\capstone_clean_venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider`: **10 passed in 15.89s**. No test failure or graded changed-input execution occurred.

## December 8 public requirement pass

Reopened the public capstone brief/checklist and strengthened app decision usefulness and operation guidance. Added the production mandate/date text, proposed two-part committee direction, AI review steps, allocation-weight table, and source/date/unit table. Ran `..\capstone_clean_venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider`: **10 passed in 14.88s** after updating the UI test to require the displayed mandate and both decisions. Headless browser screenshot showed the Overview at 1440px with readable cards and no red/blue disclaimer boxes. No financial formulas changed and no graded student experiment was performed.

## December 8 section navigation

Added Overview, Valuation, Portfolio impact, AI review, and Sources & methods tabs without changing finance or AI logic. Updated the UI integration test to assert all five labels. A local headless browser screenshot showed the tab row and readable controls. Executed `..\capstone_clean_venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider`: **10 passed in 14.78s**. No failures in this change.

## December 8 dashboard redesign

Replaced the default red/blue alert boxes and unfinished decision placeholders in `app.py` with a dark committee dashboard, an amber allocation block, valuation cards, a direct DCF-to-portfolio bridge, and a funded-allocation chart. Added `.streamlit/config.toml` for readable dark controls. Kept the AI provenance, quote validation, human disposition, selected-case logic, and fail-safe investment block. The first `pytest tests -q -p no:cacheprovider` run returned **9 passed, 1 failed**: the UI test still expected the old `st.warning` fixture banner after the banner became a caption. Updated that test to assert the new visible status/caption text, then reran the suite: **10 passed in 24.39s**. This was a presentation assertion failure, not a financial-calculation failure. A headless screenshot before the theme file exposed unreadable sidebar labels; the dark theme file addresses that contrast issue. A fully rendered post-theme screenshot was not captured reliably, so a live browser visual check remains useful.

## December 6 memo and source review

Executed `..\capstone_clean_venv\Scripts\python.exe runner.py --output outputs/local-baseline.json`: frozen low/base/high remained **$54.054478/$133.972736/$220.576526 per share**, base scenario selected, authorization **BLOCKED**. Executed `..\capstone_clean_venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider`: **10 passed in 7.81s**. No engineering failure occurred. Source review discovered a **documentation/date failure mode**: the $138.81 December 4 close was earlier than the SEC late-filing notice accepted at 16:45:13, so calling it a post-filing price would introduce look-ahead. Updated memo and provisional report to label it pre-filing; the arithmetic comparison is unchanged. Removed a fixed Yahoo adjusted-close figure that had drifted after later dividends. These were source-interpretation corrections, not production calculation changes or the student's graded locked experiment.

## December 6 student-selected beta 2.00 sensitivity

Executed a read-only in-memory September DCF beta change: beta **2.00** gave WACC **14.7268303%**, base value **$122.246094/share**; original beta **1.80** remained **13.7331572%/$133.972736**. Updated the separate December provisional script with a new `student_adopted_provisional_beta2` case while retaining every previous case. Executed `python scripts/provisional_valuation_2026_12_04.py`: previous student growth case **$144.26**, beta-2.00 case **$132.19**; other cases unchanged. Ran `..\capstone_clean_venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider`: **10 passed in 9.01s**. No failure occurred. The graded student changed-input experiment remains untouched.

## December 6 company-specific beta calculation

Executed `python scripts/company_beta_2026_09_01.py` successfully. It retrieved public NVDA and SPY adjusted closes through the September 1 cutoff and saved 105 paired two-year weekly returns plus longer windows to [the output](../outputs/company-beta-2026-09-01.json). Hand-coded two-year OLS slope **1.9753218498104685**; an independent `numpy.polyfit` on saved return pairs gave **1.9753218498104692**. Weighted two-/five-year estimate **2.006214291912643**. Read-only in-memory DCF sensitivity gave WACC **14.7577052%** and **$121.913750/share**, while the original beta 1.8 reproduced **13.7331572%/$133.972736**. Then ran `..\capstone_clean_venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider`: **10 passed in 8.63s**. No failure or correction occurred in this calculation. The graded locked student experiment remains untouched.

## Executed this session (2026-12-03)

From workspace root: `./capstone_clean_venv/Scripts/python.exe -m pytest fin439_capstone/tests -q -p no:cacheprovider` → **10 passed in 11.39 seconds**. This uses the already existing clean-environment venv, not a newly cloned repository. No test failed in this run. Earlier [validation](../docs/validation-and-ai-use.md) records a 2026-11-30 fresh-environment install, 10 passes, baseline reproduction and Streamlit health check; that historical report was not repeated as a fresh clone today.

The suite covers independent DCF arithmetic, value-to-sleeve flow, wrong scale/date/basis, invalid weights, authorization block and guarded AI paths; inspect [tests](../tests/test_integration.py). The low/base scenarios demonstrate a material changed valuation alters portfolio stress while authorization remains blocked. [Wrong-scale fixture](../tests/engineering_wrong_scale.json) is engineering evidence, not the student's graded changed-input experiment.

## Known historical diagnosis

The prior [validation record](../docs/validation-and-ai-use.md) reports a Streamlit/pandas dependency conflict repaired by aligned pinned versions, and a missing public Project 1 source-register file repaired from preserved local material. Those are prior reports, not failures newly observed here. Expected/actual traces and dates should be retained if they are used in a video.

## Still to verify

- Fresh **pushed clone** including setup, baseline, tests and app by a separate reviewer; record environment, command, first failure and correction or clean pass.
- Graded locked changed-input observation only after the student's AI-off prediction is committed and pushed. [Guide](LOCKED_EXPERIMENT_GUIDE.md).
- Test coverage is not evidence that the actual Cedar committee approved securities, risk limits, costs or trading.

## Fresh-clone failure and repair, 2026-12-03

Expected: cloned CPI snapshot checksum matches its metadata and Cedar baseline reproduces. Actual first clone: Git CRLF checkout changed the CSV bytes; SHA-256 differed, the signal failed validation, and Cedar status changed from `Not Known` to `Fail`. Diagnosis compared original, clone and recorded hashes. Added `.gitattributes` rule `data/raw/signals/*.csv -text` to preserve bytes. A second fresh clone matched the checksum, reproduced the checked-in baseline exactly as parsed JSON, and passed 10/10 tests. The clone used the existing clean Python environment, so dependency installation was not repeated. This matters because a reviewer otherwise sees a different committee status despite passing tests.

## December 6 adopted provisional growth path

Ran `python scripts/provisional_valuation_2026_12_04.py`: original low/base/high and governance stress remain $69.24/$117.60/$157.23/$75.33; new student-adopted 50/25/15/10/5% case is $144.26/share. Its explicit PV $1,306,391.419m + terminal PV $2,104,235.114m + bridge $78,495m, divided by 24,186m shares, reconciles to $144.262033. Historical app inputs and outputs were not changed.

First attempted `python -m pytest tests -q -p no:cacheprovider` with the workspace `.venv`; it failed before test collection because that environment lacks `pytest` (`No module named pytest`). Used the documented existing `capstone_clean_venv` instead: `..\capstone_clean_venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider` → **10 passed in 8.71 seconds**. This was an environment-selection issue, not a test or financial calculation failure. The student graded changed-input exercise remains untouched.

## December 6 WACC evidence and sensitivity

Read dated Treasury, Kroll, Damodaran and NVIDIA 10-Q sources; documented definition and cutoff limits in [WACC evidence review](../docs/wacc-evidence-review-2026-12-06.md). Executed a read-only Node calculation using `corporate/model.mjs` with WACC/terminal-growth overrides: the centered 13.7332%/3% cell is **$133.972736/share**; 12%/3% **$160.677576**; 15%/3% **$119.365549**. Beta what-ifs 1.52/1.80/1.88 yielded **$154.617587/$133.972736/$129.028680**. No original input or output was modified. This run is financial sensitivity evidence, not the student's graded locked experiment. No engineering test suite rerun was needed for documentation-only changes.
