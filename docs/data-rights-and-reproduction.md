# Market-data rights and reproduction | December 9, 2026

OpenAI Codex prepared this remediation after I stated that I have no separate Yahoo redistribution permission. I must review the final data and submission choices. This is educational analysis, not investment advice.

## What changed

The original Cedar research used Yahoo Finance adjusted monthly chart observations for BIL, IEF, LQD and VT, retrieved October 20, 2026. Source endpoints, fields, and retrieval timestamps are in `data/raw/price_metadata.json`. The tracked raw chart responses and `data/processed/prices.csv` have been removed from the current tree. The local files are ignored by Git and remain available in this workspace for verification; the historical locked experiment, screenshot, prediction and commits were not edited.

The published default app uses `data/processed/cedar_research_snapshot.json`, which holds only calculated research outputs: candidate weights, annual mean and volatility, decision gates, and dates. The app still executes the NVIDIA DCF and computes sleeve effects and authorization from those aggregate outputs. This **replays** the earlier Cedar research calculation; it does not claim to recompute the portfolio optimizer from monthly data on a clean checkout.

## Independent recalculation route

The separate company-beta output formerly included 264 weekly NVDA/SPY return pairs derived from Yahoo daily prices. Its public version now contains only aggregate regression statistics. A copy of the original output is retained outside the repository in `../fin439_private_evidence/company-beta-with-weekly-returns-2026-09-01.json`. The beta script now writes aggregate statistics only.

An analyst who lawfully obtains adjusted monthly observations can create a local, uncommitted CSV with header `Date,BIL,IEF,LQD,VT` and one row per calendar month from September 2021 through September 2026. The prices must be positive, use the same adjustment convention, and be aligned to the same month. Set `FIN439_LOCAL_PRICES_CSV` to the CSV path and `FIN439_RECOMPUTE_CEDAR=1`, then run `python runner.py`. The full Project 2 optimization and mandate workflow executes. If the source, adjusted-close convention or download vintage differs, report changed weights and returns as a new research version. Do not silently equate it with the locked Yahoo-based historical exercise.

The default snapshot exists so a stranger can run the integrated app without receiving a copy of market observations. It provides reproducible DCF, funding arithmetic, AI guard and decision-gate behavior, while the underlying monthly-price estimation cannot be independently reconstructed from the public package alone. This is a material limitation to explain in the memo and Video 2.

## Rights status and public history

Public viewing or downloading does not itself establish a redistribution license. [Yahoo's terms](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html) do not supply an identified permission for public repository redistribution here. The current-tree change does **not** erase old copies in the existing public Git history. The former repository must be treated as an unresolved exposure until its history is addressed through an authorized publication plan. Do not claim the current public URL is cleared merely because the new commit deletes files from the latest tree. No history was rewritten in this remediation.

The CPI vintage and NVIDIA SEC filing excerpt have separate provenance. [FRED labels CPIAUCSL public domain with citation requested](https://fred.stlouisfed.org/series/CPIAUCSL), and the [Bureau of Labor Statistics states its published data are public domain](https://www.bls.gov/opub/copyright-information.htm). The [SEC reuse FAQ](https://www.sec.gov/files/about/webmaster-faq.htm) permits reuse of public EDGAR filing content. These conclusions are specific to the identified series and filings; they do not imply that other FRED series or fund issuer materials have the same rights.

## December 10 history-cleanup update

I authorized Codex to remove the five Yahoo observation files and the original paired-return beta output from reachable Git history. Codex preserved a complete pre-cleanup Git bundle privately, rewrote the published `main` branch and three existing tags, then restored only the aggregate beta statistics. The locked input, outputs, prediction chronology, and baseline screenshot remain unchanged; their new commit links are in the validation record. The current branch and tags no longer contain the raw Yahoo series. However, an anonymous request using an old commit SHA still retrieved an old raw file from GitHub on December 10. The public repository is therefore **not fully purged**. See [the cleanup record](history-cleanup-2026-12-10.md).
