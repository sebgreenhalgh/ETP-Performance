# Commodity ETP Performance Gap

**How much does the natural gas curve tell us about UNG’s return relative to spot?** For each additional percentage point of curve slope, the fitted UNG minus spot gap was **1.31 percentage points lower** the following month. The 95% confidence interval for the coefficient was −1.58 to −1.05. The curve explained 48.9% of monthly gap variation in 2008–18. Across January 2019 to March 2024 the fixed model cut mean squared error by 28.2% versus the training mean. The curve measures a historical association. Several costs and price shocks also affect the gap.

[Four-page note](reports/note.pdf) · [Executed notebook](notebooks/final_analysis.ipynb) · [Eight slides](reports/deck.pdf) · [Speaker notes](reports/speaker_notes.md)

## Reproduce from the repository root

Use Python 3.12 with curl on PATH. Tested on Windows with Python 3.12.13. The first run needs internet access and permission to use the providers in the [source inventory](docs/source_inventory.md). Subsequent runs reuse six files in ignored data/raw. For Windows PowerShell use the following commands.

```powershell
py -3.12 -m venv .venv
.venv/Scripts/Activate.ps1
python -m pip install -r requirements.txt
python -m src.prepare_data
python -m pytest -q tests
python -m nbconvert --execute --to notebook --inplace --ExecutePreprocessor.timeout=180 notebooks/final_analysis.ipynb
python -m src.reports
```

On macOS or Linux, start with `python3.12 -m venv .venv` and `source .venv/bin/activate`, then run the same Python commands. For interactive use open the notebook in VS Code with the environment selected. Restart the kernel and run all cells. Re-execution is replication of the fixed study.

The notebook writes local CSV files under outputs/. Confirm 196 price endpoints including the base month, 195 dated pairs, 132 training and 63 test months. The terminal UNG index rounds to 0.00314. Report generation shares the notebook’s calculations and plots. The editable text and page layouts live in [src/reports.py](src/reports.py). Historical updates may change results. Review reported prose against the notebook after any vendor changes.

## Deliverable guide

The [output checklist](docs/report_outline.md) maps every required chart and table to its notebook section. The [fund implementation guide](docs/implementation_explanation.md) explains the difference between a quoted spread and realized roll profit. The [release record](docs/release.md) indexes the six deliverables, replication evidence and limits.

## Research record

- [Data setup](data/README.md) · [Source inventory](docs/source_inventory.md) · [Data dictionary](docs/data_dictionary.md)
- [Frozen protocol and decisions](docs/decision_log.md) · [AI use and replication](docs/ai_usage.md) · [Glossary](docs/glossary.md)
- [Roadmap](https://github.com/sebgreenhalgh/ETP-Performance/issues/1) · [Contribution guide](CONTRIBUTING.md) · [Team AI guide](docs/AI_GUIDE.md)

The physical comparison is GLD against a sponsor-implied bullion valuation. Henry Hub is a spot index. Both reference paths omit costs of physical ownership. The regression uses UNG as the futures exposure proxy. The fund's actual roll return cannot be inferred directly from a two-contract spread.
