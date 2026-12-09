# Video 1 — AI build and challenge

**Rehearsal script, not an actual transcript. Maximum 6:00; aim for about 5:20.** Webcam on and readable screen. Read only the quoted speech. The bold cues tell you what to show. Use your own words where you disagree.

**Before recording:** Start the app with ` .\.venv\Scripts\python.exe -m streamlit run app.py ` from the repository. Open [the README](../README.md), [AI review code](../src/ai_review.py), [Q27 filing excerpt](../corporate/filing_excerpt.json), [signed app record](../evidence/purdue-review-app-default-2026-12-08.json), and [validation notes](../docs/validation-and-ai-use.md). Keep the app's saved review intact. **Resolve the model attribution conflict before claiming a model ID:** the [unedited Studio screenshot](../evidence/purdue-genai-studio-screenshot-2026-12-08.png) shows `gemma4:26b-a4b`, while the signed app record says `gpt-oss:120b`. Neither file has been changed. If unresolved when you record, use the truthful discrepancy line below; do not say the screenshot proves the app record's model ID.

## 0:00 — Live app and disclosures

**SHOW:** App on **Overview**, face visible. **SAY:** “OpenAI Codex helped build and test this integrated app and helped draft my documentation. I used Purdue GenAI Studio through a manual-paste prompt and reviewed its filing-risk response. The financial analysis and final decision are mine. This is educational work, not investment advice.”

**POINT:** Valuation, portfolio impact, and authorization summary. **SAY:** “I reused my NVIDIA DCF and Cedar portfolio model. The new connection takes a corporate valuation scenario into a hypothetical portfolio stress, then checks whether Cedar could actually authorize it.”

## 0:45 — Where AI enters the system

**SHOW:** [README](../README.md) reuse section, then [AI review code](../src/ai_review.py). Point to `prompt`, `validate`, and `disposition`. **SAY:** “The load-bearing AI task is reading a dated filing-risk excerpt and proposing which existing stress channel deserves analyst review. A plain calculation cannot decide whether the wording describes export demand, an inventory charge, no mapping, or human review. The AI cannot set a shock size or approve a trade.”

**SHOW:** [Q27 excerpt](../corporate/filing_excerpt.json) and the [exact prompt](../docs/purdue-prompt.txt). **SAY:** “The prompt gives the model a source ID, a fingerprint, the filing text, and a restricted JSON schema. It asks for an exact quote so I can compare the proposed mapping with the original filing.”

## 1:55 — Actual response and your challenge

**CLICK:** App **AI review** tab. Show the preloaded raw JSON, model/date field, quote check, and your signed disposition. **SAY:** “This is my previously completed Purdue manual-paste review, loaded from the saved record; the app did not generate it on launch. The response mapped Q27 to export demand. I checked that its quoted sentence appears in the source and that the fingerprint and source ID match. I accepted the qualitative mapping because the filing says export controls have hurt demand and could do so again.”

**POINT:** Your financial reasoning in the saved review. **SAY:** “My challenge was the size of the implication. The filing does not quantify the future loss. Accepting this mapping activates an existing LOW stress for analyst review; it does not prove that $54.05 is the right forecast or that a 75% stock decline is likely.”

**IF THE MODEL CONFLICT IS STILL UNRESOLVED, SAY:** “My Studio screenshot and signed app record disagree on the model name. I preserve both and do not claim that the screenshot verifies that field. I need to reconcile the session evidence before final submission.”

## 3:30 — Guardrails and effect

**SHOW:** `validate` and `disposition` in [AI review code](../src/ai_review.py), then the app's **Portfolio impact** tab. **SAY:** “The code checks the response structure, source identity, fingerprint, allowed channel, and exact quote. My disposition is a separate human step. A rejected or invalid response does not activate the LOW case. A service failure also leaves the deterministic app usable.”

**POINT:** LOW case, 2% hypothetical sleeve, and **BLOCKED**. **SAY:** “With my accepted review, the app selects the existing LOW DCF of $54.05 per share. Relative to the frozen $217.44 price, that is a 75.14% stock downside and a 1.50 percentage point direct contribution for a 2% sleeve. This is stress arithmetic, not a trade recommendation. NVDA remains outside Cedar's authorized fund universe.”

## 4:45 — Lesson and close

**SHOW:** [validation notes](../docs/validation-and-ai-use.md), including the saved AI response and limitations. **SAY:** “My main lesson is that AI can identify a relevant filed risk, but it cannot infer an exact revenue loss from qualitative text. I kept the source quote, the raw response, my review, and the code guard so the committee can see each step. I would revisit the stress after the delayed filing and investigation clarify the actual business effect.”

**After recording:** Save the actual video URL and an actual transcript. This file is a script, not evidence that the video was recorded.
