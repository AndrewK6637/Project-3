# Video 1 — AI build and challenge

**Maximum 6:00. Aim for about 5:00–5:30.** This is a rehearsal guide, not a transcript. Keep your face on camera. Use your own words. Practice once with a timer; shorten a sentence if you are approaching 6:00.

## Set up before pressing Record

1. Start the app and wait until **Overview** is fully visible. Leave the saved Purdue review and 2% sleeve unchanged.
2. Open [AI review code](../src/ai_review.py) in a second tab, positioned at `prompt` and `validate`. Open the [Purdue–Gemini comparison](../docs/independent-ai-comparison.md) in a third tab, positioned at its comparison table. You will use both tabs only at the end.
3. Keep this script on a second device or printed page if possible. **The route is app Overview → AI review → Portfolio impact → pre-opened code → pre-opened comparison.** No live searching or scrolling is needed.

## 1. Overview — no clicks yet

**Show:** Overview, with valuation, impact, and authorization visible.

**Say:** “OpenAI Codex helped build and test this app and draft documentation. I used Purdue GenAI Studio to review a filing-risk passage. The analysis and final decision are mine. This is educational work, not investment advice. My NVIDIA DCF feeds a hypothetical Cedar portfolio stress, and Cedar's mandate decides whether the sleeve could be authorized. Codex helped connect my earlier DCF and Cedar models. I kept valuation, portfolio effect, and authorization as separate steps because an attractive valuation does not make a stock eligible for Cedar.”

**Say:** “Project 1 supplied the DCF, and Project 2 supplied Cedar's allocation and mandate workflow. Project 3 connects them using a dollar-per-share value, price, dates, and scenario. A DCF change can move the modeled loss; the mandate still needs its own check.”

## 2. AI review — one app-tab click

**Click:** **AI review**. Point to the saved JSON, quote/source check, and your signed reason. The sidebar has **Export exact Purdue prompt**; point to it without downloading during the recording.

**Say:** “The prompt asked Purdue to classify the Q27 filing excerpt into a restricted risk channel and return an exact quote. It could not set a shock size or approve a trade. Purdue returned `export_demand`. I checked the quote, source ID, and fingerprint, then accepted that qualitative mapping. The filing connects export controls to reduced demand; that is why this channel is financially relevant. AI did well at finding a checkable passage, but it could not measure the revenue loss. The screenshot identifies `gemma4:26b-a4b`; the original app record had the wrong model label. I kept that original and a dated correction so the mistake remains visible. Accepting the mapping selects the existing LOW stress for research, not a forecast that $54.05 is likely.”

**Say:** “The passage also says reduced demand could cause inventory or supply charges. I treated demand as the upstream effect. That interpretation does not measure a revenue decline or justify the exact LOW DCF assumptions. LOW is a conditional stress.”

**Point:** The review guard or disposition shown on this tab.

**Say:** “The app checks the response structure, source ID, fingerprint, allowed channel, and exact quote. My decision to accept or reject is separate. A rejected, invalid, or unavailable response leaves BASE selected. This matters because a made-up quote or a service failure should not silently change the financial scenario. AI cannot override the mandate.”

## 3. Portfolio impact — one app-tab click

**Click:** **Portfolio impact**. Point to LOW, the 2% sleeve, and **BLOCKED**.

**Say:** “LOW is $54.05 against the frozen $217.44 price, about 75.14% downside for NVIDIA. A 2% direct sleeve contributes about negative 1.50 percentage points in this one-time stress. The app calculates that effect, but it does not claim Cedar currently owns the sleeve or that the other funds have the same return. NVIDIA is outside Cedar's four-fund universe, so the allocation remains blocked even if I change the DCF scenario. My locked 2%-to-1% sleeve test confirmed this separation: standalone DCF stayed fixed, the direct stress was roughly halved, and authorization stayed blocked. A sensitivity can move a number without changing the committee decision.”

**Say:** “Unreviewed BASE is $133.97 and about negative 0.77 point for the 2% sleeve. The review selects an existing scenario; it does not recalculate the DCF. The displaced BIL return is assumed zero here. Cedar's 5.50% annual mean is a separate measure, not an addition to this one-time stress.”

## 4. How AI was built in — one browser-tab switch

**Switch:** To the pre-opened [AI review code](../src/ai_review.py). Point to `prompt`, `validate`, and `disposition`; do not scroll through every line.

**Say:** “This is the AI component inside the submitted system. Codex helped implement it, but I had to decide the financial boundaries. The prompt asks for a classification, quote, and rationale from one dated filing passage. The validator rejects a changed source, wrong fingerprint, unsupported quote, or channel outside the approved list. The disposition function requires my written acceptance, correction, or rejection. Purdue's manual-paste route used this same prompt and guard; the app did not fabricate a live answer when it opened. The numerical DCF cases remain fixed analyst inputs. This design lets AI interpret language while keeping the arithmetic and investment approval under explicit controls.”

**Say:** “The fingerprint ties the response to the frozen Q27 excerpt, and the date guard protects the September cutoff. Those checks cannot prove the economic interpretation is right. That is why my signed review and explanation remain necessary.”

## 5. Independent AI comparison — one browser-tab switch

**Switch:** To the pre-positioned [comparison](../docs/independent-ai-comparison.md). Point to the two channels and your disposition.

**Say:** “I gave Gemini the same Q27 question. It returned `human_review` because the passage also mentions inventory charges. I retained `export_demand` because reduced demand is the direct effect of export controls, while excess inventory is a possible consequence. Gemini usefully exposed the competing reading. I accepted that warning, but I chose the upstream demand trigger in this one-channel model. Neither AI measured the size of the loss. A separate code check verified the arithmetic; comparing Purdue and Gemini tested the interpretation. I checked the filing and made the classification judgment myself. The practical lesson is to use AI as a proposal to challenge, with the source and my own decision visible.”

**Say:** “Both responses passed source and quote checks. Gemini's `human_review` alone would leave BASE and about negative 0.77 point; my accepted Purdue mapping selects LOW and about negative 1.50 points. Authorization stays blocked either way. The disagreement changes the research stress, not Cedar's permission.”

**After recording:** Save the real video link and correct the transcript against what you actually said. Do not submit this guide as a transcript.
