# Group 2 delivery record | 26 December 2026

The project lead requested completion of the remaining issues and waived team checks, rehearsal and comparable process steps. This record tracks work delivered. It makes no claim that a group meeting, independent teammate review or rehearsal took place.

| Deliverable | Where to start | Scope |
|---|---|---|
| Reproducible repository | [Instructions](../README.md) and [executed notebook](../notebooks/final_analysis.ipynb) | Protocol #6, data #8–11, methods and figures #13–18, tests #20, integration #21 |
| Research note | [Four pages](../reports/note.pdf) and [figure map](report_outline.md) | #5, #19 and #23. See [fund mechanics](implementation_explanation.md) for implementation evidence |
| Source log and dictionary | [Inventory](source_inventory.md) and [definitions](data_dictionary.md) | #4, #10 and #12. The derived bullion reference uses the same valuation inputs as GLD |
| Decisions | [Dated record](decision_log.md) | #7. The first protocol commit precedes the model |
| AI use | [Disclosure](ai_usage.md) | #22. Includes the replication and scope of human involvement |
| Presentation | [Slides](../reports/deck.pdf), [script](../reports/speaker_notes.md) and [editable source](../src/reports.py) | #24. Speakers A, B and C denote roles |

## Final audit for #1 and #25

The original integration PR #29 was merged by the lead. A clean checkout reproduced 195 aligned pairs from six downloads. The six initial tests passed and the study replicated with the original dates. The final notebook pairs each observation with a future outcome using the prior month’s curve. The figures share that sample except for the starting dollar and the explicit split between 132 fitted and 63 held-out outcomes.

The team waived separate human checks of the contract rows, publication assumptions, verbal understanding, presentation delivery and final sign-off. Provider revisions, timing differences, uncertain vintage availability and actual roll execution remain material limits. An executable real-time strategy and a causal roll attribution fall outside this study. There is no optional extension.
