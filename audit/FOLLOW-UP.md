# An employer-only FEC search missed $41,934 in congressional campaign contributions

Paul Woll · AINewsIQ · December 15, 2026 · [Published article](https://ainewsiq.com/article/8bb5f112-83d2-46b9-8de4-332d6655b557)

On 36 receipts, a job title appeared where a company name usually goes. Checking both fields changed the totals for 12 lawmakers, with Anthropic accounting for three-quarters of the increase.

### Two boxes on a campaign filing

On April 29, two $3,500 entries in Rep. Brian Mast’s campaign records listed “machine learning researcher” as the employer. The occupation field said “Anthropic.” Two more $3,500 entries on May 11 put “member of technical staff” and “Anthropic” in the same order. [Mast for Congress, filing 2043226](https://docquery.fec.gov/dcdev/posted/2043226.fec)

Our [original investigation](https://ainewsiq.com/article/3c72907a-4a9b-4951-a76c-c77d20b0dfae) searched for company names in the employer field. It missed all four entries.

We repeated the search for eight companies, this time looking in both fields. Across 36 additional receipts, the filings put what reads like a job description in the employer field and a company name in the occupation field. The extra $41,934 brought the total from $4,944,514 to $4,986,448, a 0.85% increase. [Inspect the 36 receipts](https://ainewsiq.com/reports/open-models/added-receipts.csv)

We checked the additional entries against OpenFEC and the original electronic filings. These are individual contributions. A donor’s reported affiliation cannot tell us whether a company encouraged a donation or what the donor wanted.

[Explore the interactive timeline](https://ainewsiq.com/reports/open-models/campaign-audit.html) · [Download the data and code](https://ainewsiq.com/reports/open-models/big-eight-fec-audit.zip)

### One new recipient across eight searches

Anthropic accounted for $31,500 of the increase. The added receipts went to campaigns for Mast ($14,000), Don Beyer ($7,000), Vince Fong ($7,000) and Jared Moskowitz ($3,500). Moskowitz was the only one of the four with no previous Anthropic match in the campaign table. [Beyer filing](https://docquery.fec.gov/dcdev/posted/1994264.fec) · [Fong filing](https://docquery.fec.gov/dcdev/posted/1994385.fec) · [Moskowitz filing](https://docquery.fec.gov/dcdev/posted/2024027.fec)

The Amazon search added $4,270, Google $3,080, Meta $3,000 and Microsoft $84. The Microsoft increase came from 14 entries of $6 each for Sen. Mark Kelly. OpenAI, Nvidia and xAI had no additional matches under the same name rules. [All eight comparisons](https://ainewsiq.com/reports/open-models/campaign-audit.html#totals)

Amazon matches rose for Bill Hagerty ($2,500), Rudy Yakym ($1,000), Moskowitz ($500), Alexandria Ocasio-Cortez ($250) and Tammy Baldwin ($20). Google matches rose for Josh Harder ($2,000), Moskowitz ($1,000), Raphael Warnock ($50) and Ocasio-Cortez ($30).

Twelve lawmakers’ totals changed. Only one, Rep. Hank Johnson of Georgia, was new across all eight individual searches. A $3,000 entry in his campaign’s filing lists Meta as the occupation. He had already received payments from other companies’ political action committees. [Johnson filing](https://docquery.fec.gov/dcdev/posted/2026619.fec)

The number of members with an individual receipt rose from 315 to 316. Counting either an individual match or positive net payments from the connected PACs in the study, the number stayed at 428. No joint fundraising, outside advertising or lobbyist spending enters either count.

### Why $40,000 and $57,000 both appear for Mast

A [timeline published by Kevin Bass](https://github.com/kevinnbass/huang-three-chairmen-ties/blob/main/cards/png/07-in_order-mast.png) put Mast’s total at $57,000. Our original campaign table showed $26,000. Our broader network entry showed $43,000. Two choices explain the gap.

First, the four newly matched entries raise the campaign figure to $40,000. Second, the [Mast Victory Committee](https://docquery.fec.gov/dcdev/posted/1989553.fec), a separate joint fundraiser, reported $17,000. Adding those original receipts once yields $57,000.

Recipient filings attribute $9,000 of the joint receipts to Mast’s campaign, $5,000 to VALOR PAC and $3,000 to the National Republican Congressional Committee. Counting those allocations again would turn the same contributions into new money on paper. [FEC guidance on joint fundraising](https://www.fec.gov/help-candidates-and-committees/candidate-taking-receipts/joint-fundraising-representative/)

From April 29 through May 11, 2026, the campaign received $35,000 and the joint fundraiser received $17,000. That reproduces the $52,000 in Bass’s 13-day window. An earlier $5,000 campaign receipt completes the $57,000 total. AnthroPAC’s $2,500 payment is separate. [Follow the allocations](https://ainewsiq.com/reports/open-models/campaign-audit.html#scope)

### Who else had a concentrated run of receipts?

To compare like with like, we looked only at authorized campaign committees. We examined every complete 13-day window for 832 company and lawmaker combinations with individual receipts. Several campaigns exceeded Mast’s campaign-only peak of $35,000.

The largest was $53,500 in Anthropic matches at Angie Craig for Minnesota. The campaign reported $21,000 on June 30, $15,000 on July 1, $10,500 on July 2 and $7,000 on July 10. We checked all 16 entries in the [June filing](https://docquery.fec.gov/dcdev/posted/2011230.fec) and [July records](https://docquery.fec.gov/dcdev/posted/2003115.fec). All were in the original employer search.

Google matches reached $43,700 in a 13-day window for Mike Rounds and $40,250 for Jason Smith. Anthropic matches reached $40,000 for Jack Reed. Receipts can include two entries for one donor. [Compare dates and change the window](https://ainewsiq.com/reports/open-models/campaign-audit.html#timing)

We chose the window to test the Mast example and found each campaign’s maximum after examining the data. Fundraisers and filing deadlines can concentrate receipts. These dates alone cannot establish coordination or explain a committee vote.

### What changed in our committee comparison

The original article compared average Anthropic-matched individual receipts plus net AnthroPAC payments for 54 House Energy and Commerce members with 375 other matched representatives. The first group averaged $4,914.76, including members with no receipts. That figure held.

All $31,500 in new Anthropic matches went to campaigns outside the committee. The comparison group’s average rose from $3,063.73 to $3,147.73. That lowered the ratio from 1.60 to 1.56. A separate study covering two election cycles uses a different set of records. [Read the updated passage](https://ainewsiq.com/article/3c72907a-4a9b-4951-a76c-c77d20b0dfae#change-fec)

### What the review covers

We used the same November 26 roster of 533 members and the same 555 authorized committees matched to 528 of them. The remaining five members had no eligible committee match. We kept them out of the averages.

The [FEC bulk file](https://www.fec.gov/data/browse-data/?tab=bulk-data) dated December 13 covers our January 1, 2025 through November 23, 2026 window. Reporting after September was incomplete. We matched the same company names in both fields, counted each eligible submission once and kept signed adjustments. Separate refunds are outside the measure. For example, Lisa Blunt Rochester’s campaign separately reported returning $35,000 in the Anthropic series.

The audit recovered all 9,009 original individual entries and added 36. The separate 1,459 connected PAC records were unchanged. A further $2,000 in occupation matches at a leadership PAC and $250 at a joint fundraiser stayed outside the campaign total.

[Methods and limitations](https://github.com/TriunaLabs/open-models-policy-network/blob/v2026.12.15/audit/METHODS.md) · [Original campaign data](https://github.com/TriunaLabs/open-models-policy-network/blob/v2026.12.14.4/data/campaign_records.csv) · [FEC field definitions](https://www.fec.gov/campaign-finance-data/contributions-individuals-file-description/)
