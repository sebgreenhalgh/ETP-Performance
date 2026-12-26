# Source inventory and timing

Retrieved 26 December 2026 for educational analysis. The executable URL list is in [prepare_data.py](../src/prepare_data.py). All quotes are USD. Dates denote observation days in the source market. The adjusted history is a current vintage. Exact original publication timestamps and all vintage corrections cannot be recovered from these files.

| Local name | Daily source and units | First to last valid quote in download | Timing and treatment |
|---|---|---|---|
| ung | [Yahoo UNG](https://finance.yahoo.com/quote/UNG/history/) per share | 2007-12-03 to 2024-04-30 | US trading close, adjusted for splits and distributions, event history includes reverse splits |
| gld | [Yahoo GLD](https://finance.yahoo.com/quote/GLD/history/) per share | 2007-12-03 to 2024-04-30 | US trading close, same adjustment convention |
| gold.xlsx | [SPDR historical archive](https://www.spdrgoldshares.com/usa/gld/) per troy oz | 2004-11-18 to 2026-12-24 | Daily NAV at sponsor’s New York valuation divided by ounces per share. Holiday strings excluded. Use after end-of-day reporting. |
| gas.html | [EIA Henry Hub](https://www.eia.gov/dnav/ng/hist/rngwhhdd.htm) per MMBtu | 1997-01-07 to 2026-12-22 | Daily Louisiana spot assessment, weekly EIA update. Used only to measure outcomes. |
| f1.html | [EIA contract 1](https://www.eia.gov/dnav/ng/hist/rngc1d.htm) per MMBtu | 1994-01-13 to 2024-04-05 | Nearby NYMEX daily close, first delivery |
| f2.html | [EIA contract 2](https://www.eia.gov/dnav/ng/hist/rngc2d.htm) per MMBtu | 1994-01-12 to 2024-04-05 | Next successive delivery, same observation date |

US fund closes usually occur at 16:00 Eastern. Yahoo timestamps are converted to New York session dates. Historical split scaling cancels inside return ratios. Fund returns proxy shareholder total returns, including expenses embedded in prices. The [GLD sponsor](https://www.spdrgoldshares.com/usa/gld/) identifies the LBMA PM valuation. NAV divided by metal entitlement is a proxy subject to rounding, liabilities and valuation timing. A direct licensed fixing would be a more independent reference. Gold and gas spot prices enter only after the outcome date. The spot archive can arrive the following week, so the split is a retrospective calendar exercise with delayed scoring.

## Roll and information audit

[EIA series definitions](https://www.eia.gov/dnav/ng/TblDefs/ng_pri_fut_tbldef2.asp) identify first and second delivery and expiry three business days before delivery month. Month-end labels can switch. Our midmonth snapshot stays clear of that boundary. We infer delivery months from rank for these dates. The provider omits individual exchange IDs. Settlements are market observations on the trading day. EIA publishes the archive on a weekly cycle. Allow at least two weeks to calendar end, then check each signal against the actual return start. This assumes the prices were known by the common close. Neither exact historic EIA release times nor first-release vintages are certified. The last fitted outcome may be published after the December close, so test forecasts are retrospective estimates rather than executable trades.

| Signal | F1 / F2 delivery | F1 / F2 USD per MMBtu | Outcome |
|---|---|---|---|
| 2007-12-17 | Jan / Feb 2008 | 7.035 / 7.176 | Jan 2008 |
| 2018-12-17 | Jan / Feb 2019 | 3.528 / 3.453 | Jan 2019 |
| 2024-02-15 | Mar / Apr 2024 | 1.581 / 1.647 | Mar 2024 |

Both archives stop on April 5, 2024 (1.785 and 2.010). The April week cannot supply a full month. March's curve has no in-sample April outcome. [USCF’s UNG description](https://www.uscfinvestments.com/ung) explains how the benchmark moves to the next month near expiration. The slope can refer to different contracts than the fund holds. See the [GLD overview](https://www.spdrgoldshares.com/usa/gld/) for bullion backing and the 0.40% annual expense ratio.

## Access and attribution

Use the sources within your access rights. [Yahoo terms](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html) govern their historical data and access may vary. SPDR’s archive restricts reproduction and redistribution without permission. [EIA reuse guidance](https://www.eia.gov/about/copyrights_reuse.php) distinguishes government content from third-party material. EIA credits NYMEX for futures and commercial suppliers for spot. No vendor data license is granted by this repository. Only analytical summaries and graphics accompany the code.


[Settlement timing, contract transitions and large daily changes](contract_audit.md) include a switch across the March 2024 contract expiry. [Fund filings and economics](implementation_explanation.md) explain the benchmark and expense conventions.
