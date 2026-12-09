# AI control and verification

**Studio screenshot added:** [Unedited screenshot](../evidence/purdue-genai-studio-screenshot-2026-12-08.png) shows the Q27 prompt and `export_demand` response in Purdue GenAI Studio. It visibly names **`gemma4:26b-a4b`**, while the downloaded app review records **`gpt-oss:120b`**. The original files remain unchanged. Treat the model ID and exact-session match as **unresolved** until the student checks Studio history or provides the matching original-session capture. Do not present the screenshot as proof of the `gpt-oss:120b` attribution.

**December 8 update:** The student reports using Purdue GenAI Studio `gpt-oss:120b` on 2026-12-08, pasting its raw JSON into the app, checking the filing and accepting `export_demand`. The downloaded original is backed up privately outside the public repository in `fin439_private_evidence/ai-review-record-original-2026-12-08.json` (workspace parent). The [public redacted derivative](../evidence/ai-review-record-redacted-2026-12-08.json) removes the reviewer's name. Original SHA-256: `211B59EB1C15EAD8DBCC7FE45AA44EF87586CB6DF00673FB4C320CE8CEC32FD1`. The app record cannot independently authenticate a Purdue Studio session; retain a private Studio screenshot or chat export, without secrets. [DCF audit](../docs/dcf-audit-2026-12-08.md) explains why the filing supports the channel without quantifying LOW.

| December 8 contribution | Proposed | Evidence/verification | Disposition | Still needed |
|---|---|---|---|---|
| Student-reported Purdue manual response | `export_demand` from Q27 exact quote | Redacted signed record; production quote/metadata guard passed; [SEC filing](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm) supports qualitative channel. Student explicitly challenged unknown magnitude. [Studio screenshot](../evidence/purdue-genai-studio-screenshot-2026-12-08.png) shows the response but a different model name. | Accepted as existing severe stress; LOW $54.05, −1.50 pp direct sleeve impact, authorization blocked. | Resolve model attribution and explain that LOW is not a calibrated forecast. |


The in-app [Purdue call and validation](../src/ai_review.py) interprets a dated filing excerpt and proposes a bounded risk-channel mapping. A valid, human accepted/corrected mapping selects an existing low DCF case that flows into portfolio stress; code, not AI, computes prices, weights and mandate gates. Rejected, malformed, contradictory or unavailable AI leaves base selected; AI cannot authorize NVDA. The [exact prompt](../docs/purdue-prompt.txt), [walkthrough](../docs/purdue-review-walkthrough.md) and [validation](../docs/validation-and-ai-use.md) describe the route.

| Contribution | Proposed | Evidence/verification | Disposition | Student still to do |
|---|---|---|---|---|
| OpenAI Codex development/draft work, reported 2026-11-30 | DCF integration, guards, prose | Independent [DCF script](../tests/independent_finance.py), [tests](TEST_AND_FAILURE_LOG.md), source comparison in validation | Engineering implementation retained; no student financial decision attributed | Review code, sources and final wording personally. Model/version was not exposed in prior record. |
| Engineering fixture | Simulated mapping | Tests of accepted/corrected/rejected/invalid/unavailable paths | Development only | Do not present as live AI challenge. |

Potential independent challenge: ask whether the quoted filing sentence truly implies the proposed risk channel, whether it supports a numeric downside shock, whether later information leaks across the valuation cutoff, and whether a low case selected by AI changes any authorization gate. Record your own reasoning and disposition. No one may claim the student's review until it occurs.
