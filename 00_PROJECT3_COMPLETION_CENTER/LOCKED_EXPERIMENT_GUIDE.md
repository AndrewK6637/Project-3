# Locked changed-input experiment — student only

Authoritative requirements: [capstone brief](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/capstone-integrated-financial-analysis-system.md) and [student checklist](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/major-project-student-checklist.md). Follow the existing [AI-closed PowerShell procedure](../docs/locked-record-powershell.md) and [record instructions](../docs/locked-record-instructions.md). The graded prediction must be yours, AI-off, **committed and pushed before** the changed run. This guide provides no predicted numerical result and chooses no final experiment.

Possible input choices (select one yourself):

| Input to change | Component tested | Financial meaning | Evidence to capture |
|---|---|---|---|
| A corporate case's growth assumption | DCF → portfolio overlay | Tests how operating forecasts propagate to sleeve stress | Old/new input with units, frozen prediction, before/after outputs, result reconciliation. |
| Funding sleeve weight within allowed hypothetical range | Allocation → stress and policy gate | Tests weight arithmetic and funding consistency | Old/new weights, predicted direction, captured stress and gate. |
| Funding asset scenario return | Portfolio overlay versus direct contribution | Tests opportunity cost of displaced asset | Old/new return with period/unit, both contribution measures. |
| A source date or quote basis | Shared input guard | Tests whether stale/incompatible information fails safely | Old/new dated field, exact error/no-stale-output screen. |

**Personal procedure:** (1) close Codex and other generative AI; (2) choose one input; (3) record old/new values, units, as-of date, independent predicted corporate direction, portfolio direction and decision effect with reasoning; (4) commit and push that prediction to GitHub, save immutable SHA/link/timestamp; (5) only then run the changed application AI-free; (6) save raw before/after inputs, console and screen output; (7) compare expected versus actual, diagnose divergence honestly; (8) write your decision effect and sign/date the record in [validation](../docs/validation-and-ai-use.md). Keep this record **incomplete** until genuine evidence exists. Engineering fixtures do not substitute.
