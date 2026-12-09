# NVIDIA company-specific equity beta | September 1, 2026 cutoff

**Research calculation by Codex, December 6, 2026. Student review pending.** This is an empirical estimate of systematic equity risk, not a precisely known company characteristic. It does not change the frozen Project 1/Project 3 baseline.

## Data and cutoff

- NVIDIA (`NVDA`) and SPDR S&P 500 ETF Trust (`SPY`) daily **adjusted closes** from [Yahoo Finance NVIDIA history](https://finance.yahoo.com/quote/NVDA/history/) and [Yahoo Finance SPY history](https://finance.yahoo.com/quote/SPY/history/), downloaded using the chart URLs saved in [the output](../outputs/company-beta-2026-09-01.json). Yahoo defines adjusted close as adjusted for splits and dividends. [State Street](https://www.ssga.com/library-content/products/factsheets/etfs/us/factsheet-us-en-spy.pdf) says SPY seeks the S&P 500's price and yield performance. SPY is a traded broad-market proxy, with small ETF tracking and fee differences from the theoretical market portfolio.
- Only observations through **September 1, 2026** were requested. The last *complete* Friday-ending week is **August 28, 2026**. No December return enters the regression. Yahoo's adjusted historical series was retrieved later and may be revised; a later dividend or split should scale all pre-cutoff adjusted prices together and therefore cancel in the ratios, but this is a data-vintage limitation.
- Each week uses the last common trading close in its Friday-ending calendar week. Simple total return = `adjusted close this week / adjusted close previous week - 1`. Paired NVDA and SPY returns are used. The [script](../scripts/company_beta_2026_09_01.py) shows the calculation, and the [public output](../outputs/company-beta-2026-09-01.json) contains aggregate regression statistics. Paired weekly returns from the original run are retained privately, not redistributed.

## Regression and results

For paired weekly returns, `beta = sum[(SPY return - mean SPY)(NVDA return - mean NVDA)] / sum[(SPY return - mean SPY)^2]`. OLS includes an intercept. This is a levered equity beta, suitable for a market-value equity cost under CAPM; no relevering is needed. [Damodaran's beta definitions](https://pages.stern.nyu.edu/adamodar/New_Home_Page/datafile/variable.htm) use weekly stock-versus-market regressions and also describe a **two-thirds two-year plus one-third five-year beta** composite. His [project guidance](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/project/prques.htm) notes weekly observations are reasonable for short windows. We use SPY rather than his NYSE composite, so this is an application of the method, not a reproduction of his data service.

| Window | Paired weeks | Raw levered beta | R² | Approximate 95% OLS interval |
|---|---:|---:|---:|---:|
| Two years | 105 | **1.9753** | 0.5099 | 1.6013–2.3493 |
| Three years | 157 | 2.1751 | 0.5041 | 1.8355–2.5147 |
| Five years | 261 | 2.0680 | 0.4934 | 1.8128–2.3232 |

**Recommended research point estimate: 2.0062**, calculated as `(2/3 × 1.9753) + (1/3 × 2.0680)`. Round to **2.01** if an input requires two decimals. The more recent period gets the larger weight, while the five-year history moderates one period's events. NVIDIA's results are reasonably stable across two and five years; the three-year estimate shows meaningful window sensitivity. R² near 0.50 means market moves explain about half the variation in weekly NVIDIA returns in this simple regression, and beta alone cannot capture company-specific reporting, export-control, or governance risk. The confidence intervals use `±1.96 × standard error`; they assume independent, stable regression errors and should not be treated as exact probability bounds.

The inherited **1.80** lies within the two-year estimate's uncertainty interval, so it is *plausible*, but the company-specific point estimates are higher. [Damodaran's January 2026 sector data](https://pages.stern.nyu.edu/~adamodar/New_Home_Page/datafile/Betas.html) give a U.S. semiconductor levered beta of **1.52**, illustrating how a diversified sector estimate can differ from NVIDIA's own history. Neither number proves future beta. Do not increase beta mechanically to price the December allegations: those are separate, potentially diversifiable company risks and could affect expected cash flows, confidence in reported data, or a scenario-specific premium only with an explicit, justified method.

## Consequence for the historical DCF

Holding all September operating forecasts, 5% ERP, 4.79% Treasury proxy, 17% tax rate, capital weights, terminal growth and equity bridge **unchanged**:

| Beta input | Cost of equity `4.79% + beta × 5%` | WACC | Base DCF/share |
|---|---:|---:|---:|
| 1.8000 frozen input | 13.7900% | 13.7332% | $133.97 |
| 1.9753 two-year regression | 14.6666% | 14.6042% | $123.58 |
| **2.0062 composite research case** | **14.8211%** | **14.7577%** | **$121.91** |
| 2.0680 five-year regression | 15.1300% | 15.0647% | $118.70 |
| 2.1751 three-year regression | 15.6654% | 15.5967% | $113.51 |

`WACC = (1-Wd) × Ke + Wd × Kd × (1-tax)`, where `Wd = 33,366 / (217.44 × 24,100 + 33,366) = 0.6327%` and `Kd = 4.79% + 1% = 5.79%`. Values are reproduced by changing only `capital.beta` in an in-memory clone of the original [DCF model](../corporate/model.mjs). The **$121.91** is an *alternative rate sensitivity*, not a replacement of the historical **$133.97** submitted baseline or the separate December provisional case. Its roughly **$12.06/share** lower result is material to the original WACC criticism.

## Verification and limitations

- Ran [the script](../scripts/company_beta_2026_09_01.py) on December 6, 2026; it saved the source URLs, retrieval timestamp, all paired weekly returns, estimates and error statistics. An independent `numpy.polyfit` on its two-year pairs returned **1.9753218498104692**, matching the script's hand-coded covariance/variance slope **1.9753218498104685**.
- The source is public Yahoo historical market data, not an exchange-certified transaction record. Current download access and possible data revisions affect future reproduction. The paired return observations are retained in private historical evidence. Public independent recomputation requires lawful access to the price series and may differ if the vendor revises adjusted prices.
- A historical regression estimates *past* comovement. Period choice, index choice, altered business mix, extreme stock-specific events and statistical uncertainty limit its predictive accuracy. CAPM also assumes the chosen ERP and risk-free rate are internally consistent; [the WACC review](wacc-evidence-review-2026-12-06.md) explains the remaining 10-year/20-year convention mismatch.
- **Student direction recorded December 6:** The student selected a rounded **2.00** research beta because both two- and five-year company estimates are near 2. At otherwise frozen September inputs, beta 2.00 implies **14.7268% WACC and $122.25/share**. The student expects near-term volatility amid later reporting news, possible moderation if concerns are resolved, and material competitive effects in the U.S. and China. The return data, not the later news, support the September beta. The student still needs to independently confirm the source definitions and final memo wording. The frozen baseline remains visible.
