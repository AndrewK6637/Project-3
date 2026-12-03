OpenAI Codex prepared this workflow; Purdue GenAI Studio use and the student's actual challenge are pending.
The financial analysis and final decisions belong to the student. This is educational work, not investment advice.

# Purdue filing-risk review | student walkthrough

The [exact exported prompt](purdue-prompt.txt) is generated from `src/ai_review.py::prompt` and `corporate/filing_excerpt.json`; the in-app **1. Export exact Purdue prompt** button is the authoritative current copy. The text asks Purdue to assess relevance to an existing low case using one of four allowed channels and an exact quote. It never requests a shock size or investment action.

1. Start `streamlit run app.py`. On the committee screen, note selected **BASE**, $133.97/share, −0.77% one-time overlay difference and **BLOCKED** authorization. Open the source excerpt and trace its Q2 FY2027 10-Q publication date.
2. In the sidebar click **1. Export exact Purdue prompt**. For API use, privately set `GENAI_API_KEY` and `GENAI_MODEL_ID` in your shell, then click **2. Call Purdue GenAI Studio** and choose **Purdue live**. Never enter a key into the app, chat or repository. If API access fails, use the exported prompt in Purdue's permitted manual interface, paste its **raw** JSON into **3. Raw model JSON**, and choose **Purdue manual paste**.
3. Enter the actual model ID and response date in **4**. Inspect the exact quote, source ID, channel and rationale. Compare its causal claim with the filing and the low-case revenue/margin/inventory drivers. In **6**, write your own specific challenge and why you accept, correct or reject it; a quote match alone is not a semantic check.
4. Choose **5. Your disposition**. **Accept** retains its channel. **Correct** reveals a corrected-channel selector and requires a substantive note; select the channel you can defend. **Reject** leaves base selected. Enter your reviewer identity in **7**. A relevant accepted/corrected mapping switches the selected DCF and sleeve math to low; no mapping, rejection, invalid quote or missing response leaves base. The Cedar authorization block always remains.
5. Download **Save actual review record** when available. Preserve the raw response, model/date, prompt, your challenge, the before/after committee screen and your disposition in a private evidence copy, then add redacted references to `docs/validation-and-ai-use.md`. A file tagged **Engineering fixture** cannot be downloaded as an actual review record and is never a live Purdue call.

If you challenge the output in Video 1, show the genuine raw claim, the filed passage, your independent check, your disposition and exactly what changed in the selected stress. Leave personal reflection blank until you perform it.
