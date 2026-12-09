# Independent AI comparison | student judgment recorded; native evidence pending

## Comparable question and provenance

The exact [Purdue prompt](purdue-prompt.txt) asks whether NVIDIA's Q27 filing passage supports activating an **existing** low-case stress for analyst review. It requires one bounded channel, an exact quote and a rationale, and prohibits the AI from setting shock sizes or authorizing a trade. The [Purdue Studio screenshot](../evidence/purdue-genai-studio-screenshot-2026-12-08.png) identifies `gemma4:26b-a4b` on December 8, 2026. The [corrected Purdue review](../evidence/purdue-review-corrected-model-2026-12-09.json) records its `export_demand` proposal and the student's prior acceptance and challenge.

On **December 9, 2026**, I provided a response described as Gemini's and reported that its displayed model label was **`Hydrogen`** and that I ran it on **December 9, 2026**. The exact JSON is saved as [my supplied Gemini response](../evidence/gemini-response-user-provided-2026-12-09.json). `Hydrogen` is the label I reported, not a Codex-verified model identifier or version; no native Gemini screenshot/export is yet preserved. Codex did not generate the response and cannot independently authenticate its origin from the pasted text alone.

## Side-by-side result

| Check | Purdue GenAI Studio | User-provided Gemini response |
|---|---|---|
| Exposed model/date | `gemma4:26b-a4b`, 2026-12-08 | `Hydrogen` (student-reported displayed label), 2026-12-09 (student-reported interaction date) |
| Channel | `export_demand` | `human_review` |
| Exact quote | Q27 sentence on export controls reducing demand and helping competitors | Q27 sentence linking reduced demand to excess inventory or supply charges |
| Rationale | Demand language supports review of the existing export-demand stress | Passage spans demand and inventory-charge channels; a person should choose the primary mapping |
| Shock size | Neither response quantifies a financial shock | Neither response quantifies a financial shock |
| Trade authorization | Neither response authorizes a trade | Neither response authorizes a trade |

**Similarity:** Both identify the export-control passage as financially relevant, cite actual filing language, and avoid inventing a shock size or trade approval. **Difference:** Purdue selects a specific demand channel; Gemini treats the demand/inventory overlap as ambiguous and calls for human review. Both readings are defensible because the [SEC filing, risk-factor lines 1502-1504](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm) expressly discusses reduced demand and possible inventory charges. The filing does not establish which channel should dominate this model or calibrate the LOW scenario.

## Guard and financial effect checked by Codex

The saved Gemini JSON passed `src.ai_review.validate`: exact five-key schema, matching fingerprint and source ID, allowed channel, and a quote present in the frozen excerpt. An engineering call to `disposition(..., 'accept', ...)` for its `human_review` channel returned **no activated scenario**. Therefore, if used without a human correction to a specific supported channel, the app would retain **BASE $133.97/share** and about **-0.77 percentage point** hypothetical 2% sleeve contribution, with authorization **BLOCKED**. The saved Purdue acceptance selects **LOW $54.05/share** and about **-1.50 percentage points**, also **BLOCKED**. The valuation and sleeve differences arise from the application's fixed channel-to-scenario mapping, not from either AI calculating a new financial shock. These are Codex checks of the code and outputs, not an independent AI system's verification.

## Student judgment and disposition

On December 9, I chose to **retain `export_demand`** as the primary single-channel mapping. My reasoning, supplied in my own words, was:

> The excerpt establishes reduced demand from export controls as the primary causal trigger—occurring three times as the direct impact, with excess inventory explicitly framed as a downstream consequence ("Reduced demand due to export controls... lead to excess inventory"), making export_demand the more accurate single-channel classification rather than defaulting to human_review.

Codex checked the causal sequence against the Q27 excerpt and SEC filing: the text presents reduced demand before possible excess inventory or supply charges. The precise count of references to demand depends on whether "ability to serve demand" is counted, but the causal ordering supports my classification. I accept Gemini's warning that both channels are present, but I retain Purdue's `export_demand` mapping because it captures the upstream risk in this one-channel system. This keeps the existing LOW research stress; it does not claim that the filing measures that stress or authorize NVDA.

**Evidence limit:** The student reports that a screenshot shows the Gemini prompt, `Hydrogen` label and the beginning of the JSON response, but the image has not been accessible in this conversation or repository for direct inspection. Its horizontal crop would not independently prove the complete quote and rationale. The complete JSON above comes from the student's pasted response and was checked separately against the app guard. The historical Purdue review and Gemini JSON have not been changed to manufacture agreement.
