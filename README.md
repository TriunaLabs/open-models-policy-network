# Is There a War on Open Models?

**AINewsIQ · Paul Woll · December 14, 2026**

What changes when a volunteer takes an open AI model, makes it cheaper to run and publishes the update? This archive follows the proposed rules, lobbying disclosures and campaign records behind that question.

[Read the article](https://ainewsiq.com/article/3c72907a-4a9b-4951-a76c-c77d20b0dfae) · [Explore the network](https://ainewsiq.com/reports/open-models/network.html#shared-firms) · [Download the research archive](https://ainewsiq.com/reports/open-models/research.zip) · [GitHub Releases](https://github.com/TriunaLabs/open-models-policy-network/releases)

[![Eight technology companies, shared lobbyists and selected PAC payments](report/assets/big-eight-preview.webp)](report/pdf/ainewsiq-big-eight-network.pdf)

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

The [85-page PDF atlas](report/pdf/newsgraph.pdf) covers [301 entities](data/entities.csv) and [682 relationships](data/relationships.csv) across 137 types. Page 21 compares Qwen4 download counters. Page 24 begins the entity index. Match the three-digit numbers from page 41 onward to the first column of the relationship table. The register includes 626 direct links. Its evidence grades distinguish 585 primary records, 90 secondary or inferred connections and seven unverified leads.

A connection can mean two firms shared a lobbyist or a committee spent money **against** a candidate. A contribution alone cannot establish why a bill was introduced or how a member voted.

## Work offline

Download the research ZIP, extract it and open **report/index.html** in a browser. The interactive map and tables work locally. Source documents and other external links require internet access. Download the PDFs to use their internal navigation in a PDF reader.

From the extracted directory, run `python scripts/reproduce.py` with Python 3.10 or later. The script checks the exported tables against the frozen HTML data, reconciles campaign totals, counts publishing accounts and verifies file hashes. It needs no API key or third-party modules.

[Methods and limits](METHODS.md) · [Submit a correction](CONTRIBUTING.md) · [Version history](CHANGELOG.md)

© 2026 AINewsIQ. Third-party materials remain subject to their respective terms. This archive links to the original records and identifies the material used.
