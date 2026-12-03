# Test and failure log

## Executed this session (2026-12-03)

From workspace root: `./capstone_clean_venv/Scripts/python.exe -m pytest fin439_capstone/tests -q -p no:cacheprovider` → **10 passed in 11.39 seconds**. This uses the already existing clean-environment venv, not a newly cloned repository. No test failed in this run. Earlier [validation](../docs/validation-and-ai-use.md) records a 2026-11-30 fresh-environment install, 10 passes, baseline reproduction and Streamlit health check; that historical report was not repeated as a fresh clone today.

The suite covers independent DCF arithmetic, value-to-sleeve flow, wrong scale/date/basis, invalid weights, authorization block and guarded AI paths; inspect [tests](../tests/test_integration.py). The low/base scenarios demonstrate a material changed valuation alters portfolio stress while authorization remains blocked. [Wrong-scale fixture](../tests/engineering_wrong_scale.json) is engineering evidence, not the student's graded changed-input experiment.

## Known historical diagnosis

The prior [validation record](../docs/validation-and-ai-use.md) reports a Streamlit/pandas dependency conflict repaired by aligned pinned versions, and a missing public Project 1 source-register file repaired from preserved local material. Those are prior reports, not failures newly observed here. Expected/actual traces and dates should be retained if they are used in a video.

## Still to verify

- Fresh **pushed clone** including setup, baseline, tests and app by a separate reviewer; record environment, command, first failure and correction or clean pass.
- Graded locked changed-input observation only after the student's AI-off prediction is committed and pushed. [Guide](LOCKED_EXPERIMENT_GUIDE.md).
- Test coverage is not evidence that the actual Cedar committee approved securities, risk limits, costs or trading.

## Fresh-clone failure and repair, 2026-12-03

Expected: cloned CPI snapshot checksum matches its metadata and Cedar baseline reproduces. Actual first clone: Git CRLF checkout changed the CSV bytes; SHA-256 differed, the signal failed validation, and Cedar status changed from `Not Known` to `Fail`. Diagnosis compared original, clone and recorded hashes. Added `.gitattributes` rule `data/raw/signals/*.csv -text` to preserve bytes. A second fresh clone matched the checksum, reproduced the checked-in baseline exactly as parsed JSON, and passed 10/10 tests. The clone used the existing clean Python environment, so dependency installation was not repeated. This matters because a reviewer otherwise sees a different committee status despite passing tests.
