OpenAI Codex prepared this provisional calculation from cited public sources and stated analyst assumptions; Purdue GenAI Studio did not produce or verify it.
The student must review the analysis and owns any final financial decision. This is educational work, not investment advice.

# Provisional NVIDIA DCF | December 4, 2026 information cutoff

**Separate analysis.** This is not a revision of the executed September 1 capstone baseline ($54.05/$133.97/$220.58 per share). It is an analyst sensitivity built after the December reporting developments. Do not substitute these values into the original app or present them as its output. [Reproducible calculation](../scripts/provisional_valuation_2026_12_04.py) · [full output and intermediate values](../outputs/provisional-valuation-2026-12-04.json).

| Case | Provisional USD/share | Versus Dec. 4 close $138.81 | WACC | Terminal PV / operating EV |
|---|---:|---:|---:|---:|
| Low | $69.24 | −50.12% | 15.993% | 51.8% |
| Base | $117.60 | −15.28% | 13.993% | 60.5% |
| High | $157.23 | +13.27% | 12.993% | 64.1% |
| Student-requested 70% growth-cut research stress | $75.33 | −45.73% | 13.993% | 53.4% |
| **Student-adopted provisional December growth path** | **$144.26** | **+3.93%** | **13.993%** | **61.7%** |

The **base is a provisional scenario, not a certified fair value or a trade target**. The wide range, delayed 10-Q, unaudited Q3 balance sheet, and substantial terminal value make a precise “right price” indefensible. The last available [unadjusted close](https://finance.yahoo.com/quote/NVDA/history/) used for comparison and WACC weights is $138.81 on December 4; it is *not* an input used to force the DCF result. Market data should be verified again before any presentation or trade.

## Dated evidence and what it supports

- [November 17 NVIDIA Q3 FY2027 release](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/): Q3 revenue $115.844bn and Q4 guidance $130bn ±3%; Q4 GAAP gross margin 71–72%, operating expense about $11bn; FY2027 tax guidance 16–18% excluding discrete items. Q4 guide does not validate five later annual forecasts.
- [November 17 SEC-furnished supplemental financial information](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000088/supplementalfinancialinfor.htm): nine-month FY2027 revenue $293.681bn; Q3 D&A $1.254bn, property/intangible spending $4.422bn; October 25 cash, securities, debt and diluted weighted-average shares. The company labels this information **unaudited**. It does not provide a December 4 balance sheet or period-end diluted share count.
- [December 4 NVIDIA NT 10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm): delayed quarterly filing, ongoing board investigation, material ICFR weaknesses, and management/auditor control conclusions that should no longer be relied upon. NVIDIA says those weaknesses did not cause a misstatement of previously issued historical consolidated statements. No arbitrary “scandal discount” is applied; WACC, operating margin and working-capital sensitivities show uncertainty explicitly.
- [U.S. Treasury daily yield curve](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value=2026&type=daily_treasury_yield_curve): latest verified pre-cutoff 10-year par yield used here is **5.08% on December 3**. Beta 1.8, ERP 5%, debt spread 1%, public/private-security haircuts, $15bn operating cash floor, $11.794bn other claims and 30% terminal ROIC are **inherited analyst assumptions**, not newly independently established market facts.

## Calculation and inputs

All cash-flow and balance-sheet amounts below are **USD millions**; shares are millions. FY2027 revenue base = nine-month actual 293,681 + guided Q4 130,000 = **423,681**. Low/high Q4 revenue use the guide's ±3% bounds (126,100/133,900). Base Q4 EBIT = 130,000 × 71.5% gross margin − 11,000 operating expense = **81,950**. Tax = 17% midpoint of management's FY27 range.

Q4 and future FCFF = EBIT × (1 − 17%) + D&A − capex − incremental operating working capital. D&A/revenue = 1,254/115,844; capex/revenue = 4,422/115,844, both from unaudited Q3. Base working-capital investment is 16.5% of incremental sales, near the October 25 operating NWC/revenue proxy: (81,033 + 39,724 + 3,506 − 21,074 − 33,287) / 423,681 ≈ 16.5%. Low/high use 20%/12%. This proxy is a modeling judgment and may understate disruption or changes in payment terms. The model counts only 58/98 of Q4 estimated FCFF as remaining from December 4 to January 31; no actual intraperiod Q4 cash-flow report exists.

| Forecast judgment | Low | Base | High | Basis / limitation |
|---|---:|---:|---:|---|
| FY2028–FY2032 revenue growth | 15/10/7/5/3% | 30/20/12/8/5% | 40/25/15/10/6% | Analyst scenarios. NVIDIA gave a **preliminary** approximately 70% FY2028 growth expectation on August 26; all three FY2028 scenarios are below that statement. The December control concerns reduce confidence in management's outlook, but no source measures a specific reduction. Later years are not company guidance. See [growth evidence review](growth-forecast-evidence-2026-12-06.md). |
| FY2028–FY2032 EBIT margin | 60/58/55/53/50% | 63/62/60/58/56% | 65/64/62/60/58% | Q3 GAAP EBIT/revenue 77,520/115,844 ≈ 66.9%; Q4 guide implies about 63.0% base. Later margins are analyst judgments. |
| WACC | 15.993% | 13.993% | 12.993% | Base: 5.08% Treasury + inherited beta×ERP = 14.08% equity cost; after-tax debt cost 6.08% × 83% = 5.0464%; debt weight ≈0.958% using $138.81 close and Q3 basic shares proxy. Low/high add +2/−1 percentage points as sensitivity, not measured governance premia. |
| Terminal growth / ROIC | 2.5% / 30% | 3% / 30% | 3% / 30% | Inherited terminal ROIC, growth scenario judgment; long-horizon sensitivity is material. |

PV of explicit FCFF = Σ FCFFₜ/(1+WACC)ᵗ. Terminal FCFF = FY2032 EBIT × (1+g) × (1−tax) × (1−g/30% ROIC); terminal PV = [terminal FCFF/(WACC−g)]/(1+WACC)ᵀ. Base explicit PV **$1,091,607m**, terminal PV **$1,674,052m**. The October 25 balance-sheet proxy bridge is **$78,495m**: excess cash over the inherited $15bn floor + debt securities + public equity securities after 15% haircut + nonmarketable securities after 35% haircut − debt − inherited other claims. The public portion includes $4.669bn long-term restricted equity in Other assets, preventing the Project 1 omission. Equity value = explicit PV + terminal PV + bridge = about **$2,844,154m**; dividing by Q3 diluted weighted-average shares **24,186m** gives **$117.60/share**. The bridge and share count are proxies because no December balance sheet or current diluted shares were available.

**Decision implication:** The provisional base is below the December 4 close, but the high case is above it; no probability-weighted expected value is claimed. More important, uncertain controls, the delayed filing and Cedar's four-fund mandate mean this estimate supports research discussion only. It does not authorize NVDA. Revisit the range after the filed 10-Q, investigation/control updates, refreshed share count and balance sheet, independent forecast support, and Cedar policy/holdings/risk/cost approval. The student's graded AI-off changed-input experiment is separate and remains untouched.

## Separate student-requested governance growth stress (December 6)

The student requested a **70% reduction in every post-guidance base-case revenue-growth assumption** as a separate, non-graded research scenario reflecting concern about the control investigation. The script multiplies FY2028–FY2032 growth **30/20/12/8/5% by 0.30**, producing **9/6/3.6/2.4/1.5%**. It also reduces terminal growth from **3.0% to 0.9%** to avoid assuming that long-run growth accelerates after FY2032. Reported Q3 results and management's Q4 guidance remain unchanged. WACC, margins, working-capital intensity, bridge and shares remain at provisional base assumptions, isolating growth as the changed driver. This is **not an empirically estimated effect** of the investigation, a probability-weighted forecast or the student's graded locked changed-input exercise.

The resulting provisional DCF is **$75.33/share**, versus **$117.60/share** in the unchanged provisional base and the **$138.81** December 4 close. In USD millions, explicit FCFF PV is **811,726**, terminal PV **931,825**, and the October balance-sheet proxy bridge **78,495**; equity value divided by **24,186m** diluted weighted-average share proxy gives $75.33/share. Terminal value remains **53.4%** of operating EV. This scenario illustrates sensitivity to growth assumptions; it does not establish that company revenue will actually decelerate by this amount. It must not be inserted into the September/November app comparison, which would introduce information unavailable at that decision date. A current portfolio decision would require date-aligned Cedar inputs and policy approval.

## Student-adopted provisional December research growth path

On December 6 the student adopted **50/25/15/10/5% FY2028–FY2032 revenue growth** as the provisional December research path. It discounts NVIDIA management's August preliminary 70% FY2028 expectation amid the later control investigation, then assumes growth fades as the initial AI infrastructure buildout matures. The exact 20-percentage-point discount and later annual rates are **student analyst judgments**, not reported figures or independently estimated effects. [Dated evidence and revenue bridge](growth-forecast-evidence-2026-12-06.md).

With all other December provisional base assumptions held fixed, this path produces **$144.26/share** versus the December 4 reference close **$138.81** (+3.93%). Explicit FCFF PV is **$1,306,391m**, terminal PV **$2,104,235m**, and the October balance-sheet proxy bridge **$78,495m**, divided by **24,186m** diluted weighted-average share proxy. Terminal value is **61.7%** of operating EV. It is **higher** than the earlier provisional base of $117.60 because its growth rates are higher. The prior low/base/high and 70% growth-cut sensitivity remain in the output for audit; the September app baseline is unchanged. The small modeled premium to the close, high terminal dependence, unresolved reporting review, and Cedar mandate restriction do not support an actual allocation.
