# Henry Hub contract audit

The [daily first](https://www.eia.gov/dnav/ng/hist/rngc1d.htm) and [second](https://www.eia.gov/dnav/ng/hist/rngc2d.htm) contracts are settlement ranks at Henry Hub in USD per million Btu. The [EIA definitions](https://www.eia.gov/dnav/ng/TblDefs/ng_pri_fut_tbldef2.asp) give a 2:30 pm Eastern market close. The [CME settlement procedure](https://www.cmegroup.com/trading/energy/files/NYMEX_Energy_Futures_Daily_Settlement_Procedure.pdf) describes the 14:28–14:30 ET regular window and use of spreads. A settlement is a market valuation. The EIA historical page has a separate weekly update cycle, so 14:30 is not an archive publication timestamp. We cannot verify the exact release time of every historical vintage.

## Reading an observation

F1 denotes the earliest unexpired delivery, F2 the following month. The expiring contract stops trading three business days before delivery month. Rank 2 can therefore become rank 1 on the next session. On February 27, 2024 the March and April quotes were 1.615 and 1.808. On February 28 the April and May quotes were 1.885 and 2.052. Comparing 1.885 with 1.615 mixes a change of contract with repricing. The same April future instead moved from 1.808 to 1.885. Our February 15 signal avoids that change.

Run the [notebook](../notebooks/final_analysis.ipynb) to generate the private 195-row table at `outputs/contracts.csv`. The key is the actual common settlement date. Columns give F1 and F2, delivery months inferred from their ranks, the two provider URLs, regular close, publication assumption and days before calendar end. Linked [spot checks](source_inventory.md) span the base, chronological boundary and last predictor. Exact vendor contract codes are unavailable.

## Availability and jumps

- From December 2007 through March 2024 F1 had 4,109 daily values, F2 had 4,112. On the six-series union, 154 and 151 dates respectively lack a quote. This includes holidays. The parser rejects duplicate dates and the minimum prices were 1.482 and 1.544.
- The audit compares successive paired trading observations. F1 had 70 absolute moves of at least 10% and F2 had 40. Of these, 28 and 20 respectively fell on one of the final three paired dates of a month. These are possible discontinuities. Price shocks also occur near expiry. The cutoff is an audit flag only.
- The last eligible pair falls 14–21 calendar days before month end. The actual buffer was 14 to 17 days. Midmonth ranks imply next and next-plus-one delivery. All 195 signals precede the following outcome and meet the alignment rule. No interpolation, artificial extension or outlier removal was used.
- The final paired daily observation was April 5, 2024. Its prices were 1.785 and 2.010. April lacks a complete window and March’s signal has no eligible April outcome. The February signal is the final predictor retained.

The [fund mechanics](implementation_explanation.md) explain why UNG's own transition need not match the rank switch.
