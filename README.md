# Is There a War on Open Models?

**AINewsIQ · Paul Woll · December 14, 2026**

What changes when a volunteer takes an open AI model, makes it cheaper to run and publishes the update? This archive follows the proposed rules, lobbying disclosures and campaign records behind that question.

[Read the article](https://ainewsiq.com/article/3c72907a-4a9b-4951-a76c-c77d20b0dfae) · [Explore the network](https://ainewsiq.com/reports/open-models/network.html#shared-firms) · [Download the research archive](https://ainewsiq.com/reports/open-models/research.zip) · [GitHub Releases](https://github.com/TriunaLabs/open-models-policy-network/releases)

## December 15, 2026 · Campaign finance update

The employer-only comparison remains reproducible. We added occupation to the search and recovered 36 more campaign entries totaling $41,934. All $31,500 of the new Anthropic matches went to House campaigns outside Energy and Commerce, reducing its committee-to-other-House ratio from 1.60 to 1.56.

[Read the follow-up](https://ainewsiq.com/article/8bb5f112-83d2-46b9-8de4-332d6655b557) · [Explore receipts](https://ainewsiq.com/reports/open-models/campaign-audit.html) · [Methods](audit/METHODS.md) · [36 new records](audit/added_receipts.csv)

## What changed since first publication?

December 14, 2026 · Pacific time

| Time | Edition | Changes |
| --- | --- | --- |
| 6:00 a.m. | First edition | The investigation opened with TRACE, the costs of sharing models and the Washington network. It included 301 entities, 682 relationships, the atlas and both NewsGraphics. |
| 10:41 p.m. | Senate proposal | Added the Frontier Model Visibility Act, a 12-page reference guide and records 683–691. The network grew to 306 entities. |
| 10:58 p.m. | Release timing and competition | Added the question of when a planned release qualifies, David Sacks’s August remarks and DeepSeek’s results. Records 692–700 brought the total to 314 entities. |
| 11:13 p.m. | Political claims checked | Compared the Senate sponsors’ description with the developer test, traced U.S. derivatives under TRACE and distinguished two descriptions of criminal intent in Virginia’s agenda. |

[Compare changed passages](https://ainewsiq.com/reports/open-models/updates.html) · [First published article](https://github.com/TriunaLabs/open-models-policy-network/blob/v2026.12.14/ARTICLE.md) · [Original files](https://github.com/TriunaLabs/open-models-policy-network/releases/tag/v2026.12.14)

[![Eight technology companies, shared lobbyists and selected PAC payments](report/assets/big-eight-preview.webp)](report/pdf/ainewsiq-big-eight-network.pdf)

## Political claims and the underlying texts

[Compare the documents](POLICY.md) · [Senate provisions](report/network.html#senate) · [Guide, page 8](report/pdf/reference-guide.pdf#page=8)

The Senate developer test, TRACE’s treatment of derivatives and Virginia’s two descriptions of criminal intent each change how readers should understand the public summary.

## Release timing and model economics · December 14

[Senate orders and coverage](https://ainewsiq.com/reports/open-models/network.html#senate) · [DeepSeek results](https://ainewsiq.com/reports/open-models/network.html#deepseek-update) · [Sacks’s August warning](https://ainewsiq.com/reports/open-models/network.html#sacks-warning)

What protects tomorrow’s open release today? See page 8 of the guide and page 10 of the atlas. Pages 9–10 of the guide examine DeepSeek’s reported SWE-sweep result and earlier commentary about monitoring copies.

## Senate announcement

[Read the 12-page reference guide](report/pdf/reference-guide.pdf) · [Explore the Senate proposal](https://ainewsiq.com/reports/open-models/network.html#senate) · [Compare the bill texts](POLICY.md)

On December 14, Sens. Jim Banks (R–IN) and Andy Kim (D–NJ) announced the Frontier Model Visibility Act. Covered developers would report to Commerce at least quarterly and notify it within 72 hours of qualifying national security events. The draft limits the authority it would confer over open weights. It does not override other laws. [Section 10, page 11](https://www.dropbox.com/scl/fi/zy5135ob8q0bwb8p4x718/Frontier-Model-Visibility-Act.pdf?rlkey=pnqwp8zkwstd8ncfcskv99dtd&dl=0)

## Where to start

| Question | Evidence |
| --- | --- |
| Which firms represent multiple clients? | [64 client relationships across 26 firms](data/lobbying.csv) · [Watch the overlaps on the map](https://ainewsiq.com/reports/open-models/network.html#shared-firms) |
| Who received campaign contributions? | [Campaign summary](data/campaign_totals.csv) · [10,468 source-linked records](data/campaign_records.csv) |
| What are the eight companies asking for? | [Statements, speakers and dates](data/company_positions.csv) · [Big Eight NewsGraphic](report/pdf/ainewsiq-big-eight-network.pdf) |
| What would TRACE change? | [TRACE NewsGraphic](report/pdf/ainewsiq-trace-newsgraphic.pdf) · [Reporting](ARTICLE.md) |
| How far can a defense restriction reach? | [DeepSeek and the Iwakuni solicitation](https://ainewsiq.com/reports/open-models/index.html#procurement) · [Order and statute](POLICY.md#how-a-government-procurement-ban-can-become-a-private-sector-ban) |
| What powers would examiners have? | [Commentary and bill text](POLICY.md) |
| How quickly did Qwen4 variants spread? | [Repository observations](report/quantization-repositories.csv) · [Download counters](report/download-observations.csv) · [Publishing windows](data/publishing_windows.csv) |

The [85-page PDF atlas](report/pdf/newsgraph.pdf) covers [314 entities](data/entities.csv) and [700 relationships](data/relationships.csv) across 146 types. Page 21 compares Qwen4 download counters. Page 24 begins the entity index. Match the three-digit numbers from page 41 onward to the first column of the relationship table. The register includes 645 direct links. Its evidence grades distinguish 603 primary records, 90 secondary or inferred connections and seven unverified leads.

A connection can mean two firms shared a lobbyist or a committee spent money **against** a candidate. A contribution alone cannot establish why a bill was introduced or how a member voted.

## Work offline

Download the research ZIP, extract it and open **report/index.html** in a browser. The interactive map and tables work locally. Source documents and other external links require internet access. Download the PDFs to use their internal navigation in a PDF reader.

From the extracted directory, run `python scripts/reproduce.py` with Python 3.10 or later. The script checks the exported tables against the frozen HTML data, reconciles campaign totals, counts publishing accounts and verifies file hashes. It needs no API key or third-party modules.

[Methods and limits](METHODS.md) · [Submit a correction](CONTRIBUTING.md) · [Version history](CHANGELOG.md)

© 2026 AINewsIQ. Third-party materials remain subject to their respective terms. This archive links to the original records and identifies the material used.
