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

## Decision register

The project lead owns the project scope and merge. Codex made the analytical selections under delegated authority. Entries below identify the accountable role, without inferring individual team votes. The earlier protocol records the sequence. The table summarizes it after the analysis.

| Date | Question | Choice | Reason | Alternative rejected | Files and issues | Decision owner |
|---|---|---|---|---|---|---|
| 2026-12-26 | When could estimation start? | Freeze the study on the branch first | Preserve a dated specification before looking at test outcomes | Waiting for a separate protocol merge | decision_log.md #6 | Project lead |
| 2026-12-26 | What should each fund track? | Adjusted shares versus Henry Hub and implied bullion | Keep the gas cash reference and a gold reference without a futures roll | Raw split-affected shares or continuous gold futures | source_inventory.md #8 #9 | Analysis author |
| 2026-12-26 | Which months qualify? | December 2007 base to March 2024, last common price day | UNG launch and incomplete April futures history | Extend the curve or pad holidays | prepare_data.py #10 #11 | Analysis author |
| 2026-12-26 | How to measure exposure? | Earlier paired F2/F1 and following simple percentage point gap | Avoid overlap with the outcome and late expiry | Same-month slope or summing simple gaps as wealth | performance.py #13 #16 | Analysis author |
| 2026-12-26 | What is the comparison? | OLS with intercept through 2018, three-lag HAC, fixed mean and zero forecasts | Freeze a simple time split and interpretable coefficient | Random split, repeated tuning or extra covariates | performance.py #17 | Analysis author |
| 2026-12-26 | Which observations were excluded? | No complete months lost. Drop base return and terminal unpaired curve | Preserve genuine monthly pairs including October 2020 | Trimming extreme moves | final_analysis.ipynb #18 | Analysis author |
| 2026-12-26 | What changed after scoring? | Document dates, add contract and chart annotations, reorganize notebook, link report, update presentation and disclosure | Address issue details and show timing explicitly | Changing the estimator, cutoff, or historical score | #5 #7 #10 #12 #16 #19 #21-25 | Analysis author |
| 2026-12-26 | How to close the roadmap? | Deliver follow-up work via a PR and waive group checks and rehearsal | Explicit instruction following the merge of #29 | Invented minutes or sign-offs | #1 #25 | Project lead |

**Hypotheses.** The training slope coefficient has a two-sided zero null. The expected sign is negative. A fixed-mean error improvement above zero indicates a better historical score. We report no formal test of the forecast error difference or the pooled regime means. A flat slope implies a fitted gap equal to the intercept. It imposes no exact tracking assumption on the fund.

**Meeting notes.** The interaction record above captures the actual lead instructions. No separate meeting was represented to the author. For later changes use the following blank row format.

| Date | Question | Choice | Reason | Alternative rejected | Files and issues | Owner |
|---|---|---|---|---|---|---|
| YYYY-MM-DD | Pending question | Proposed or approved | Evidence | Alternative | Path and issue | Responsible person |


## Method links and ownership

The [field definitions](data_dictionary.md), [source inventory](source_inventory.md), [contract audit](contract_audit.md) and [implementation evidence](implementation_explanation.md) form the study specification. The dedicated review branch follows the same protocol as the merged notebook. The diagnostics added after testing flag large paired-session changes for data quality only. The confidence limits, January 2019 forecast baseline and sample remain fixed.
