# Variables and calendar

All dates are daily market dates. Periods are calendar months. The notebook's audit lists first and last valid prices, sample nonmissing counts and missing counts on the union of all dates, including weekends present in the sponsor file. We require strictly positive finite selected levels, unique ordered dates, exact calendar adjacency and all 196 endpoints. We use common dates within each panel, with no filling. The observed price endpoints fall zero to three calendar days before month end. No complete months were dropped.

| Field | Definition |
|---|---|
| levels index, date | Base 2007-12 through 2024-03 and actual shared observation day |
| ung, gld | Dollar adjusted share prices. Split adjustments put earlier observations on later share units |
| gas, gold | Henry Hub USD per million British thermal units and implied bullion USD per troy ounce |
| returns | 100 times current level divided by prior level less 100. Monthly percent |
| wealth | Level divided by December 2007 base. Dollars per original dollar |
| gaps, cumulative | UNG less gas and GLD less gold. Monthly return differences in percentage points and separate compounded wealth differences in dollars |
| pairs index, start, end | Outcome month and common dates bounding each price change |
| slope_asof_month, signal_date | Prior month and paired settlement day 14 to 21 calendar days before its end |
| f1, f2, F1_delivery, F2_delivery | Near and second USD/MMBtu futures, then inferred delivery months one and two months after observation |
| slope_pp, regime | 100 times (f2/f1 minus one), percent. Positive contango, negative backwardation, zero flat |
| next_month_gap | Outcome month UNG simple return less Henry Hub spot change in pp |
| const, slope_pp coefficient | Fitted zero-slope gap in pp and gap change in pp per percentage point more slope |
| RMSE_pp, R2_vs_mean | Square root of mean squared test residuals and fractional squared error improvement over the constant training mean |

**Timing example.** The December 17, 2018 curve had a slope of 100 × (3.453/3.528 − 1) = −2.126%. The first test pair uses returns from December 28 to January 31. The gap was +5.494 pp. A flat curve has its own group. Sample standard deviation is undefined for one observation.

**Reading the numbers.** The average unsigned monthly gap measures typical tracking distance. Training R² is the share of variation around the training mean captured by the line. Held-out skill uses the same training mean as the fixed benchmark. A negative score means that benchmark did better. Uncertainty uses a Bartlett HAC covariance with three lags and asymptotic normal critical values.

## Source and transformation crosswalk

The [six daily inputs](source_inventory.md) specify provider URLs, quote times and reuse limits. The [protocol](decision_log.md) fixes selection. All returns below are monthly USD percentage changes. For any level P, r(P) = 100 * (P at end / P at start - 1). Use the same dates across the four price series and no imputation. Outcome values become usable only after the latest relevant close or release. All historical results use the same download vintage.

| Monthly output | Calculation | Availability and use |
|---|---|---|
| returns.ung | r(UNG adjusted share close) | US close after the end date, adjusted for corporate actions |
| returns.gas | r(Henry Hub spot) | Dated assessment available through the subsequent EIA release |
| returns.gld | r(GLD adjusted share close) | US close after the end date, same return convention |
| returns.gold | r(NAV per share / bullion ounces per share) | After sponsor reporting, London valuation and US publication can differ |
| gaps.ung, gaps.gld | returns.ung minus returns.gas, returns.gld minus returns.gold | pp at the later release of the pair |
| cumulative.ung, cumulative.gld | Fund level / base level minus paired reference level / base level | USD per initial dollar at the same endpoints |
| contracts.csv | Index signal_date, f1, f2 and inferred delivery months, source URLs, regular close_ET, publication caveat and calendar_days_to_month_end | USD per MMBtu, month identifiers, Eastern clock and calendar days. See [contract audit](contract_audit.md) |
| slope_pp and regime | Prior percentage slope and sign group | Use only the observation selected in the preceding month. Its market date precedes the outcome start |
| next_month_gap | gaps.ung indexed by the outcome calendar month | Available for scoring only after both outcome inputs arrive |
| forecast and residual | Training constant plus slope coefficient times prior slope, then observed gap less forecast | pp. Model fixed after the last training outcome. The training mean and line use data through December 2018, including prices published later |
| regime statistics | Group count, arithmetic mean, median and sample standard deviation of next_month_gap | Descriptive pooled outcomes after the fixed test |

Contract 1 and 2 daily moves in the audit use percent changes between successive paired sessions. The last three paired sessions flag potential switches. Empty audit cells for non-futures series indicate that the switch diagnostic applies only to the two contracts.
