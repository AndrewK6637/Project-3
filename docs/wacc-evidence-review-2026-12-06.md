# WACC evidence review | researched December 6, 2026

OpenAI Codex researched the linked primary sources and calculated the sensitivities below. The student has not yet independently adopted or verified this interpretation. The frozen September app WACC is **13.7331572%** and the separate December provisional WACC is **13.9934455%**. No baseline input was changed.

## Source and definition check

| Input | Frozen September value | Dated evidence and assessment |
|---|---:|---|
| Nominal risk-free proxy | 4.79% | [U.S. Treasury daily par yield curve](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?field_tdr_date_value=2026&type=daily_treasury_yield_curve), September 1, 2026 **10-year** row. A par yield is observable but not a matched zero-coupon curve. The December case separately uses the December 3 **5.08%** 10-year yield. |
| Levered equity beta | 1.80 | [Damodaran's January 2026 U.S. semiconductor sector](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/Betas.html) has **66 firms, levered beta 1.52**; [global semiconductor sector](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/BetasGlobal.html) has **675 firms, levered beta 1.88**. The modeled 1.80 lies between these sector estimates, but neither is an NVIDIA-specific regression. Sector, geography, data window and capital structure differ. Thus 1.8 is **benchmark-bracketed**, not independently verified for NVIDIA. |
| U.S. equity risk premium | 5.00% | [Kroll's March 24, 2026 update](https://edge.sitecorecloud.io/krollllc17bf0-kroll6fee-proda464-0e9b/media/kroll-images/pdfs/impact-of-the-middle-east-conflict-on-cost-of-capital-assumptions-march-2026-update.pdf) reaffirmed **5.0%**, effective since September 2, 2025. This was available before the September valuation and directly supports a 5% professional estimate. [Damodaran's January 2026 implied ERP](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/histimpl.html) provides a lower comparison, **4.23% at end-2025** under its published definition. Methods and risk-free conventions differ. Kroll pairs its 5% ERP with a **20-year** Treasury spot yield or a 3.5% normalized floor, whereas this model pairs it with a **10-year** par yield. That mismatch remains a methodological weakness; no claim of exact Kroll compliance is made. |
| Pretax debt spread | 1.00% above the 10-year Treasury | [NVIDIA Q2 FY2027 Form 10-Q, Note 9](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm) lists effective issue rates from **4.39% to 5.66%** across newer 2028–2056 notes and debt carrying value **$33.366bn** versus July 26 estimated fair value **$31.4bn**. The modeled pretax cost **5.79%** is near but above the longest new-note effective rates. Issue rates are **not September 1 market yields** and durations differ. No same-date traded bond yield verifies the 1.00% spread. |
| Debt/equity weights | 0.6327% debt / 99.3673% equity | Model uses **$33.366bn book debt** and **24.100bn basic shares × $217.44/share** market equity. The [10-Q](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000075/nvda-20260726.htm) reports debt and share data; share count is an approximate valuation-date proxy. Debt market value and exact September share count differ. Debt cost has little influence because its weight is under 1%. |
| Tax on debt interest shield | 17% | Inherited normalized tax assumption, near [NVIDIA Q2 FY2027 guidance](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000073/q2fy27pr.htm) of **16–18%** FY2027 GAAP/non-GAAP rates excluding discrete items. A forecast effective rate is not necessarily the correct long-run marginal interest shield rate. Keep this as a limitation. |

**Calculation:** `Ke = Rf + beta × ERP = 4.79% + 1.8 × 5.0% = 13.79%`. `Kd = Rf + spread = 5.79%`; after-tax debt cost = `5.79% × (1−17%) = 4.8057%`. `Wd = 33,366 / (217.44 × 24,100 + 33,366) = 0.6327%`, with USD and shares in millions. `WACC = (1−Wd) × Ke + Wd × Kd × (1−tax) = 13.7331572%`. The proximity of WACC to Ke reflects the equity-heavy market capital structure.

## Economic sensitivity; frozen cash flows and bridge held constant

The following values are **USD/share**, calculated by passing WACC and terminal growth overrides to the existing DCF, without changing reported inputs or the graded experiment. This tests decision sensitivity; it does not validate a rate.

| WACC / terminal growth | 2.0% | **3.0% original** | 4.0% |
|---|---:|---:|---:|
| 12.00% | $151.96 | $160.68 | $171.48 |
| **13.7332% original** | **$128.51** | **$133.97** | **$140.49** |
| 15.00% | $115.37 | $119.37 | $124.03 |

At 5% ERP and all other frozen inputs, using the **U.S. sector beta 1.52** gives WACC **12.342%**, value **$154.62/share**; the model beta **1.80** gives **13.733%/$133.97**; the **global sector beta 1.88** gives **14.131%/$129.03**. These are *sector-beta what-ifs*, not estimates of NVIDIA's own beta. Changing only ERP to Damodaran's end-2025 **4.23%** gives WACC **12.356%/$154.38**; this is sensitivity only because Damodaran's ERP and risk-free definitions differ from the model's pairing. Changing only debt spread from 0% to 2% changes frozen value from **$134.04** to **$133.91/share**, confirming beta/ERP matter much more than debt spread at the modeled capital weights.

**Interpretation:** The 5% ERP now has contemporaneous external support, although its pairing with a 10-year rather than Kroll's 20-year Treasury must be disclosed. Beta 1.8 is plausible within the sector benchmarks but **not proven for NVDA**; a pre-cutoff stock-versus-market return regression or contemporaneous company-specific beta remains the strongest missing check. The 1% debt spread is a scenario, not a market quote; its low weight limits its value effect. The December WACC inherits these unresolved beta and spread choices, so the December governance events should not be represented as a quantified risk premium embedded in 13.993%.

**Student check before final memo:** Confirm each linked source, select and explain one beta method and ERP/risk-free pairing, and state why the retained 13.73% September rate is reasonable despite alternatives. Do not change the historical baseline to improve a stock-price conclusion.
