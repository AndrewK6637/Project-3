# Video 1 — AI build and challenge

**Maximum 6:00. Aim for 4–5 minutes.** This is a rehearsal guide, not a transcript. Keep your face on camera. Use your own words.

## Set up before pressing Record

1. Start the app and wait until **Overview** is fully visible. Leave the saved Purdue review and 2% sleeve unchanged.
2. In one other browser tab, open the [Purdue–Gemini comparison](../docs/independent-ai-comparison.md) and position it at the comparison table. You will switch to it once, near the end.
3. Keep this script on a second device or printed page if possible. **On screen, you only need the app and that one comparison tab.**

## 1. Overview — no clicks yet

**Show:** Overview, with valuation, impact, and authorization visible.

**Say:** “OpenAI Codex helped build and test this app and draft documentation. I used Purdue GenAI Studio to review a filing-risk passage. The analysis and final decision are mine. This is educational work, not investment advice. My NVIDIA DCF feeds a hypothetical Cedar portfolio stress, and Cedar's mandate decides whether the sleeve could be authorized. Codex helped connect my earlier DCF and Cedar models. I kept valuation, portfolio effect, and authorization as separate steps because an attractive valuation does not make a stock eligible for Cedar.”

## 2. AI review — one app-tab click

**Click:** **AI review**. Point to the saved JSON, quote/source check, and your signed reason. The sidebar has **Export exact Purdue prompt**; point to it without downloading during the recording.

**Say:** “The prompt asked Purdue to classify the Q27 filing excerpt into a restricted risk channel and return an exact quote. It could not set a shock size or approve a trade. Purdue returned `export_demand`. I checked the quote, source ID, and fingerprint, then accepted that qualitative mapping. The filing connects export controls to reduced demand; that is why this channel is financially relevant. AI did well at finding a checkable passage, but it could not measure the revenue loss. The screenshot identifies `gemma4:26b-a4b`; the original app record had the wrong model label. I kept that original and a dated correction so the mistake remains visible. Accepting the mapping selects the existing LOW stress for research, not a forecast that $54.05 is likely.”

**Point:** The review guard or disposition shown on this tab.

**Say:** “The app checks the response structure, source ID, fingerprint, allowed channel, and exact quote. My decision to accept or reject is separate. A rejected, invalid, or unavailable response leaves BASE selected. This matters because a made-up quote or a service failure should not silently change the financial scenario. AI cannot override the mandate.”

## 3. Portfolio impact — one app-tab click

**Click:** **Portfolio impact**. Point to LOW, the 2% sleeve, and **BLOCKED**.

**Say:** “LOW is $54.05 against the frozen $217.44 price, about 75.14% downside for NVIDIA. A 2% direct sleeve contributes about negative 1.50 percentage points in this one-time stress. The app calculates that effect, but it does not claim Cedar currently owns the sleeve or that the other funds have the same return. NVIDIA is outside Cedar's four-fund universe, so the allocation remains blocked even if I change the DCF scenario.”

## 4. Independent AI comparison — one browser-tab switch

**Switch:** To the pre-positioned [comparison](../docs/independent-ai-comparison.md). Point to the two channels and your disposition.

**Say:** “I gave Gemini the same Q27 question. It returned `human_review` because the passage also mentions inventory charges. I retained `export_demand` because reduced demand is the direct effect of export controls, while excess inventory is a possible consequence. Gemini usefully exposed the competing reading. I accepted that warning, but I chose the upstream demand trigger in this one-channel model. Neither AI measured the size of the loss, and a Codex arithmetic check is not a second independent AI review. I checked the filing and made the classification judgment myself. The practical lesson is to use AI as a proposal to challenge, with the source and my own decision visible.”

**After recording:** Save the real video link and correct the transcript against what you actually said. Do not submit this guide as a transcript.
