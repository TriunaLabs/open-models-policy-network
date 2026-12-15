# Reading the records

This is a dated reporting sample. Many political, commercial and nonprofit relationships fall outside it. A missing edge can mean the review found no matching record.

## What the network measures

The [relationship table](data/relationships.csv) preserves the order in the interactive map. Its atlas IDs are local to this edition. Use the source and target IDs to look up entities. A node’s size reflects distinct neighbors. Two payments between the same entities count as two records and one neighbor.

| Grade | Meaning |
| --- | --- |
| A | Primary material supports the described relationship, including a filing, statement or bill. A company statement establishes what it said. |
| B | Secondary reporting or a connection inferred from records. Check the notes and dates. |
| C | Lead awaiting verification. Do not report these entries as established findings. |

A blank URL means the table offers no direct link. Derived overlaps can point back to separate client filings in the lobbying table. Dates and amounts are display fields and may include thresholds, ranges, corrections and overlapping periods. **Do not sum the network column.** The [earlier investigation](report/article.html#overlap) lists example quarterly filings. The review covers paid outside representation from 2024 Q1 through 2026 Q3. Of 26 firms, 24 show at least two paid clients in a common quarter. Shared representation does not establish collaboration on a bill.

The funding map distinguishes a donor, an adviser, an intermediary and a recipient. A payment and a grant recommendation with the same recipient, amount and period may represent the same award. The matching 2024 Tallinn payments and SFF recommendations for Tarbell and Longview count once each. A grant to Longview does not establish who financed its subsequent Tarbell gift.

## Political money

[Inspect the campaign table](report/fec.html) for committee links, employer variants, periods and caveats. The November 26 roster contains 533 members. We matched 528 to House or Senate campaigns. Records cover the 2025–26 cycle through November 23 as available December 13. Individual data after September are incomplete.

- **I** identifies an individual receipt grouped by reported employer. A donor’s employer field does not establish corporate direction. The [FEC bulk file](https://www.fec.gov/campaign-finance-data/contributions-individuals-file-description/) uses whole dollars. The review counts types 15 and 15E at the receiving campaign once per submission ID, excluding memo-X allocations and conduit copies. Gross totals precede separately reported refunds. Lisa Blunt Rochester’s campaign refunded the $35,000 attributed to Anthropic employees in this comparison.
- **P** covers connected PAC disbursements from the latest versions of F3X reports, line 23, excluding memo entries. Signed adjustments and voids remain in the calculation. The company-level line 23 number includes other types of recipients, so it can exceed the matched campaign figure.
- Each public row gives the recipient, date, type, signed amount in **cents** and filing link. The export leaves out individual contributor names and contact details. Multiple rows can have the same filing link. See the [FEC’s guidance on use of contributor information](https://www.fec.gov/updates/sale-or-use-contributor-information/).
- The [earlier House comparison](report/receipts.html) covers two cycles with different matching rules. The [Kevin Bass research project](https://github.com/kevinnbass/anthropic-network-money-congress/tree/c8b3e2bc655463bc95e607739c7b9117010b8b0a) also counts indirect ties. Its 457 of 533 cannot be read as a tally of lawmakers receiving company money. We link to its own tables and history for that separate work.

## Model distribution

The source column in the download ledger identifies each series. Earlier observations include archived [Upcurrent](https://upcurrent.dev/daily/2026-12-13.html) and Model Pulse values. The last Qwen4 snapshot was taken December 13 at 11:43 p.m. Pacific, December 14 UTC. The two Qwen4 repositories were both less than 30 days old. Their rolling counters can include repeat requests and multiple files. [Hugging Face describes how it counts GGUF files](https://huggingface.co/docs/hub/models-download-stats).

Repository creation dates are UTC. Listings declare a direct quantization base. An account can be automated, organizational or present in more than one window. The comparison uses December 6–8 and December 10–12, with December 9 and December 13 separate. A repository name does not prove how weights were changed. Counts cannot identify installation, location, motivation or the causal effect of proposed legislation.

## Reproduction boundaries

Run `python scripts/reproduce.py` to recalculate the public exports from the embedded network, campaign tables and repository observations. To write fresh exports in a working copy use `python scripts/reproduce.py --write`. Verify against a clean release before editing. This reproduces the publication tables from their frozen inputs. It does not re-fetch the complete FEC database, resolve names anew or independently verify source claims.

The HTML table and CSV versions describe the same observations. Import identifiers as text. The article, evidence sheets and graphics are dated editorial work. For corrections, include the edition and primary record.

## Senate update

Use the bill name to find the sponsor draft dated December 9, publicly announced on December 14. The draft leaves the Senate number blank. The new records use the announcement date. Names and roles follow the two senators’ statements. Individual endorsements are attributed to speakers. The AI Policy Network also published its own endorsement. The focused view includes records 414 and 617 for comparison with SAFE AI. No line attributes legislative authorship to an outside group. The guide is editorial and the atlas is a cross-reference. Original NewsGraphics retain their original dates.

## Source checks for records 692–700

The Senate draft is evidence of proposed powers, not a ruling on when a model qualifies as open-weight. DeepSeek’s own table reports an evaluation under a specific coding setup. It does not establish operating cost, general superiority or independent replication. The August 21 All-In recording and excerpt establish what Sacks predicted. They do not establish coordination or his view of the later Senate text. These sources add no campaign or grant amounts.

## Political statements and evidence

Use a politician’s statement to establish what the person said. Check its factual content against the primary record. For a bill, identify the date and stage and cite the relevant sections. Read scope, duties, enforcement and exceptions together. Where the statement omits an important condition, conflicts with the record or implies certainty the text cannot support, explain the difference and its practical effect next to the statement. Preserve uncertainty about implementation and intent.

## December 15, 2026 · Campaign finance supplement

The historical campaign_records.csv, campaign_totals.csv and fec.html retain the original employer-only series for reproduction. Use [the updated table](audit/company_totals.csv) and [two-field methodology](audit/METHODS.md) for current figures. The campaign table excludes joint fundraising and leadership receipts. Network record 326 has broader scope. It combines $40,000 in individual campaign receipts with $17,000 received by the joint fundraiser and does not count its later allocations again. Its prior amount of $43,000 used employer alone. Other network records remain dated examples with their own scope. Do not add the network to the new tables.
