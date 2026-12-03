# Student-only AI-closed locked run

The code and empty record are ready. **Do not use the engineering fixture as the graded change.** The Week 15 fresh-case exercise is separate.

1. When you are ready, close Codex and all generative AI. Choose one material input yourself. Do not use any AI to choose, tune, predict, interpret or revise that input.
2. In `docs/validation-and-ai-use.md`, write old/new values and units, as-of date, timestamp, finance rationale, expected direction through corporate valuation, Cedar stress and action. Preserve the original wording.
3. Commit and **push that prediction before any changed-input run**. Save the commit SHA and GitHub link in the record.
4. With AI disabled, run baseline only if needed: `python runner.py --output outputs/locked-before.json`. Prepare a JSON with exactly one changed input. Generic command: `python runner.py --input <YOUR_SINGLE_INPUT_JSON> --output outputs/locked-after.json`. The runner accepts one of `sleeve_weight`, `funding_asset_scenario_return`, `price_override`, `price_date_override`, or one numeric corporate path with `{"path":"<SECTION.FIELD>","old":<OLD>,"new":<NEW>}`. Corporate sections are `operating`, `capital`, and `cases`; the old value must match the frozen baseline. Value/date contract failures are valid observed outcomes. Do not execute your selected changed input before step 3.
5. Preserve both outputs and reconcile the action effect yourself. Do not overwrite prediction or outputs. Commit and push the result. Then you may invite Codex to link and format references without rewriting your independent record.

The Project-3 remote is configured and initial commits are pushed. Push your own frozen prediction with `git push origin main` before the changed run. For subsequent frozen commits: `git push origin main`. Verify the SHA and public/private instructional-team access in GitHub before execution.
