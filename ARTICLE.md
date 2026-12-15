# Is There a War on Open Models?

Paul Woll · AINewsIQ · December 14, 2026 · Editorial

[Read the original article](https://ainewsiq.com/article/3c72907a-4a9b-4951-a76c-c77d20b0dfae) · [Explore the map](https://ainewsiq.com/reports/open-models/network.html#shared-firms) · [Open the atlas](report/pdf/newsgraph.pdf)

Proposed U.S. rules could change who can share, update and run open AI models. An interactive map traces eight tech companies, their lobbyists and the money reaching Congress.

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

### The moment a developer shares an update

A developer downloads a model, shrinks it for a laptop and shares the update. Under the [TRACE Act introduced December 9](https://www.govinfo.gov/content/pkg/BILLS-119hr11301ih/html/BILLS-119hr11301ih.htm), uploading a covered model could require government ID. Running the same copy at home would not.

### Does the Senate bill apply only to closed models?

[Sen. Jim Banks’s office](https://www.banks.senate.gov/news/press-releases/sen-banks-kim-introduce-bill-to-improve-visibility-into-frontier-models/) says the Frontier Model Visibility Act “only applies to closed models.”

The draft draws a different line. In the [December 9 draft](https://www.dropbox.com/scl/fi/zy5135ob8q0bwb8p4x718/Frontier-Model-Visibility-Act.pdf?rlkey=pnqwp8zkwstd8ncfcskv99dtd&dl=0), §2(2) defines covered developers without a closed-model test. Sections 3–4 require at least quarterly reports, notice within 72 hours for qualifying events and risk-based examinations. A lab that publishes weights and sells API access could qualify. Section 7(b) allows designation below the thresholds of $500 million in group revenue or $1 billion in annual model spending, subject to model and comparability tests, written notice and judicial review.

Section 6 allows temporary orders before an activity begins, with written findings of national security risk and likely substantial harm. Section 10(3) protects open-weight development and release without the §6 temporary-order exception in §10(1). That protection does not exempt the entire lab. The draft never defines “open-weight.” If a lab plans to release weights Friday, when does protection begin? Section 10(4) preserves authority under other laws. [Senate map](https://ainewsiq.com/reports/open-models/network.html#senate)

### Who has to register under TRACE?

[Reps. Josh Gottheimer and John Moolenaar](https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools) highlight tools developed by foreign adversaries and name GitHub and Hugging Face. The summary leaves out a second route to coverage. [Section 2(f)(5)](https://www.govinfo.gov/content/pkg/BILLS-119hr11301ih/html/BILLS-119hr11301ih.htm) also reaches qualifying derivatives, including updates made in the U.S. Section 2(a) requires government ID from individual uploaders. Downloaders provide name, country, affiliation, verified email and phone, plus payment details if applicable. Foundation models must also meet a size, designation or declared-use test.

Nvidia agreed on September 2 to pay Hugging Face stockholders about $11.9 billion. It pledged to preserve model and chip choice and said unnamed parties were lobbying for restrictions on open models. In December it still listed the deal as pending and cited rival hardware as a risk to sales. [Nvidia’s Form 8-K, Item 8.01](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000078/nvda-20260902.htm)

[314 entities and 700 records](https://ainewsiq.com/reports/open-models/network.html#shared-firms) · [Full investigation](https://ainewsiq.com/reports/open-models/index.html)

TRACE sets maximum penalties of $50,000 per violation for a covered platform and $10,000 for a user who knowingly gives false registration information. It imposes no fee on local inference.

[12-page reference guide](https://ainewsiq.com/reports/open-models/pdf/reference-guide.pdf) · [85-page atlas](https://ainewsiq.com/reports/open-models/pdf/newsgraph.pdf)

### Who takes the risk when a modified model goes public?

A volunteer reposting a qualifying derivative would have to supply ID even if someone else changed its safeguards. A subpoena could identify the uploader without establishing who made the change or intended harm. In 1,549 Qwen quantization repositories created December 3–12, 51 accounts used “abliterated” in 70 repository names. A label alone establishes neither coverage nor intent. If maintainers keep updates private, the whole community loses access to improvements. The [SAFE AI draft, §205(b)(8)](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=37) would also require covered developers to assess foreseeable safeguard removal before releasing frontier weights.

### How a Government Procurement Ban Can Become a Private-Sector Ban

A Navy solicitation for cleaning, pest control and grounds maintenance at a Marine Corps air station in Iwakuni, Japan, included the Pentagon’s [September 8 DeepSeek exclusion order](https://govtribe.com/file/government-file/n4008426r1026-encl-12-catms-usw-as-exclusion-order-deepseek-09082026-dot-pdf). Even a company bidding to mow the grass had reason to ask which AI models its software used.

The order reaches prime contractors and subcontractors at every tier on covered work. It covers third-party software running DeepSeek even on U.S. servers. It applies to defense systems and certain civilian national security systems, excluding sensitive compartmented information systems. Waivers are possible. Separately, [Section 1532 of the FY2026 defense law](https://www.govinfo.gov/content/pkg/PLAW-119publ60/html/PLAW-119publ60.htm) restricts covered AI use in Defense Department contract performance. Neither measure bans all Chinese weights across private businesses.

Jordan Nanos reported that an unnamed employer barred employees from downloading, testing or sharing any Chinese weights. AINewsIQ could not verify the notice or how widespread such policies are.

A contractor adopting one company-wide rule could also exclude Qwen, which the order does not name.

### What good are the weights if you can’t afford to run them?

A developer can own the weights and still need to rent a cluster to run them. CBRE measured over four gigawatts of data-center inventory in Northern Virginia at year-end 2025, the largest U.S. market it tracked. Only part of that capacity serves AI. [Northern Virginia data-center inventory](https://www.cbre.com/press-releases/northern-virginia-extends-lead-as-largest-u-s-data-center-market-in-2025)

On December 10, Gov. Abigail Spanberger proposed allowing Virginia’s governor to restrict compute for dangerous models during a declared emergency. Her 2027 agenda proposes a $1 million daily fine for companies that disobey. The danger threshold, duration and appeals process remain open. [December 10 written announcement](https://www.governor.virginia.gov/newsroom/news-releases/2026/december-releases/name-1131019-en.html)

Virginia’s agenda uses broader wording on page 1 (“to cause harm or commit crimes”) than on page 2, which ties stripping safeguards to furthering a criminal or terroristic plot. The agenda leaves the intent standard for researchers unsettled. [Agenda, overview and legislative proposals](https://www.governor.virginia.gov/media/governorvirginiagov/governor-of-virginia/pdf/AI-One-Pager-1.pdf)

The Alliance for Secure AI endorsed Spanberger’s plans. Reps. Ted Lieu and Nathaniel Moran also named it alongside ARI and the Future of Life Institute as supporters of their federal AI Kill Switch Act. [Endorsements released by the governor](https://www.governor.virginia.gov/newsroom/news-releases/2026/december-releases/name-1131025-en.html)

If hosts withdrew a model, users without sufficient hardware could lose access.

### One path through the Washington network

In the third quarter of 2026, three clients appeared in filings from the lobbying firm Kountoupes Denham Carr & Reid: Google, Anthropic, and the policy group Americans for Responsible Innovation (ARI). Each client has its own disclosure. The shared quarter matters because a firm’s client list can change over time. [Google filing](https://lda.gov/filings/public/filing/0ad58556-9497-4476-8c91-175267c1cc84/print/)

On June 2, ARI PAC gave $1,000 to Josh for Jersey, Gottheimer’s campaign committee, and $2,500 to the Moolenaar Victory Fund, a joint fundraising committee in which Moolenaar for Congress participates. The two payments occurred six months before the representatives introduced TRACE. The disclosures establish who paid whom. They leave open who helped write the bill. [Itemized contributions](https://lda.gov/filings/public/contribution/ed6f95d7-eec8-48df-9fac-f616e8050558/print/)

On December 2, ARI’s Morgan Plummer urged Congress to support SAFE AI. Reps. Sara Jacobs, Celeste Maloy and Don Beyer released the discussion draft, which could delay certain releases of frontier weights. Encode and the Future of Life Institute welcomed it. [Plummer’s testimony](https://oversight.house.gov/wp-content/uploads/2026/12/Plummer-Written-Testimony.pdf)

ARI’s sister charity helped fund a 2025 AI conference in Spain attended by Sara Jacobs and Dan Crenshaw. [Aspen](https://disclosures-clerk.house.gov/gtimages/MT/2025/500031287.pdf#page=8) organized it and chose the attendees.

### Who gets a seat inside the lab?

On August 21, [David Sacks](https://www.youtube.com/watch?v=Sij_v-mcZXQ&t=1812s) warned that a provider can withdraw a hosted service but cannot reliably monitor or recall every downloaded copy. Identical duties could make an open release impractical. His prediction predates both proposals.

The [SAFE AI draft, §402(d)](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=51) would station federal examiners continuously at covered developers’ offices. Labs would provide workspace and access to relevant safety meetings. [Kevin Bass](https://x.com/kevinnbass/status/2131553084417404933) warned of “state commissars in AI labs” without naming a specific provision. He connects the fight over open weights and scrutiny of Nvidia CEO Jensen Huang to [David Sacks’s November warning](https://www.realclearpolitics.com/video/2026/11/09/david_sacks_democrats_want_to_create_a_surveillance_and_censorship_state_thats_turbocharged_by_ai.html) that federal release approvals could enable a “surveillance and censorship state.”

[Michael Shellenberger](https://x.com/shellenberger/status/2131547584347230683) sees a similar threat in [Barack Obama’s December 9 interview](https://www.youtube.com/watch?v=yIUOejRifIQ). Obama called for AI to be “constrained and controlled and democratized” and favored revisiting Section 230 and baseline rules for recommendation algorithms. He did not propose choosing which posts go viral. TRACE §2(e) says the bill does not require advance approval of uploads. The risk of political pressure deserves scrutiny. These records do not establish a coordinated censorship plan.

### What the December records establish

Kevin Bass revised his [congressional map](https://github.com/kevinnbass/anthropic-network-money-congress) from 435 of 535 to 457 of 533 after updating the roster and records. That includes indirect links, even spending against members. Recipients of individual gifts across the wider network rose from 202 to 241.

December 15 update · Our [two-field FEC audit](https://ainewsiq.com/article/8bb5f112-83d2-46b9-8de4-332d6655b557) lowered the 2025–26 Energy and Commerce ratio from 1.60 to 1.56. All $31,500 in added Anthropic matches went to campaigns outside the committee. The separate two-cycle estimate remains 2.76. Gottheimer’s campaign received $14,000 and Moolenaar’s $28,000 in individual matches. Jersey Values PAC received $15,000 separately.

### Where the eight companies disagree

Microsoft’s Brad Smith asked Congress to pass “comprehensive and ambitious AI safety legislation.” His proposal includes checks on customers accessing high-risk capabilities through cloud services. OpenAI’s Chris Lehane called for “mandatory, capability-based national AI safety regulation” and urged that obligations track frontier capabilities. Someone downloading weights to run on a laptop encounters a different point of control from someone renting advanced cloud compute. [Microsoft’s proposal](https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/)

Anthropic’s Dario Amodei urged a crackdown on “industrial-scale distillation operations” while defending the public value of open weights. Meta’s Mark Zuckerberg argued for protecting the ability to learn from what a model makes observable. Amazon signed a coalition letter calling for caution about restrictions on open models. Those positions diverge on what developers should be allowed to learn and share. [Anthropic](https://www.anthropic.com/news/position-open-weights-models)

Anthropic’s inaugural National Security and Public Sector Advisory Council included former senators Roy Blunt and Jon Tester, former CIA deputy director David S. Cohen and former acting defense secretary Patrick M. Shanahan. An advisory appointment alone tells us nothing about lobbying on a particular bill. [Anthropic’s announcement and inaugural roster](https://www.anthropic.com/news/introducing-the-anthropic-national-security-and-public-sector-advisory-council)

Other company statements concern adjacent fights. Google backed a federal remedy for unauthorized digital replicas. Nvidia disputed the premise that its overseas chip sales deprive U.S. buyers. In court, xAI challenged California’s training-data disclosure law on trade-secret grounds. The NewsGraphic identifies the speaker and policy for each quotation. Reading the eight statements as endorsements of TRACE would give readers the wrong story. [Google’s Senate testimony](https://www.judiciary.senate.gov/imo/media/doc/2025-05-21_pm_testimony_carlos.pdf)

The [Frontier Model Forum](https://www.frontiermodelforum.org/updates/frontier-model-forum-establishes-technical-committee-to-advance-white-house-voluntary-commitments/) convened a technical committee on testing, internal controls and board oversight. That is public evidence of companies working together on oversight. The records reviewed here establish no agreement to suppress open weights.

### Which TIME story did Tarbell fund?

Billy Perrigo wrote TIME’s Person of the Year profile of Anthropic CEO Dario Amodei. He was writing for TIME in 2021, before the Tarbell Center for AI Journalism existed. Tarbell backed his [May 2025 Orb story](https://time.com/7288387/sam-altman-orb-tools-for-humanity/) and hosted him as a speaker. It also placed Harry Booth at TIME in 2024–25.

Manifund’s grant tracker Trace attributes $23.1M of $26.0M in tracked awards to Coefficient (88.8%). Tarbell says Coefficient supplied less than half its 2026 budget. Its 2025 audit reports 71% from an unnamed donor. Coefficient lists $4.02M and $15.96M for Longview general support. The Survival and Flourishing Fund (SFF) recommended $522,000 from Jaan Tallinn for Longview. Its Tarbell entries name Tallinn for $1.91M in base recommendations plus up to $200k conditional. [Grant ledger](https://survivalandflourishing.fund/recommendations)

The Casey and Family Foundation’s FY2025 return names trustees David C. Marble and Jennifer Hartman. The C W Marble Trust #1 supplied all $25,270,366 in contribution revenue. Casey paid Longview $1M and Tarbell $162,500 directly. Good Ventures separately reported $75k for Longview. Longview’s 2025 filing lists $173k for METR. We could not identify who financed Longview’s gift to Tarbell. [Casey return](https://projects.propublica.org/nonprofits/organizations/276364101/202631319349100533/full)

Holden Karnofsky once helped run Open Philanthropy and is married to Daniela Amodei. Tallinn and Moskovitz invested in Anthropic. The [TIME profile](https://time.com/article/2026/12/10/person-of-the-year-2026-dario-amodei/) discloses Salesforce’s investment and Benioff’s ownership of TIME. Salesforce Ventures invested $50M in 2023. Salesforce reported a $5.1B carrying value in October 2026. Former TIME executive editor Naina Bajekal leads communications at Coefficient. Tarbell says donors cannot select grantees or fellows and newsrooms retain control. It denied involvement in the cover. TIME said its editors selected Amodei independently. [Crosson’s response](https://x.com/CillianCrosson/status/2131832236949590524).

[Trace the grants and read the responses](https://ainewsiq.com/reports/open-models/index.html#media).

### How long is a frontier lead worth paying for?

Microsoft CEO [Satya Nadella](https://snscratchpad.com/posts/two-frontiers-of-intelligence/) says tuned open models matched frontier results on Unilever’s trade claims test at a fraction of the cost. He gave no dollar figures or model names.

[DeepSeek reports](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214) a SWE-sweep score of 13.1 for V4.1 Flash 1214, up from 4.9 in October. Its table lists GPT 6.2 Sol at 11.6 and Claude Opus 5.5 at 10.1. DeepSeek still trails overall. For a software team, the test is cost per accepted fix, including retries and review.

DeepSeek describes training software improvements as progress toward [recursive self-improvement](https://api-docs.deepseek.com/news/news261214/). That leaves open whether the model can independently build a better successor.

On December 7, Nvidia, Microsoft, OpenAI and Notion backed portable instructions, documents and skills for agents. A team testing a cheaper model could take its claims manual with it. The agreement leaves room for the provider to keep histories and learned preferences. It makes no commitment to release weights. [Interoperable Context working group letter](https://interoperable-context.org/letter)

Outsourcing exceptions while handling routine work locally can squeeze API margins even as frontier models improve. Local costs include hardware, power and staff. [Cloud providers](https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-bedrock-fully-managed-open-weight-models/) can still earn hosting fees. Chipmakers can sell hardware either way.

On December 6–8, 304 accounts created 462 repositories naming Qwen4-35B-A3B as their direct quantization base. Another 105 appeared December 9. On December 10–12, 183 accounts created 277. Activity was already slowing before the announcement. Listing dates cannot establish an effect from TRACE. [Hugging Face metadata](https://huggingface.co/api/models?filter=base_model%3Aquantized%3AQwen%2FQwen4-35B-A3B&sort=createdAt&direction=-1&expand=createdAt)

By 11:43 p.m. Pacific on December 13, [Hugging Face](https://ainewsiq.com/reports/open-models/download-observations.csv) showed 290,818 downloads for the original Qwen4 repository and 28,462,711 for Unsloth GGUF. Repeat requests and multiple files can count. Separately, 49 accounts created 73 more Qwen4 quantization repositories on December 13 UTC.

At a December 12 conference, Huawei vice president Zhang Xiwei said an unnamed trillion-parameter model trained on Ascend hardware had been released openly. He predicted Chinese models would reach ten trillion parameters in 2027. The speech offered no comparative benchmark. [Jiemian’s conference report](https://m.jiemian.com/article/15440996.html)

On All-In, David Friedberg warned of weaker U.S. investment and wage growth if rivals abroad retained access to cheap models that American firms could no longer use. He assumed a broad ban. TRACE proposes registration for certain transfers. [All-In discussion, 46:27–49:35](https://www.youtube.com/watch?v=6wnC6cTiHW0&t=2787s)

CoreWeave reported $10.974 billion in principal payments scheduled for 2027. Its filing includes installment loans. That schedule alone cannot establish an industrywide refinancing crisis or a motive for a particular AI bill. [CoreWeave Form 10-Q, Note 10, debt principal schedule](https://www.sec.gov/Archives/edgar/data/1769628/000176962826000465/crwv-20260930.htm)

Is there a war on open models? The proposals point in different directions. The clearest commercial pressure comes when buyers can switch. How much useful sharing would lawmakers sacrifice for a traceable transfer? [SAFE AI discussion draft](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf)
