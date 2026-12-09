# Video 1 — AI build and challenge

**Rehearsal script, not an actual transcript. Maximum 6:00; aim for about 5:20.** Webcam on and readable screen. Read only the quoted speech. The bold cues tell you what to show. Use your own words where you disagree.

**Before recording:** Start the app with ` .\.venv\Scripts\python.exe -m streamlit run app.py ` from the repository. Open [the README](../README.md), [AI review code](../src/ai_review.py), [Q27 filing excerpt](../corporate/filing_excerpt.json), [corrected app record](../evidence/purdue-review-corrected-model-2026-12-09.json), and [validation notes](../docs/validation-and-ai-use.md). Keep the app's saved review intact. **The attribution was corrected on December 9 after my confirmation:** the [unedited Studio screenshot](../evidence/purdue-genai-studio-screenshot-2026-12-08.png) shows `gemma4:26b-a4b`, while the signed app record says `gpt-oss:120b`. The original files remain unchanged; show the corrected record and explain why the original app record used the wrong ID.

## 0:00 — Live app and disclosures

**SHOW:** App on **Overview**, face visible. **SAY:** “OpenAI Codex helped build and test this integrated app and helped draft my documentation. I used Purdue GenAI Studio through a manual-paste prompt and reviewed its filing-risk response. The financial analysis and final decision are mine. This is educational work, not investment advice.”

**POINT:** Valuation, portfolio impact, and authorization summary. **SAY:** “I reused my NVIDIA DCF and Cedar portfolio model. The new connection takes a corporate valuation scenario into a hypothetical portfolio stress, then checks whether Cedar could actually authorize it.”

## 0:45 — Where AI enters the system

**SHOW:** [README](../README.md) reuse section, then [AI review code](../src/ai_review.py). Point to `prompt`, `validate`, and `disposition`. **SAY:** “The load-bearing AI task is reading a dated filing-risk excerpt and proposing which existing stress channel deserves analyst review. A plain calculation cannot decide whether the wording describes export demand, an inventory charge, no mapping, or human review. The AI cannot set a shock size or approve a trade.”

**SHOW:** [Q27 excerpt](../corporate/filing_excerpt.json) and the [exact prompt](../docs/purdue-prompt.txt). **SAY:** “The prompt gives the model a source ID, a fingerprint, the filing text, and a restricted JSON schema. It asks for an exact quote so I can compare the proposed mapping with the original filing.”

## 1:55 — Actual response and your challenge

**CLICK:** App **AI review** tab. Show the preloaded raw JSON, model/date field, quote check, and your signed disposition. **SAY:** “This is my previously completed Purdue manual-paste review, loaded from the saved record; the app did not generate it on launch. The response mapped Q27 to export demand. I checked that its quoted sentence appears in the source and that the fingerprint and source ID match. I accepted the qualitative mapping because the filing says export controls have hurt demand and could do so again.”

**POINT:** Your financial reasoning in the saved review. Explain that the screenshot identifies `gemma4:26b-a4b`, the original app record mislabeled the model, and the dated corrected record preserves both pieces of evidence. **SAY:** “My challenge was the size of the implication. The filing does not quantify the future loss. Accepting this mapping activates an existing LOW stress for analyst review; it does not prove that $54.05 is the right forecast or that a 75% stock decline is likely.”


## 3:30 — Guardrails and effect

**SHOW:** `validate` and `disposition` in [AI review code](../src/ai_review.py), then the app's **Portfolio impact** tab. **SAY:** “The code checks the response structure, source identity, fingerprint, allowed channel, and exact quote. My disposition is a separate human step. A rejected or invalid response does not activate the LOW case. A service failure also leaves the deterministic app usable.”

**POINT:** LOW case, 2% hypothetical sleeve, and **BLOCKED**. **SAY:** “With my accepted review, the app selects the existing LOW DCF of $54.05 per share. Relative to the frozen $217.44 price, that is a 75.14% stock downside and a 1.50 percentage point direct contribution for a 2% sleeve. This is stress arithmetic, not a trade recommendation. NVDA remains outside Cedar's authorized fund universe.”

## 4:45 — Lesson and close

**SHOW:** [independent AI comparison](../docs/independent-ai-comparison.md), then [validation notes](../docs/validation-and-ai-use.md). **SAY:** "I gave the same Q27 question to Gemini. It returned `human_review` because the passage mentions inventory charges as well as demand. I retained `export_demand` because reduced demand is the direct effect described and inventory is a possible consequence. This is my judgment, not a second shock estimate. AI helped identify a competing reading, but neither system measured the loss. I preserved the prompts, responses, my review, and the code guard."

**After recording:** Save the actual video URL and an actual transcript. This file is a script, not evidence that the video was recorded.
