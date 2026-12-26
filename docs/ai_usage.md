# AI use and verification

Sebastian requested completion of the GitHub project with Codex and approved the protocol-commit sequence. Codex selected inputs and proposed methods, wrote the downloader, analysis, tests and charts, executed the notebook, drafted the documents and prepared the review branch. The interpretation and speaker material are AI-assisted drafts for the group’s review.

Checks performed during preparation included reading provider definitions, testing invalid calendars and synthetic returns, comparing source dates with the paired table, recomputing the fit with an independent numerical formula and rendering the reports. These automated checks share assumptions with the study. They cannot certify historical publication vintages, benchmark independence or group understanding.

## Team sign-off

- [ ] Two people check the table in the source inventory against the underlying series. Verify the next delivery labels around contract expiry.
- [ ] Each member independently reproduce a monthly gap and explain the confidence interval, October 2020 and the holdout baseline. Check sponsor and market data access terms with the group.
- [ ] Rehearse the slides, assign speakers by name and revise the text in the group’s own words. Record reviewers and dates here.
- [ ] Lead reviews the protocol, approves the proxy and merges through GitHub.

No teammate review, rehearsal or human authorship is implied by the automated replication.

## Replication record

On 26 December 2026 a second checkout in a separate Python 3.12 environment downloaded all six inputs. Six pytest checks passed. The notebook completed and regenerated the same 195 pairs. A covariance divided by variance calculation gave -1.311602, the squared correlation was 0.488681 and direct test squared error comparison gave 0.281570. The October check uses 100 * (50.96/45.64 - 3.03/1.66) = -70.874 pp. Both PDFs rendered for visual review.
