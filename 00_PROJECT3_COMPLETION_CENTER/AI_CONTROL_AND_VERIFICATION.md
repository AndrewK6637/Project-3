# AI control and verification

The in-app [Purdue call and validation](../src/ai_review.py) interprets a dated filing excerpt and proposes a bounded risk-channel mapping. A valid, human accepted/corrected mapping selects an existing low DCF case that flows into portfolio stress; code, not AI, computes prices, weights and mandate gates. Rejected, malformed, contradictory or unavailable AI leaves base selected; AI cannot authorize NVDA. The [exact prompt](../docs/purdue-prompt.txt), [walkthrough](../docs/purdue-review-walkthrough.md) and [validation](../docs/validation-and-ai-use.md) describe the route.

| Contribution | Proposed | Evidence/verification | Disposition | Student still to do |
|---|---|---|---|---|
| OpenAI Codex development/draft work, reported 2026-11-30 | DCF integration, guards, prose | Independent [DCF script](../tests/independent_finance.py), [tests](TEST_AND_FAILURE_LOG.md), source comparison in validation | Engineering implementation retained; no student financial decision attributed | Review code, sources and final wording personally. Model/version was not exposed in prior record. |
| Purdue live filing interpretation | **No actual response on file** | Engineering [fixture](../tests/engineering_ai_fixture.json) tests mechanics only | Pending, no acceptance claimed | Use actual account/model, save dated raw output privately/redacted, compare exact quote and interpretation with filing, document accepted/rejected/corrected claim and screen effect. |
| Engineering fixture | Simulated mapping | Tests of accepted/corrected/rejected/invalid/unavailable paths | Development only | Do not present as live AI challenge. |

Potential independent challenge: ask whether the quoted filing sentence truly implies the proposed risk channel, whether it supports a numeric downside shock, whether later information leaks across the valuation cutoff, and whether a low case selected by AI changes any authorization gate. Record your own reasoning and disposition. No one may claim the student's review until it occurs.
