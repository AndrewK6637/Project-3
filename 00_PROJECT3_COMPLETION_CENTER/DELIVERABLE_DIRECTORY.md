**December 9 attribution update:** I confirmed that the [Purdue screenshot](../evidence/purdue-genai-studio-screenshot-2026-12-08.png) shows the response pasted into the app. It identifies `gemma4:26b-a4b`. The [corrected app record](../evidence/purdue-review-corrected-model-2026-12-09.json) uses that model ID; the original `gpt-oss:120b` record remains preserved. Older discrepancy instructions below describe the prior state and are superseded by this update. The independent two-system comparison remains a separate requirement.

# Deliverable directory

**Purdue evidence:** [Studio screenshot](../evidence/purdue-genai-studio-screenshot-2026-12-08.png) is included unchanged. Its visible model name conflicts with the [signed review](../evidence/purdue-review-app-default-2026-12-08.json); student reconciliation is pending.

**Latest evidence:** The signed Purdue review is [loaded in the app](../evidence/purdue-review-app-default-2026-12-08.json), and the student's [locked record](../docs/validation-and-ai-use.md) has been completed with [before](../outputs/locked-before.json) and [after](../outputs/locked-after.json) outputs. Independent Studio session provenance, final memo review, videos and submission remain open. Older row wording below is superseded where it says the locked record is pending.

Local capstone [brief](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/capstone-integrated-financial-analysis-system.md) and [checklist](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/major-project-student-checklist.md) govern. GitHub URLs and videos remain pending.

| Artifact / purpose | Exact local path | Status / remaining work |
|---|---|---|
| Integrated Python app | [app.py](../app.py) | Local code/tests present; fresh pushed-clone review pending. |
| README and dependency/setup instructions | [README.md](../README.md), [requirements.txt](../requirements.txt), [.env.example](../.env.example) | Present; placeholder clone URL and external cold-run pending. |
| Financial inputs/source register | [inputs](../corporate/inputs.json), [register](../corporate/sources/register.json), [mandate](../config/mandate.json) | Present; analyst judgments need student support. |
| Visible executed output | [baseline](../outputs/baseline.md), [JSON](../outputs/baseline.json) | Present locally; GitHub link pending. |
| Decision memo | [docs/decision-memo.md](../docs/decision-memo.md) | Student reviewed the written two-part recommendation; defend it in Video 3 and reconcile final AI model attribution. |
| Validation/AI-use and locked record | [docs/validation-and-ai-use.md](../docs/validation-and-ai-use.md), [input](../locked-input.json), [before](../outputs/locked-before.json), [after](../outputs/locked-after.json), [baseline screenshot](../evidence/locked-experiment/baseline_2pct.png), [Studio screenshot](../evidence/purdue-genai-studio-screenshot-2026-12-08.png) | Student locked record complete; Studio model attribution conflict and final document review remain. |
| Launch-post draft (~800 words) | [docs/launch-post.md](../docs/launch-post.md) | Student-reviewed 786-word draft; model attribution disclosure may need final reconciliation. Publishing is optional. |
| Manifest | [docs/submission-manifest.csv](../docs/submission-manifest.csv) | 14 rows drafted; all external URLs/access metadata pending. |
| Video 1, AI build/challenge, ≤6:00 | YouTube URL to be entered in manifest | Student recording, transcript and access pending. |
| Video 2, technical overview, ≤10:00 | YouTube URL to be entered in manifest | Student recording, transcript and access pending. |
| Video 3, live-app committee opening, ≤8:00 | YouTube URL to be entered in manifest | Student recording, transcript and access pending. |
| Genuine transcripts | `docs/transcript-video-1.txt`, `-2.txt`, `-3.txt` | Do not create before recordings; student captures/corrects. |
| Repository and frozen commit | Student GitHub URL in manifest | Initial repository pushed; student checks instructor access and later final freeze. |
| Brightspace attachments/receipt | External submission | Student action pending. |
| Partner/cold reviewer evidence | [validation](../docs/validation-and-ai-use.md) | Optional reviewer evidence pending; do not invent. |

Edition A/B and Research-Evolution are explicitly **not submitted** for the capstone. No PDF memo is required: the checklist specifies Markdown in `docs/`.
