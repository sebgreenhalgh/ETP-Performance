# Research decisions | 26 December 2026

## Protocol fixed before outcome analysis (#6)

Seb authorized analysis after a protocol commit on the review branch, reserving merge for himself. Source accessibility, structure and coverage checked first. This is a retrospective study with a chronological test, not a prospective registration.

- Use December 2007 as base after UNG's launch year. Outcomes January 2008 through March 2024, last complete month before the April 5 futures cutoff. Fit through December 2018 (11 full years), hold out January 2019 onward, roughly the last third. Split on outcome month. No model selection, trimming or optional extension.
- Use Yahoo daily adjusted closes (split and distribution adjusted proxy) for UNG and GLD. Compare to Henry Hub spot and SPDR GLD NAV per share divided by ounces per share (USD bullion valuation proxy). Sponsor data give a consistent physical reference but mechanically link the control to the fund. Avoid continuous gold futures with their own roll. Last common valid trading date within each month across the four prices. Fail on absent months or endpoints over seven days stale. No interpolation.
- Use EIA Henry Hub contracts 1 and 2 on the last common settlement at least 14 calendar days before calendar month end within that month. Allow weekly dissemination and avoid expiry week. Require date no later than return start and at most seven days before target. Missing months halt for review. Use contemporaneous market settlements as known by month end. EIA backfiles have no vintage guarantee. No reliance on spot publication for the signal.
- Slope = 100 (F2/F1 - 1). Positive is contango, negative backwardation, zero flat separately. Simple monthly returns in percent. Subtract reference from fund in percentage points (pp). Compound each path from $1 and subtract indexed levels for cumulative differences. GLD is the physical control. Spot is a price index without storage costs.
- Regress next UNG gap on prior slope with intercept. Expect negative beta if upward curves foreshadow adverse convergence. Test zero vs two-sided alternative, 95% normal HAC intervals with three monthly lags. Report train R², fixed test RMSE and 1 - model SSE / baseline SSE (training mean forecast), plus zero-gap RMSE. Describe regime counts, means, medians and sample SD on all aligned pairs after locked evaluation. No causal or tradable interpretation.
- One holdout evaluation. Subsequent executions replicate the frozen specification. Record changes below.

## Execution record

The first protocol commit precedes the implementation on this branch. The last full common outcome month was March 2024. Both curve series end April 5. Daily EIA HTML replaced inaccessible spreadsheet links and the sponsor workbook supplied a consistent gold valuation proxy. We used a two-week buffer to avoid uncertain backfile publication timing and the change of contract near expiry. The trade-off is a stale signal relative to the actual roll. We rejected same-month slope pairing because the curve could already reflect the shock being measured. No optional extension.

The first chronological score used 132 training months and 63 held-out outcomes. Later runs reproduce the same specification. After inspection we removed a failing custom HTTP header for EIA downloads, corrected notebook encoding, refined chart scales, documented the October 2020 illustration and built the presentation and research note. No observation, cutoff, inference or forecast rule changed. The October example was selected after inspection as the largest absolute gap.

For assessment, separate training fit from the evaluation baseline. HAC standard errors allow three lags of autocorrelation and nonconstant variance. Large spot reversals can dominate squared errors. A negative slope effect is compatible with adverse convergence and shared seasonality. Identifying realized costs would require dated holdings, executed rolls, collateral cash flows and expenses.

One integration branch groups the linked roadmap tasks for review. No group meetings or approvals beyond the lead’s instruction in this session are recorded.
