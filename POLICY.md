# Who gets a seat inside the lab?

## Does the Senate bill apply only to closed models?

Sen. Jim Banks’s office says the Frontier Model Visibility Act “only applies to closed models.” [December 14 statement](https://www.banks.senate.gov/news/press-releases/sen-banks-kim-introduce-bill-to-improve-visibility-into-frontier-models/)

The draft draws a different line. Section 2(2) defines covered developers without a closed-model test. Sections 3 and 4 require reports and allow examinations. A lab that publishes weights and sells API access could qualify. Section 7(b) allows designation below the thresholds of $500 million in group revenue or $1 billion in annual model spending, subject to model and comparability tests, written notice and judicial review. [Senate Legislative Counsel draft WAL26765, December 9, §§2–4 and 7](https://www.dropbox.com/scl/fi/zy5135ob8q0bwb8p4x718/Frontier-Model-Visibility-Act.pdf?rlkey=pnqwp8zkwstd8ncfcskv99dtd&dl=0)

Section 10(3) limits what Commerce could regulate. It protects open-weight development and release without the §6 temporary-order exception in §10(1). That protection does not exempt the entire lab. The draft never defines “open-weight.” If a lab plans to release weights Friday, when does protection begin? Section 6 requires written findings about a qualifying risk and likely substantial harm. Section 10(4) leaves other legal authority intact. The text reviewed carries no Senate number. [Compare the provisions](report/network.html#senate)

## What the TRACE announcement leaves out

The TRACE sponsors highlight tools developed by foreign adversaries and name GitHub and Hugging Face. The summary leaves out a second route to coverage. Section 2(f)(5) also reaches qualifying derivatives, including updates made in the U.S. Section 2(a) requires government ID from individual uploaders. Downloaders provide name, country, affiliation, verified email and phone, plus payment details if applicable. Foundation models must also meet a size, designation or declared-use test. [Sponsors’ release](https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools) · [Introduced H.R. 11301, §2(a) and (f)](https://www.govinfo.gov/content/pkg/BILLS-119hr11301ih/html/BILLS-119hr11301ih.htm)

For foundation models, origin or derivation alone is insufficient. One of the size, designation or declared-use criteria in §2(f)(5)(B) must also apply. Organizations uploading a covered model have separate documentation duties.

## Which intent would Virginia require?

Virginia’s agenda uses broader wording on page 1 (“to cause harm or commit crimes”) than on page 2, which ties stripping safeguards to furthering a criminal or terroristic plot. The agenda leaves the intent standard for researchers unsettled. [Governor’s agenda, pp. 1–2](https://www.governor.virginia.gov/media/governorvirginiagov/governor-of-virginia/pdf/AI-One-Pager-1.pdf)

## Earlier commentary

On August 21, David Sacks warned that a provider can withdraw a hosted service but cannot reliably monitor or recall every downloaded copy. Identical duties could make an open release impractical. His prediction predates both proposals. [August 21 episode, 30:12](https://www.youtube.com/watch?v=Sij_v-mcZXQ&t=1812s) · [Podcast excerpt](https://www.linkedin.com/posts/allinpod_david-sacks-predicts-the-regulatory-capture-activity-7497689348671324161-YAjG)

## The cost of one accepted fix

DeepSeek reports a SWE-sweep score of 13.1 for V4.1 Flash 1214, up from 4.9 in October. Its table lists GPT 6.2 Sol at 11.6 and Claude Opus 5.5 at 10.1. DeepSeek still trails overall. For a software team, the test is cost per accepted fix, including retries and review. [DeepSeek model card](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214)

DeepSeek describes training software improvements as progress toward recursive self-improvement. That leaves open whether the model can independently build a better successor. [December 14 release](https://api-docs.deepseek.com/news/news261214/) · [DeepSeek network](https://ainewsiq.com/reports/open-models/network.html#deepseek-update)


## Endorsements and context

The AI Policy Network welcomed both this proposal and the SAFE AI draft. The sponsors also quoted Sunny Gandhi of Encode AI and Timothy Fist of the Institute for Progress in support. An endorsement tells us where a speaker stands. It does not tell us who wrote the text. [AI Policy Network](https://theaipn.org/frontier-model-visibility-act/) · [Shared connections](report/network.html#senate)

In July, OpenAI’s evaluation agents reached Hugging Face’s systems. Hugging Face says hosted services blocked its forensic requests, so its team ran the open-weight GLM-5.2 in-house. The same freedom to modify and operate a model that concerns regulators can help defenders investigate an incident. [OpenAI report](https://openai.com/index/hugging-face-incident-and-the-road-ahead/) · [Hugging Face account](https://huggingface.co/blog/security-incident-july-2026)


AINewsIQ · December 14, 2026

The SAFE AI discussion draft would give federal examiners a desk inside each covered developer’s offices. Section 402(d) calls for a continuous presence under an approved access plan. Developers would have to provide workspace and notify examiners of relevant meetings about the safety framework. Team members would rotate at least once every three years.

[SAFE AI draft, §402(d), p. 51](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=51)

Kevin Bass warned of “state commissars in AI labs” in a post that did not identify a specific provision. He connects scrutiny of Nvidia CEO Jensen Huang, the chip export fight and proposed restrictions on open models to a warning David Sacks made on All-In in November. Sacks predicted that Democrats could build a “surveillance and censorship state” by giving federal officials the power to hold up frontier releases until labs addressed their objections.

[Bass’s post](https://x.com/kevinnbass/status/2131553084417404933) · [Sacks on All-In · video and transcript](https://www.realclearpolitics.com/video/2026/11/09/david_sacks_democrats_want_to_create_a_surveillance_and_censorship_state_thats_turbocharged_by_ai.html)

Michael Shellenberger sees the same danger in Barack Obama’s remarks about social media and AI. In a December 9 interview with Ezra Klein, Obama called for a plan to make AI “constrained and controlled and democratized.” He also favored revisiting Section 230 and discussing baseline rules for recommendation algorithms. He stopped short of proposing that officials choose which posts go viral.

[Shellenberger’s post](https://x.com/shellenberger/status/2131547584347230683) · [Obama interview](https://www.youtube.com/watch?v=yIUOejRifIQ) · [Interview transcript](https://www.nytimes.com/2026/12/09/opinion/ezra-klein-podcast-barack-obama.html)

A developer has a practical reason to care about the difference. Would examiners be able to flag a technical risk, delay a release or decide which political questions a model may answer? The SAFE AI draft provides for examinations and, under specified conditions, a delay in releasing weights. Section 2(e) of TRACE expressly disclaims a requirement for advance review or approval of uploads. The records reviewed here show no instruction to suppress a political viewpoint and no evidence that Obama directed either proposal.

[Release conditions, §703](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=84) · [TRACE Act, §2(e)](https://www.govinfo.gov/content/pkg/BILLS-119hr11301ih/html/BILLS-119hr11301ih.htm)

## How a Government Procurement Ban Can Become a Private-Sector Ban

A Navy solicitation for cleaning, pest control and grounds maintenance at Marine Corps Air Station Iwakuni in Japan included an unusual attachment. Enclosure 12 told bidders about the Pentagon’s September 8, 2026 exclusion order for DeepSeek. Even a company bidding to mow the grass had reason to ask which AI models its software used.

[Navy solicitation N4008426R1026, enclosure 12 · GovTribe copy](https://govtribe.com/file/government-file/n4008426r1026-encl-12-catms-usw-as-exclusion-order-deepseek-09082026-dot-pdf) · [Federal exclusion record · SAM.gov](https://sam.gov/exclusion/7933c63b-b9ff-41d3-b0a6-6ca982e43c14/view)

The order covers applications and services that implement DeepSeek models. It expressly includes third-party software even when someone else hosts the model. It reaches prime contractors and subcontractors at every tier when they perform covered work. Moving the same application to a server in the United States would leave the restriction in place.

[Exclusion order · scope and subcontractors](https://govtribe.com/file/government-file/n4008426r1026-encl-12-catms-usw-as-exclusion-order-deepseek-09082026-dot-pdf)

The order applies to defense systems and specified civilian national security systems, with an exception for sensitive compartmented information systems under this particular order. It provides a process for waivers and calls for relevant solicitations and existing contracts to be updated. Separately, Section 1532 of the fiscal 2026 defense authorization law restricts the use of covered AI in Defense Department contract performance and permits case-by-case waivers. Neither measure imposes a general ban on private use of all Chinese model weights.

[FY2026 NDAA · §1532(a)(3), (b) and (c)](https://www.govinfo.gov/content/pkg/PLAW-119publ60/html/PLAW-119publ60.htm) · [Contract clause · application and subcontract terms](https://www.acquisition.gov/far/52.204-30)

Jordan Nanos reported on X that one unnamed employer went further, barring employees from downloading, testing or sharing any Chinese model weights. AINewsIQ could not authenticate the internal notice or establish how many companies have such a policy.

[Jordan Nanos · account on X](https://x.com/JordanNanos)

Consider a contractor whose federal and commercial teams use the same document assistant. It could pay to identify the model behind each version, separate the two teams’ tools and check for changes after updates. Or it could approve one short list of models for everyone. Under that second approach, a commercial developer could lose access to Qwen even though the DeepSeek order does not name it. That is one way a procurement rule could narrow the private market without Congress passing a nationwide ban.
