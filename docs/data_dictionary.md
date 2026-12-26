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
