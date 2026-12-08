# September guidance-aligned research sensitivity

**Status:** Codex research calculation, prepared December 8 from information available by the September 1, 2026 valuation cutoff. It is **not** a rewrite of Project 1, the student's graded locked experiment, a new central estimate chosen by the student, or a Cedar trade authorization. The frozen Project 1 low/base/high remain $54.05/$133.97/$220.58. Reproduce this separate case with `node scripts/guidance_aligned_september.mjs`; independently check it with `python scripts/verify_guidance_aligned.py`.

## Why these inputs changed

| Input | Frozen BASE | Separate research case | Basis and limitation |
|---|---:|---:|---|
| H2 FY27 gross margin | 74.00% | **72.684%** | [August management call](https://investor.nvidia.com/files/content_files/TRANSCRIPT_-NVIDIA-Corp-NVDA-US-Q2-2027-Earnings-Call-26-August-2026-5_00-PM-ET.pdf): Q3 74% ±0.5 point, Q4 71–72%. Weighted 108bn at 74% and 120bn at the 71.5% Q4 midpoint. Revenue inputs unchanged; Q4 revenue $120bn remains analyst estimate. |
| H2 operating expense | 10% revenue = $22.8bn | **$19.4bn = 8.509% revenue** | [August release](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Second-Quarter-Fiscal-2027/) guides ~$9.2bn Q3. Q4 **$10.2bn is Codex analyst extrapolation**, not company guidance. Split R&D/SG&A using H1 filing proportions. FY28–31 combined expense ratios 9/9.5/10/10% are judgmental fade back to the original level. |
| Risk-free / ERP convention | 4.79% 10-year / 5% ERP | **5.27% 20-year / 5% ERP** | [September 1 Treasury curve](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value=2026&type=daily_treasury_yield_curve); [Kroll ERP framework](https://www.kroll.com/en/reports/cost-of-capital/recommended-us-equity-risk-premium-and-corresponding-risk-free-rates) pairs its 5% ERP with the 20-year Treasury. This is a consistent convention, not proof of the true cost of equity. |
| Equity beta | 1.80 | **2.00** | Student-selected rounded estimate informed by [NVDA/SPY regression using only pre-cutoff observations](company-specific-beta-2026-09-01.md). Beta remains uncertain; later governance news was not put into the historical regression. |
| Diluted denominator | 24,100m cover shares + all 168m awards = 24,268m | **24,285m reported Q2 diluted weighted-average proxy** | [Q2 filing](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm) gives 24,190m weighted-average basic + 95m dilutive awards. This is definition-consistent but not an exact September 1 spot diluted count. |

The FY28–31 BASE growth path (40/25/15/10%), later gross margins (73/72/71/70%), 17% tax, working-capital days, 3.5% capex, 3% terminal growth, 30% terminal ROIC, debt spread, equity-asset haircuts and other-claims settlement timing are **held constant**, not newly validated. The $11.794bn other-claims amount itself is traceable to three Q2 filing liabilities, as [reconciled here](dcf-source-research-2026-12-08.md). A growth forecast remains an analyst judgment even when customer investment and management outlook support its direction.

## Before/after calculation

USD millions except shares (millions) and USD/share. Formula: `equity/share = [PV(explicit FCFF) + PV(terminal FCFF) + asset/debt bridge] / diluted shares`.

| Measure | Frozen Project 1 BASE | Guidance-aligned research |
|---|---:|---:|
| WACC | 13.7332% | **15.2065%** |
| PV explicit FCFF | $992,023m | **$963,625m** |
| PV terminal FCFF | $2,188,970m | **$1,818,387m** |
| Asset/debt bridge | $70,257m | **$70,257m** |
| Diluted shares proxy | 24,268m | **24,285m** |
| DCF per share | **$133.97** | **$117.45** |

The revised case is **$16.52/share lower** than the frozen BASE. It does not move toward the $217.44 September close. The discount-rate change is material; the opposing near-term gross-margin and expense changes should be evaluated separately rather than assumed to cancel reliably. Terminal PV is still **65.4% of operating value**, so this is not a precise fair-value estimate.

The 30% perpetual incremental ROIC is **not externally established**. Holding every other revised input fixed gives **$109.13/share at 15% ROIC**, **$113.29 at 20%**, **$117.45 at 30%**, and **$119.53 at 40%**. This is a sensitivity range, not evidence that any one perpetual return is most likely. It demonstrates the remaining model risk without tuning to market price.

`corporate/model.mjs` now accepts optional annual R&D and SG&A ratio paths for a separate input copy. With the original `corporate/inputs.json`, it uses the original constant ratios and reproduces every Project 1 valuation unchanged. [Machine-readable bridge](../outputs/guidance-aligned-september.json), [calculation](../scripts/guidance_aligned_september.mjs), and [independent Python verification](../scripts/verify_guidance_aligned.py) permit review without modifying the frozen inputs.

## Investment interpretation

This result reinforces use of the system for **research**, and supports continued **deferral of the proposed NVDA allocation** while the current valuation, reporting review and Cedar approvals remain unresolved. It does not imply that LOW $54.05 is a likely outcome: the accepted export-risk quote does not calibrate that severe joint stress, and the original $108bn Q3 guidance already excluded China data-center compute sales. A current December investment decision requires its own dated, source-consistent valuation and current market/portfolio evidence.
