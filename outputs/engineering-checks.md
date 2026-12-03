# Engineering verification | separate from student locked record

| Check | Command / input | Observed |
|---|---|---|
| Independent DCF | `.venv\Scripts\python.exe tests/independent_finance.py` | Low/base/high $54.054478/$133.972736/$220.576526 per share; matched JS to < $0.00000001/share. [Detailed arithmetic](engineering-finance-audit.json). |
| Capstone integration, runner and Streamlit AppTest | `.venv\Scripts\python.exe -m pytest tests -q -p no:cacheprovider --basetemp tests/tmp_final1` | **10 passed**. Includes base→low on accepted fixture, correction, rejection, unsupported quote, missing response, unchanged authorization and no stale finance metrics after wrong-scale price. |
| Project 1 recovered source register | Isolated copy of public `inputs.json`, `model.mjs`, `test.mjs` plus `corporate/sources/register.json`; `node test.mjs` | **19 passed, 0 failed**. No prior submission checkout was modified. Temporary copy is ignored. |
| Project 2 inherited engine | `../fin439_project2_investment_management/.venv/Scripts/python.exe -m pytest tests/test_engine.py -q -p no:cacheprovider --basetemp outputs/pytest-capstone-review` in preserved Project 2 checkout | **29 passed**. |
| Wrong-scale cross-component failure | `python runner.py --input tests/engineering_wrong_scale.json` | `BLOCKED`, no valuation/stress output; Streamlit shows `INTEGRATION BLOCKED` and zero finance metrics. |
| BIL funding distinction | `tests/engineering_funding_return.json`, tested through AI-free runner | With BIL +1% one-time, NVDA contribution unchanged, overlay-minus-BIL lower by 0.02 percentage point. Fixture is engineering-only. |
| Fresh README environment | `python -m venv ../capstone_clean_venv`; `pip install -r requirements.txt`; `runner.py --output outputs/cold-readme-baseline.json`; `pytest tests -q` | Install succeeded; parsed cold-run JSON equals checked-in baseline; **10 passed** in clean environment. |
| Local server | Fresh environment `streamlit run app.py --server.headless true --server.port 8766`; `/_stcore/health` | Server started and health returned `ok`. Streamlit AppTest verifies visible baseline and invalid-input response; human browser/classmate review pending. |

These fixtures and commands are not the student's graded AI-closed changed-input prediction or run. No real Purdue call or human challenge is claimed.
