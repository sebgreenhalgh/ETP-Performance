# Four-page research note and figure checklist

This map documents the submitted structure after analysis. It contains no proposed result or new research hypothesis. The [note](../reports/note.pdf), [notebook](../notebooks/final_analysis.ipynb) and [slides](../reports/deck.pdf) draw on the same monthly sample.

| Page | Output | Question for the reader | Reproduction |
|---|---|---|---|
| 1 | Question, short answer, funds and references | How much of a futures fund’s tracking gap is associated with the curve? | Notebook introduction and sections 4–5 |
| 1 | Figure 1, growth of one dollar | How did UNG and Henry Hub differ, and how closely did GLD track its physical reference? | Section 1, wealth paths |
| 2 | Figure 2, monthly return gaps | How large were the shortfalls and gains relative to each reference in percentage points? | Section 2, monthly bars |
| 2 | Figure 3, compounded differences | What dollar difference remained per original dollar? | Section 2, separate wealth paths subtracted |
| 3 | Figure 4 left, distribution | How steep was the earlier F2 versus F1 curve and which sign was common? | Sections 3 and 6, histogram |
| 3 | Figure 4 right and regime table | Did following monthly gaps differ after contango, flat prices and backwardation? | Section 6, group statistics |
| 4 | Figure 5 and coefficient interval | How much does the conditional gap move per point of slope and how precise is the estimate? | Section 4, training line and HAC interval |
| 4 | Chronological evaluation | Did a line fit through 2018 outperform a fixed forecast during the subsequent 63 months? | Section 5, benchmark errors |
| 4 | Expenses, collateral and conclusions | How do roll timing and fund design limit interpretation? | Sections 7–8 and [worked example](implementation_explanation.md) |

## Scope

The [sources](source_inventory.md) and [dictionary](data_dictionary.md) document timing, expiry, the bullion proxy and the April 2024 archive cutoff. The [protocol](decision_log.md) fixes the model before inspection. Descriptive charts pool the complete sample. Only the training dots determine the fitted line. Seasonal demand, price shocks and benchmark differences limit causal inference.
