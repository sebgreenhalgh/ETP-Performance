# Six local inputs

From the root, run `python -m src.prepare_data` after environment setup. The downloader in [prepare_data.py](../src/prepare_data.py) contains the exact URLs and uses curl to save the original responses in data/raw. No key or spreadsheet editing is needed. The notebook also downloads missing files automatically. Keep your dated copy privately for replication. To update, rename the raw directory before running again.

If a provider throttles downloads, retry later or save the same linked response through your authorized browser. Preserve the original file formats. Use the **daily** EIA history pages with the Week Of table. Save HTML directly, with no spreadsheet conversion. Use the sponsor's NYSE workbook and the two chart JSON responses under the filenames listed in [the inventory](../docs/source_inventory.md). A changed provider schema requires rechecking the parser. Never substitute a missing futures month.

Only this README is tracked under data. The notebook creates ignored outputs/levels.csv and outputs/pairs.csv with dates and input values for private verification. Keep vendor files and extracted records out of Git.

The notebook also saves outputs/contracts.csv locally. Each of the 195 signal dates has two settlements, inferred delivery months, source links, the normal Eastern close and the assumed publication buffer.
