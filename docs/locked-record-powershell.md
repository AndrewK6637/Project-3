# Student-only PowerShell checklist | close Codex and all generative AI first

This is a command scaffold. **You** choose the exact material input, values, units, prediction, rationale and interpretation. No engineering fixture is the graded change. Follow the course timing for your capstone locked record; Week 15's separate formative case cannot substitute.

```powershell
# Open PowerShell in your cloned Project-3 repository first.
git config --local user.name "<YOUR NAME>"
git config --local user.email "<YOUR EMAIL>"
git remote -v
# Confirm origin points to your Project-3 repository before the graded exercise.
```

Before the changed run, write your own prediction in the empty section of `docs/validation-and-ai-use.md`: timestamp, as-of, exact old/new values and units, why you expect each component and the action to move. Then **commit and push that prediction before execution**:

```powershell
git add docs/validation-and-ai-use.md
git commit -m "Freeze my AI-closed changed-input prediction"
git push origin main
git rev-parse HEAD
# Save that SHA and its GitHub commit link in your record. Verify GitHub shows it.
```

Only after that freeze, run the deterministic baseline and your single-input JSON with AI disabled:

```powershell
.\.venv\Scripts\python.exe runner.py --output outputs/locked-before.json
.\.venv\Scripts\python.exe runner.py --input <YOUR_SINGLE_INPUT_JSON> --output outputs/locked-after.json
git add outputs/locked-before.json outputs/locked-after.json docs/validation-and-ai-use.md
git commit -m "Preserve my AI-closed changed-input result and reconciliation"
git push origin main
```

Preserve the original prediction and outputs. Reconcile directions and decision effect yourself. The runner performs no AI call. Its input format is explained in [locked-record instructions](locked-record-instructions.md); these commands deliberately leave the selected input and prediction blank.
