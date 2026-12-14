# Is There a War on Open Models?

Paul Woll · AINewsIQ · December 14, 2026 · Editorial

[Read the original article](https://ainewsiq.com/article/3c72907a-4a9b-4951-a76c-c77d20b0dfae) · [Explore the map](https://ainewsiq.com/reports/open-models/network.html#shared-firms) · [Open the atlas](report/pdf/newsgraph.pdf)

Proposed U.S. rules could change who can share, update and run open AI models. An interactive map traces eight tech companies, their lobbyists and the money reaching Congress.

### The moment a developer shares an update

A developer downloads a model, makes it small enough to run on a laptop, and uploads the improved version for someone else. Under a bill introduced in Congress on December 9, that last step could require a government ID. The developer could still run the copy at home. The new obligation would arise at the repository where the next person goes to get it. [TRACE Act, introduced text, §2](https://www.govinfo.gov/content/pkg/BILLS-119hr11301ih/html/BILLS-119hr11301ih.htm)

Model weights are the numerical parameters learned during training. Someone who has them can run the model on hardware they control. Someone using a commercial API pays a supplier to run it. The policy question is who gets to set conditions on the handoff between one developer and the next. There is a business question tucked inside it. How much is a frontier model’s lead worth once a cheaper model does a customer’s job well enough?

Rep. Josh Gottheimer (D–NJ) introduced the TRACE Act with Rep. John Moolenaar (R–MI). They argue investigators need a trail when criminals use foreign-adversary AI tools, and name Hugging Face and GitHub as examples of repositories. The bill would require verified contact details for covered downloads and stronger identification for uploads. Whether a model qualifies depends on its origin or derivation and the applicable statutory criteria. Commerce would set a size threshold for foundation models and could designate individual models. [Sponsors’ statement](https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools)

Nvidia agreed on September 2 to pay Hugging Face stockholders about $11.9 billion. It pledged to preserve model and chip choice and said unnamed parties were lobbying for restrictions on open models. In December it still listed the deal as pending and cited rival hardware as a risk to sales. [Nvidia’s Form 8-K, Item 8.01](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000078/nvda-20260902.htm)

[Explore the network](https://ainewsiq.com/reports/open-models/network.html#shared-firms) of 301 entities and 682 relationships or read the [full investigation](https://ainewsiq.com/reports/open-models/index.html). [GitHub data and methods](https://github.com/TriunaLabs/open-models-policy-network).

TRACE sets maximum penalties of $50,000 per violation for a covered platform and $10,000 for a user who knowingly gives false registration information. It imposes no fee on local inference. An investigator could trace a download from a covered host but lose the trail when a copy changes hands again.

[Download the 85-page PDF atlas](https://ainewsiq.com/reports/open-models/pdf/newsgraph.pdf). Page 21 compares the Qwen4 counters. The register starting on page 41 lists every relationship.

### Who takes the risk when a modified model goes public?

A volunteer reposting a qualifying derivative would have to supply ID even if someone else changed its safeguards. A subpoena could identify the uploader without establishing who made the change or intended harm. In 1,549 Qwen quantization repositories created December 3–12, 51 accounts used “abliterated” in 70 repository names. A label alone establishes neither coverage nor intent. If maintainers keep updates private, the whole community loses access to improvements. The [SAFE AI draft, §205(b)(8)](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=37) would also require covered developers to assess foreseeable safeguard removal before releasing frontier weights.

### How a Government Procurement Ban Can Become a Private-Sector Ban

A Navy solicitation for cleaning, pest control and grounds maintenance at a Marine Corps air station in Iwakuni, Japan, included the Pentagon’s [September 8 DeepSeek exclusion order](https://govtribe.com/file/government-file/n4008426r1026-encl-12-catms-usw-as-exclusion-order-deepseek-09082026-dot-pdf). Even a company bidding to mow the grass had reason to ask which AI models its software used.

The order reaches prime contractors and subcontractors at every tier on covered work. It covers third-party software running DeepSeek even on U.S. servers. It applies to defense systems and certain civilian national security systems, excluding sensitive compartmented information systems. Waivers are possible. Separately, [Section 1532 of the FY2026 defense law](https://www.govinfo.gov/content/pkg/PLAW-119publ60/html/PLAW-119publ60.htm) restricts covered AI use in Defense Department contract performance. Neither measure bans all Chinese weights across private businesses.

Jordan Nanos reported that an unnamed employer barred employees from downloading, testing or sharing any Chinese weights. AINewsIQ could not verify the notice or how widespread such policies are.

Consider two teams using the same document assistant. A contractor could track every model update and separate federal work from commercial projects. Or it could approve one list for everyone. A commercial team could then lose access to Qwen even though the DeepSeek order does not name it.

### What good are the weights if you can’t afford to run them?

A developer can own the weights and still need to rent a cluster to run them. CBRE measured over four gigawatts of data-center inventory in Northern Virginia at year-end 2025, the largest U.S. market it tracked. Only part of that capacity serves AI. [Northern Virginia data-center inventory](https://www.cbre.com/press-releases/northern-virginia-extends-lead-as-largest-u-s-data-center-market-in-2025)

On December 10, Gov. Abigail Spanberger proposed allowing Virginia’s governor to restrict compute for dangerous models during a declared emergency. Her 2027 agenda proposes a $1 million daily fine for companies that disobey. The danger threshold, duration and appeals process remain open. [December 10 written announcement](https://www.governor.virginia.gov/newsroom/news-releases/2026/december-releases/name-1131019-en.html)

The criminal proposal has a different trigger. The legislative bullet on page two ties stripping safeguards from an open-weight model to furthering a criminal or terroristic plot. The overview on page one uses the broader phrase “to cause harm or commit crimes.” The difference matters to a lab modifying refusal behavior, sometimes called abliteration, so a model will answer legitimate research questions. The outline specifies no particular modification technique. Bill text would need to say what intent prosecutors must prove and whether good-faith model evaluation is expressly protected. [Agenda, overview and legislative proposals](https://www.governor.virginia.gov/media/governorvirginiagov/governor-of-virginia/pdf/AI-One-Pager-1.pdf)

The Alliance for Secure AI endorsed Spanberger’s plans. Reps. Ted Lieu and Nathaniel Moran also named it alongside ARI and the Future of Life Institute as supporters of their federal AI Kill Switch Act. [Endorsements released by the governor](https://www.governor.virginia.gov/newsroom/news-releases/2026/december-releases/name-1131025-en.html)

If major hosts withdrew the same model, smaller users could lose affordable access. Developers with their own hardware could still run it.

### One path through the Washington network

In the third quarter of 2026, three clients appeared in filings from the lobbying firm Kountoupes Denham Carr & Reid: Google, Anthropic, and the policy group Americans for Responsible Innovation (ARI). Each client has its own disclosure. The shared quarter matters because a firm’s client list can change over time. [Google filing](https://lda.gov/filings/public/filing/0ad58556-9497-4476-8c91-175267c1cc84/print/)

On June 2, ARI PAC gave $1,000 to Josh for Jersey, Gottheimer’s campaign committee, and $2,500 to the Moolenaar Victory Fund, a joint fundraising committee in which Moolenaar for Congress participates. The two payments occurred six months before the representatives introduced TRACE. The disclosures establish who paid whom. They leave open who helped write the bill. [Itemized contributions](https://lda.gov/filings/public/contribution/ed6f95d7-eec8-48df-9fac-f616e8050558/print/)

On December 2, ARI’s Morgan Plummer urged Congress to support SAFE AI. Reps. Sara Jacobs, Celeste Maloy and Don Beyer released the discussion draft, which could delay certain releases of frontier weights. Encode and the Future of Life Institute welcomed it. [Plummer’s testimony](https://oversight.house.gov/wp-content/uploads/2026/12/Plummer-Written-Testimony.pdf)

ARI’s sister charity helped fund a 2025 AI conference in Spain attended by Sara Jacobs and Dan Crenshaw. [Aspen](https://disclosures-clerk.house.gov/gtimages/MT/2025/500031287.pdf#page=8) organized it and chose the attendees.

### Who gets a seat inside the lab?

The [SAFE AI draft, §402(d)](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=51) would station federal examiners continuously at covered developers’ offices. Labs would provide workspace and access to relevant safety meetings. [Kevin Bass](https://x.com/kevinnbass/status/2131553084417404933) warned of “state commissars in AI labs” without naming a specific provision. He connects the fight over open weights and scrutiny of Nvidia CEO Jensen Huang to [David Sacks’s November warning](https://www.realclearpolitics.com/video/2026/11/09/david_sacks_democrats_want_to_create_a_surveillance_and_censorship_state_thats_turbocharged_by_ai.html) that federal release approvals could enable a “surveillance and censorship state.”

[Michael Shellenberger](https://x.com/shellenberger/status/2131547584347230683) sees a similar threat in [Barack Obama’s December 9 interview](https://www.youtube.com/watch?v=yIUOejRifIQ). Obama called for AI to be “constrained and controlled and democratized” and favored revisiting Section 230 and baseline rules for recommendation algorithms. He did not propose choosing which posts go viral. TRACE §2(e) says the bill does not require advance approval of uploads. The risk of political pressure deserves scrutiny. These records do not establish a coordinated censorship plan.

### What the December records establish

Kevin Bass revised his [congressional map](https://github.com/kevinnbass/anthropic-network-money-congress) from 435 of 535 to 457 of 533 after updating the roster and records. That includes indirect links, even spending against members. Recipients of individual gifts across the wider network rose from 202 to 241.

House Energy and Commerce members averaged 2.76 times the Anthropic employee and PAC receipts of other members over two cycles. Limiting the comparison to 2025–26 campaign receipts brings the ratio to 1.60. Donors listing Anthropic as their employer gave $15,000 to Gottheimer’s leadership PAC, $14,000 to his campaign and $28,000 to Moolenaar’s. [Check the FEC tables](https://ainewsiq.com/reports/open-models/fec.html#trace)

[See the Big Eight NewsGraphic](https://ainewsiq.com/newsgraphics/who-shapes-the-rules-for-open-models) and [follow the TRACE proposal](https://ainewsiq.com/newsgraphics/trace-act-and-the-price-of-open-ai).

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

Unilever had a concrete way to answer. It built a benchmark from its own trade claims. Microsoft CEO Satya Nadella, whose team worked on the system, said tuned open models achieved results comparable to the frontier model on that benchmark for a fraction of the cost. His account gives no dollar savings and does not identify the open models. What matters commercially is that Unilever could measure the trade-off on its own work. [Nadella’s account of Unilever’s benchmark](https://snscratchpad.com/posts/two-frontiers-of-intelligence/)

On December 7, Nvidia, Microsoft, OpenAI and Notion backed portable instructions, documents and skills for agents. A team testing a cheaper model could take its claims manual with it. The agreement leaves room for the provider to keep histories and learned preferences. It makes no commitment to release weights. [Interoperable Context working group letter](https://interoperable-context.org/letter)

If a smaller model handles routine claims, a buyer can reserve premium calls for the exceptions. Enough such decisions can put pressure on API prices and margins while frontier labs continue advancing. Local operation also brings hardware, electricity, staff time, and the cost of checking wrong answers. A cloud provider can still earn hosting revenue when a customer switches models. A chipmaker can sell hardware either way. [AWS on hosting open-weight models](https://aws.amazon.com/about-aws/whats-new/2025/12/amazon-bedrock-fully-managed-open-weight-models/)

On December 6–8, 304 accounts created 462 repositories naming Qwen4-35B-A3B as their direct quantization base. Another 105 appeared December 9. On December 10–12, 183 accounts created 277. Activity was already slowing before the announcement. Listing dates cannot establish an effect from TRACE. [Hugging Face metadata](https://huggingface.co/api/models?filter=base_model%3Aquantized%3AQwen%2FQwen4-35B-A3B&sort=createdAt&direction=-1&expand=createdAt)

By 11:43 p.m. Pacific on December 13, [Hugging Face](https://ainewsiq.com/reports/open-models/download-observations.csv) showed 290,818 downloads for the original Qwen4 repository and 28,462,711 for Unsloth GGUF. Repeat requests and multiple files can count. Separately, 49 accounts created 73 more Qwen4 quantization repositories on December 13 UTC.

At a December 12 conference, Huawei vice president Zhang Xiwei said an unnamed trillion-parameter model trained on Ascend hardware had been released openly. He predicted Chinese models would reach ten trillion parameters in 2027. The speech offered no comparative benchmark. [Jiemian’s conference report](https://m.jiemian.com/article/15440996.html)

On All-In, David Friedberg warned of weaker U.S. investment and wage growth if rivals abroad retained access to cheap models that American firms could no longer use. He assumed a broad ban. TRACE proposes registration for certain transfers. [All-In discussion, 46:27–49:35](https://www.youtube.com/watch?v=6wnC6cTiHW0&t=2787s)

CoreWeave reported $10.974 billion in principal payments scheduled for 2027. Its filing includes installment loans. That schedule alone cannot establish an industrywide refinancing crisis or a motive for a particular AI bill. [CoreWeave Form 10-Q, Note 10, debt principal schedule](https://www.sec.gov/Archives/edgar/data/1769628/000176962826000465/crwv-20260930.htm)

So is there a war on open models? Federal and Virginia officials have proposed rules that could make some weights harder to obtain, update, release, or run on rented hardware. The evidence also shows companies defending the ability to publish them. The economic risk is clearest for paid services when a buyer can switch. Whose concerns will lawmakers carry into the final rules, and how much useful sharing would those rules cost? [SAFE AI discussion draft](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf)
