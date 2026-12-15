# Brian Mast and the $57,000 figure

AINewsIQ research note • December 14, 2026 • Federal filings covering January 1, 2025 through October 14, 2026

[Kevin Bass’s card 7](https://github.com/kevinnbass/huang-three-chairmen-ties/blob/main/cards/png/07-in_order-mast.png) can be reproduced with a broader field search than [AINewsIQ network record 326](https://github.com/TriunaLabs/open-models-policy-network/blob/v2026.12.14.4/data/relationships.csv). The scope matters. This is individual giving to two committees. It is not a corporate payment to a lawmaker.

## Original contributions

| Receipt date | Mast for Congress | Mast Victory Committee | Total |
|---|---:|---:|---:|
| Oct 6, 2025 | $5,000 | — | $5,000 |
| Apr 29, 2026 | $7,000 | — | $7,000 |
| May 1 | $14,000 | — | $14,000 |
| May 4 | $7,000 | $17,000 | $24,000 |
| May 11 | $7,000 | — | $7,000 |
| **Total** | **$40,000** | **$17,000** | **$57,000** |

The last four dates span 13 calendar days inclusive. They account for $52,000, or 91.2% of $57,000. Seven distinct reported names appear in this window. Matching by first and last name also links the October donor to a May entry with an additional middle initial. Employer information is self-reported. A name match alone cannot establish employment or coordination.

## Why the numbers differ

| Method | Campaign | Joint fundraiser | Total |
|---|---:|---:|---:|
| Anthropic in the employer field | $26,000 | $17,000 | $43,000 |
| Additional entries with Anthropic in occupation | $14,000 | $0 | $14,000 |
| **Both fields combined** | **$40,000** | **$17,000** | **$57,000** |

The [campaign-only data](https://github.com/TriunaLabs/open-models-policy-network/blob/v2026.12.14.4/data/campaign_records.csv) show $26,000 in employer-matched individual receipts. Record 326 also covers the joint fundraiser. Four direct receipts of $3,500 each list job titles under employer and Anthropic under occupation, two on April 29 and two on May 11. The wider search explains the $14,000 difference. Do not add $57,000 to record 326. For consistent comparisons across companies and candidates, expand the matching rule across the entire dataset or show a separate supplementary figure.

## Where the joint money went

Recipient memo entries attribute $9,000 to Mast for Congress, $5,000 to VALOR PAC and $3,000 to the NRCC. Together they account for the original $17,000. These are gross attributions and do not measure net cash after expenses. The $14,000 attributed to the campaign and VALOR PAC is separate from the four occupation-field matches and is already contained in the $57,000.

The AnthroPAC and ARI PAC payments are separate from individual gifts. AnthroPAC disclosed $2,500 on July 7, 2026 and the campaign reported receipt on July 29. ARI PAC disclosed $2,500 on June 23, 2025 and the campaign reported receipt on June 30. Treat the two sides of each payment as one transaction. AINewsIQ records 57 and 310 document the same ARI payment.

## Verification and limits

The [transaction ledger](Mast-FEC-reconciliation.csv) lists FEC dates, committee IDs, filings, images and transaction references without personal addresses. Original receipts, window subtotals, memo attributions and PAC receipts occupy separate columns. Do not sum across those columns.

AINewsIQ used the official OpenFEC Schedule A and B data. The date window follows the source card. I excluded memo entries from gross contributions and separated transfer attributions and election redesignations. Individual scanned PDF links were unavailable during this check. The [candidate filing](https://docquery.fec.gov/pdf/580/202509179790097580/202509179790097580.pdf) identifies both authorized committees. See the [campaign](https://www.fec.gov/data/receipts/?committee_id=C00632257&two_year_transaction_period=2026&contributor_occupation=ANTHROPIC) and [joint fundraiser](https://www.fec.gov/data/receipts/?committee_id=C00583161&two_year_transaction_period=2026&contributor_employer=ANTHROPIC).

This check covers the giving figures, not every event or spending claim on the card. A cluster of contributions is evidence of timing. It cannot establish why anyone gave or whether the donations affected a vote, a letter or a hearing.
