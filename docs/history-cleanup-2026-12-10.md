# Yahoo history cleanup | December 10, 2026

I authorized Codex to address the Yahoo redistribution issue in this public repository. Yahoo Finance [states that its displayed data must not be redistributed](https://help.yahoo.com/kb/account/SLN2310.html). The earlier public commits contained downloaded chart responses and derived price observations.

Codex created and verified a complete Git bundle outside this repository at `../fin439_private_evidence/project3_before_yahoo_history_cleanup_2026-12-10.bundle`. It then used `git-filter-repo` 2.47.0 in a separate clone to remove these paths from reachable history:

- `data/raw/BIL_monthly.json`, `data/raw/IEF_monthly.json`, `data/raw/LQD_monthly.json`, and `data/raw/VT_monthly.json`
- `data/processed/prices.csv`
- `outputs/company-beta-2026-09-01.json`, whose former version included paired weekly returns

Codex restored only the current aggregate beta statistics to `outputs/company-beta-2026-09-01.json`, with no paired observations. The source register and retrieval information remain, so a reader can obtain data lawfully and rerun the full Cedar model locally using the method in [data rights and reproduction](data-rights-and-reproduction.md). The default public app uses the aggregate Cedar snapshot.

The rewrite changed commit IDs, not the historical order or the locked experiment files. The prediction commit is now [`1cbd895`](https://github.com/AndrewK6637/Project-3/commit/1cbd895), and the result commit is now [`dede4da`](https://github.com/AndrewK6637/Project-3/commit/dede4da). Their original pre-cleanup SHA values and full evidence remain in the private bundle. Codex checked identical SHA-256 hashes for `locked-input.json`, `outputs/locked-before.json`, `outputs/locked-after.json`, and `evidence/locked-experiment/baseline_2pct.png`. The rewritten checkout passed **10/10 tests**, and `runner.py` produced parsed JSON exactly equal to `outputs/baseline.json`.

Codex force-updated the public `main` branch and the three existing submission tags with a lease check. The reachable branch and tag histories no longer include the five raw-series paths or the former paired-return beta blob. The beta path now contains only aggregate statistics in the new cleanup commit. **This does not fully purge GitHub's host-side cache:** on December 10 an anonymous request to an old commit SHA still returned one former raw Yahoo file. [GitHub's history-removal guidance](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository) explains that cached commit views, pull-request refs, forks, and clones may survive a force push. A GitHub Support request may be needed to purge the old cached view; GitHub states that it decides which cases qualify for that assistance. I cannot claim the old public copy is gone until an anonymous request to that old URL fails and GitHub confirms any necessary cache cleanup.

Do not merge an old local branch or clone into the rewritten `main`: that could reintroduce the removed blobs. Use a fresh clone or rebase independent work onto the new branch. The private bundle is retained to preserve grading and validation evidence, not for public redistribution.
