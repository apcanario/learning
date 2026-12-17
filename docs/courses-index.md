# Courses index

The live index: the courses in progress, the staleness dates and the courses to come; the finished courses' unit tables are in `docs/courses-index-archive.md` (P30-F17, 17 Nov 2026). Every course and every unit in the Learning Project, in build order, with status, the model that wrote it, the search flag and where the unit lives. State as of 30 October 2026 (User Experience family and course IA added 29 October, IA1 and IA2 written 30 October, IA3, IA4, IA5, IA6 and IA7 written 3 November, IA8, IA9 and IA10 9 November, IA11, IA12, DD-IA1, DD-IA2 and DD-IA3 10 November; Personal Mythology: end of the third Fable review session, plus the decisions of 28 October in `pm-status-2026-10-28.md` and `academy.md`, and A1 to A5 done: the site is Academy; Brand + AI v7.3, B2 filed, DD-B3 added, P27 figures in A2, A9, B2; Brand + AI v7.8 on 29 Oct 2026, Audit 2 run; v8.0, A3 filed; v8.1, B5 filed; v8.2, A4 filed; v8.5 to v8.7, A5, B7 and A7 filed 1–2 Nov 2026; v8.8 and v8.9, A8 and B6 filed 2 Nov 2026; v9.0, B8 filed 2 Nov 2026; v9.1, DD-A1 filed 2 Nov 2026; v9.2, DD-B1 filed 2 Nov 2026; v9.3, DD-A2 filed 2 Nov 2026, course A complete; v9.4, DD-B2 filed 3 Nov 2026, both courses complete; User Experience v5, 3 Nov 2026, the syllabus review S-1: aims and the dependency map on every brief, four briefs closed at their seams, the Perqo register; User Experience v6, 3 Nov 2026, IA3 filed; User Experience v7, 3 Nov 2026, IA4 filed; User Experience v8, 3 Nov 2026, IA5 filed; User Experience v9, 3 Nov 2026, IA6 filed; User Experience v10, 4 Nov 2026, IA7 filed; User Experience v11, 9 Nov 2026, IA8 filed; User Experience v12, 9 Nov 2026, IA9 filed; User Experience v13, 9 Nov 2026, IA10 filed; User Experience v14, 10 Nov 2026, IA11 filed; User Experience v15, 10 Nov 2026, IA12 filed; User Experience v16, 10 Nov 2026, DD-IA1 filed; User Experience v17, 10 Nov 2026, DD-IA2 filed; User Experience v18, 10 Nov 2026, DD-IA3 filed, the course's fifteen units written; Personal Brand (public) v2 and v3, 12 Nov 2026, PB1 and PB2 filed; Personal Brand v15, 15 Nov 2026, Audits 1 to 4 run). Update a row whenever a unit is filed or audited (method.md §7). `kit/index_check.py` checks every unit row, count line and staleness date against the syllabi, `kit/provenance.json`, the vault and the data files; `kit/verify.py` runs it. The notes, review rows and audit counters are not checked (the counters wait for S3).

Paths, all in the repo https://github.com/apcanario/learning: `kit/` is the Personal Mythology kit; `vault/` is `courses/`. Units not yet written show the vault path they will be filed at.

## Hubs

| Hub | Page | Link | Built from |
|---|---|---|---|
| Academy | The one site: the Academy home listing every course by track, with the Changelog and the Backlog; Greece and Rome in full (syllabi, every report); Brand + AI as two courses (A, B), each with its units, briefs, build order, bibliography and changelog; User Experience with its first course IA (coming soon, 29 Oct 2026); the eight history courses to come | https://claude.ai/artifact/WwmQpUSqAUJvrcmLczppEH (version 55 onward, 28 Oct) · GitHub Pages: https://apcanario.github.io/academy/ (`kit/deploy.sh` through the public repo `apcanario/academy`) | kit `build.py` from `kit/courses.py` (`family` history or markdown; markdown through `kit/mdcourse.py`), `shell.css` = `design/theme.css`; A1, A3 and A2 of `academy.md` done 28 Oct: the build is `kit/academy/`, a shell plus one file per report fetched on navigation (sizes in `kit/README.md`); publish with `kit/publish_files.py` |

A5 done 28 Oct 2026: the Brand + AI units are read from the vault, `courses/brand-ai/` (no copy under `generator/`); a new course of either family is a folder plus a `kit/courses.py` entry (since S-DEC1, 20 Nov 2026: a folder whose `course.toml` is the entry; no existing file under `kit/` is edited (a history course adds its folder `kit/<id>/`)).

A4 done 28 Oct 2026: every course has a generated "How it was built" page (`#greece-built`, `#rome-built`, `#brand-a-built`, `#brand-b-built`; `kit/howbuilt.py`).

A3 done 28 Oct 2026: the Brand + AI courses are read in Academy (`#brand-a`, `#brand-b`; each unit at `#read-<code>`, the superseded research at `#read-audience-growth`), built by `kit/build.py` through `kit/mdcourse.py` from `vault/brand-ai/course.toml` (its `[pack]`, read by `kit/pack.py`). The Brand + AI hub artifact and the Audience Growth artifact are retired.

Retired 28 October 2026 (deleted): the standalone Hellas Syllabus and Roma Syllabus artifacts, and the three stray draft pages (r-3.2, r-3.3, r-11.6). The site's `#syllabus` and `#rome-syllabus` panels are the only published syllabi; `courses/greece/inputs/greek-syllabus.html` and `courses/rome/inputs/roman-syllabus.html` (in `kit/` until S-DEC5, 20 Nov 2026) remain as build inputs.

## Audits

The Fable stage is closed (S-NOAUDIT, 15 Nov 2026; Pedro): no further Fable audit or Fable fresh check of any course, and no audit counter. The audits that ran keep their rows in the tables below and their reports in `audits/` and `kit/audits/` as the record. Every new unit still gets its fresh check before filing (`method.md` §5), and every unit written with search on gets the staleness check six months after writing (`method.md` §6; the dates are in the staleness table).

## Staleness checks due (search-on units)

The checks of 16 May 2027 also re-read BW6's live-read product facts and DD-BW3's four export and session pages, though both units are search off (syllabus review BW-1, F51, F119).

| Unit | Written | Check due |
|---|---|---|
| A2 | 28 Oct 2026 (rewrite) | 28 Apr 2027 |
| A6 | 28 Oct 2026 (rewrite) | 28 Apr 2027 |
| A9 | 28 Oct 2026 (rewrite) | 28 Apr 2027 |
| B1 | 28 Oct 2026 (search on: Anthropic product facts) | 28 Apr 2027 |
| B2 | 28 Oct 2026 (search on: lineups, prices, plan rules, benchmarks) | 28 Apr 2027 |
| DD-B3 | 29 Oct 2026 (search on: practitioners' posts, repositories, papers) | 29 Apr 2027 |
| A8 | 2 Nov 2026 (search on: tax thresholds and rates, Segurança Social, consumer and advertising law, platform terms) | 2 May 2027 |
| B8 | 2 Nov 2026 (search on: plan limits, usage windows, prices, context windows, caching, retention, memory and Project behaviour) | 2 May 2027 |
| DD-A1 | 2 Nov 2026 (search on: creators' channel counts, dates, statements and income, from their own pages, trackers and the press) | 2 May 2027 |
| DD-IA1 | 10 Nov 2026 (search on: five products' public pages and their makers' documents, every observation dated) | 10 May 2027 |
| DD-IA2 | 10 Nov 2026 (search on: published figures on findability failure and its cost, each with its source, sample, date and label; US wage statistics) | 10 May 2027 |
| PB1 | 12 Nov 2026 (search on: YouTube and Instagram benchmarks, thresholds and the 2027 Partner Program change, vendor datasets, one equipment price) | 12 May 2027 |
| PB3 | 12 Nov 2026 (search on: platform-use surveys, the platforms' statements on discovery and reach, vendor reach, shelf-life and Shorts datasets, email benchmarks and one plan price) | 12 May 2027 |
| PB6 | 12 Nov 2026 (search on: YouTube's help pages and blog on recommendations, traffic sources, CTR, retention, Shorts, search and the 2027 Partner Program change; executive statements in the press; vendor datasets) | 12 May 2027 |
| PB7 | 12 Nov 2026 (search on: Instagram's ranking, creators and Meta pages, its head's statements in the press, the Instagram changes of 2025 and 2026, vendor datasets on reach and engagement by format) | 12 May 2027 |
| PB8 | 13 Nov 2026 (search on: YouTube's and Instagram's branded-content and copyright pages, the FTC, the CMA and ASA, the EU's consumer and data-protection texts, the ICO, the IPOs' search tools, tax pages of the EU, HMRC and the IRS, peer-reviewed work on disclosure and creator wellbeing) | 13 May 2027 |
| PB9 | 13 Nov 2026 (search on: YouTube's Partner Programme, Shopping and fan-funding pages, Instagram's and Meta's creator pages, affiliate, product, newsletter and payment platforms' fee pages, vendor and platform datasets on brand deals and paid conversion, the CMA and FTC, the EU's and UK's VAT pages, peer-reviewed work on disclosure and sponsorship load, CTT's tariff) | 13 May 2027 |
| DD-PB1 | 13 Nov 2026 (search on: creators' own sites, newsletters and channel pages, vidIQ and Social Blade-type trackers, Tubefilter, the press on six creators, Instagram's and YouTube's launch posts for Reels and Shorts) | 13 May 2027 |
| BW1 | 15 Nov 2026 (search on: Anthropic, OpenAI and Google help and API pages on context windows, memory, plans and prices; research papers; the model lineup) | 15 May 2027 |
| BW2 | 15 Nov 2026 (search on: Anthropic's models, effort, pricing, plan and help pages and launch posts; OpenAI's and Google's pricing and reasoning pages; Artificial Analysis's leaderboard and model pages; research papers; the model lineup and prices) | 15 May 2027 |
| BW5 | 15 Nov 2026 (search on: spec-driven practice and tool pages from Anthropic, GitHub, AWS Kiro, OpenAI and Google; research papers on spec-first agents and task length; design-doc, decision-record and changelog practice) | 15 May 2027 |
| BW9 | 16 Nov 2026 (search on: Claude Code's pages on how it works, permission modes, subagents, checkpointing, best practices, costs, security, skills and scheduled tasks; Anthropic's posts on its multi-agent research system, prompt-injection defences in browser use and how its teams use Claude Code; OpenAI's prompt-injection post and agent-building guide; Gemini CLI's subagents, sandboxing and checkpointing pages; METR's developer-productivity study and its 2026 update; Willison's and Karpathy's posts and Karpathy's keynote; Greshake et al. on indirect prompt injection) | 16 May 2027 |
| BW10 | 16 Nov 2026 (search on: Anthropic's pricing, usage-limit, Fable, usage-credit, context-window, research, memory, projects, incognito and sensitive-data help pages; its Privacy Center pages on retention, training and the model-improvement setting; its consumer-terms post of 2025 and memory post of 2026; Claude Code's pages on costs, prompt caching and scheduled tasks; the API's prompt-caching and Agent Skills pages; Anthropic's multi-agent research post; OpenAI's Data Controls FAQ and prompt-caching guide; Google's Gemini Apps privacy hub and limits page and the Gemini API's context-caching page) | 16 May 2027 |
| DD-BW1 | 16 Nov 2026 (search on: Karpathy's posts, talk transcription, interview, repositories and gist, read directly or through named reproductions (Willison's blog, Thread Reader App); the press on his move to Anthropic; Y Combinator's AI Startup School page; Anthropic's Building effective agents, Effective context engineering and the April 2025 Claude Code best-practices post; OpenAI's agent-building guide and GPT-4.1 prompting guide; Willison's posts and guides on vibe coding, agentic engineering, the lethal trifecta and labelling model-written pull requests; Mollick's post of 9 Nov 2026; the jagged-frontier paper and its Organization Science version; Autor et al.'s NBER paper; Reed's workflow, GitHub's Spec Kit post and Kiro's launch post; the chain-of-thought, self-consistency, ReAct and Sprague et al. papers; Claude Code's subagents page, OpenAI's reasoning page, Gemini's thinking page, Gemini CLI's GEMINI.md page and its subagents post) | 16 May 2027 |
| SP9 | 18 Nov 2026 (search on: the IOC consensus statement on mental health in elite athletes, its Mental Health in Elite Athletes Toolkit and the Sport Mental Health Recognition Tool 1 (read on the ISSF's page; the tool's PDF and the consensus's Table 4 to be tried again); the coach-role Delphi and FEPSAC's position statements; the sleep, REDs and sport-injury consensus statements; the youth-athlete prevalence, risk-factor, perfectionism and coach-wellbeing reviews and the Gouttebarge et al. (2019) meta-analysis; NSPCC Sport's and the U.S. Center for SafeSport's codes; Sport Integrity Australia's page on ADHD medication and WADA's Prohibited List) | 18 May 2027 |
| DD-SP1 | 19 Nov 2026 (search on: the IOC consensus statements on harassment and abuse (2016) and on interpersonal violence and safeguarding (2024, read on the IOC's copy); NSPCC Sport's pages on concerns, contact, changing facilities, online safety, positions of trust, grooming, overnight trips and the reporting law; the UK Home Office factsheet on the Crime and Policing Act 2026; the U.S. Center for SafeSport's 2025 MAAPP; Sport Integrity Australia's reporting page and Abuse-Free Sport's page; prevalence, coach-abuse, bullying and safeguarding-progress studies) | 19 May 2027 |
| DD-SP2 | 19 Nov 2026 (search on: the Female Athlete Triad Coalition's 2025 consensus update and the IOC's REDs consensus statement; systematic reviews of weight cycling in youth combat sports, of body image and eating disorders in athletes, of weight control in young elite athletes, of maturity prediction in youth football, of REDs biomarkers and of maturation and fitness; narrative and clinical reviews on weight cycling, eating disorders in athletes, muscularity-oriented disordered eating, gymnasts' growth and body dysmorphic disorder; primary studies of coach and parent weight pressure, rapid weight loss, eating-disorder risk and muscle dysmorphia; the weigh-in and weight rules of United World Wrestling, British Taekwondo, the Irish Judo Association and World Rowing, each dated on its own page) | 19 May 2027 |
| SCE1 | 21 Nov 2026 (search on: Gartner's supply chain execution glossary entry, Magic Quadrant index (its Distributed Order Management row, held finding f4, to be re-opened), DOM Magic Quadrant abstract, 2024 methodology note, Magic Quadrant FAQ, Ombuds and independence pages, and Peer Insights market and review-sourcing pages; Forrester's Wave methodology and citation guidelines; MIT FreightLab; the CMR Convention and FAR 47.001; the MHI and Deloitte 2026 report announcement; to try again: Gartner's Magic Quadrant method, content compliance and ERP glossary pages) | 21 May 2027 |
| SCE6 | 24 Nov 2026 (search on: Gartner's WMS glossary entry, its Peer Insights WMS market page and its Magic Quadrant index; the 1 June 2022 WMS Magic Quadrant, read in a reprint; to try again: the 29 April 2026 WMS Magic Quadrant (document 7780053) and its "Midmarket Context" companion; NIST SP 800-145; the GS1 Logistic Label Guideline; Abendroth et al. (2024) and Light (2001, abstract); the Modern Materials Handling article on cloud WMS, claim C8) | 24 May 2027 |
| SCE8 | 27 Nov 2026 (search on: Gartner's Magic Quadrant for Transportation Management Systems of 30 March 2026, read in a reprint (to try again: Gartner's own abstract page), its glossary TMS entry, and its Peer Insights TMS, real-time transportation visibility, freight audit and payment, and vehicle routing and scheduling market pages (to try again: the rest of the routing definition); X12's 204, 210 and 214 pages; five O*NET occupation pages; FMCSA's 2024 Pocket Guide and its broker-transparency docket, with whether the 2024 proposal became final; 49 CFR §371.3; the 2025 Third-Party Logistics Study; APQC's outbound transport cost measure; Rodrigue, 6th ed., and Cengage's pages for Novack et al.; MIT CTL's FreightLab page; Staudt et al. (2026) and Evangelista et al. (2013), claim C11) | 27 May 2027 |
| SCE9 | 27 Nov 2026 (search on: Gartner's Magic Quadrant and Critical Capabilities for Distributed Order Management of 12 Nov 2026, read as abstract pages (to try again: either report in a reprint), and its Peer Insights DOM market page; X12's 850 page and its 004010X358 example 02 (855, 860); GS1's EANCOM ORDERS and ORDRSP pages; three O*NET occupation pages; the FTC's business guide to the Mail, Internet, or Telephone Order Merchandise Rule (to try again: 16 CFR Part 435); Directive 2011/83/EU Articles 9, 16 and 18 in legislation.gov.uk's copy, Directive (EU) 2019/2161 Article 4, Directive (EU) 2023/2673 in the Council's adopted text (PE-CONS 37/23) and the European Commission's consumer rights directive page (to try again: EUR-Lex's Official Journal texts, Article 13, and whether Directive (EU) 2024/825 changes Articles 9 or 18); Hübner et al. (2016), Hoang and Breugelmans (2023), and Acimovic and Graves (2015), Xu et al. (2005), Gallino and Moreno (2014), Ishfaq et al. (2016) and Cui et al. (2024) in abstract; Kellogg Insight's 2013 account of Gallino and Moreno's study) | 27 May 2027 |
| SCE11 | 28 Nov 2026 (search on: Gartner's "The B2B Buying Journey" page (undated), its press release of 13 Apr 2022 on the survey of late 2021 and its 2026 Tech Buying Behavior Study page; ARC Advisory Group's "Warehouse Management System Selection" page (to try again: its second address); Forrester's abstracts RES181465 and RES182379; Johnston and Bonoma (1981), Ehret, Johnston and Ritter (2024), Bonoma's HBR Classic R0607P description, Verville and Halingten (2002, two papers), Das Neves, Fenn and Sulcas (2004), Olson, Johansson and de Carvalho (2012), Howcroft and Light (2008, 2010), Brown et al. (2002), Venkatesh and Davis (2000) and He and King (2008); to try again: Gartner's buying-guide, toolkit and market-guide document pages (failed 28 Nov 2026), Webster and Wind (1972) at SAGE, Ehret et al.'s ScienceDirect page and He and King's DOI at the publisher) | 28 May 2027 |
| SCE12 | 28 Nov 2026 (search on: Gartner's "The B2B Buying Journey" page (undated), its "How do I use a Gartner Magic Quadrant?" page, its Peer Insights "About us" page and its press releases of 12 Jul 2022, 7 May 2025 and 9 Mar 2026; Gartner Digital Markets' "2025 Software Buying Trends Report" and "About" pages; G2's release of 29 Jan 2026 and its "Research Scoring Methodologies" page; TrustRadius's release of 15 Jul 2026; Forrester's Wave methodology (modified 28 Apr 2026); Info-Tech's RFP process, ERP vendor demonstration script template and vendor demo pages; ARC Advisory Group's two "Warehouse Management System Selection" pages; the Washington DES RFI (7 Feb 2024), the Alabama ABC Board RFP (17 Jul 2024), the Pinellas County Sheriff's Office RFP 24-01 (12 Jan 2024), Mississippi RFP 4459 Attachment A and Birmingham's RFP Section 4; the UK Bid Evaluation guidance note (May 2021), VITA 24.3.1 and New Zealand Government Procurement's evaluation panel page; Grewal et al. (2015), Verville and Halingten (2002), Bernroider and Koch (2001), Baki and Çakar (2005), Howcroft and Light (2008, 2010), Jalkala and Salminen (2009) and Salminen and Möller (2006); to try again: Gartner's buying-guide, toolkit and market-guide document pages (failed 28 Nov 2026), Webster and Wind (1972) at SAGE, Ehret et al.'s ScienceDirect page and Verville and Halingten (2003) at its publisher) | 28 May 2027 |
| SCE16 | 29 Nov 2026 (search on: Manhattan Associates' Form 10-K for 2025 at the SEC (to try again: its last 66,777 characters); WiseTech Global's Annual Report 2026 (ASX announcement of 13 Oct 2026) and its 2025 Annual Report; Descartes Systems Group's Form 40-F for the year ended 31 Jan 2026 (cover only; to try again: Exhibit 99.2); Interact Analysis's press release of 25 Jun 2024; ARC Advisory Group's WMS market page; Gartner's press release of 7 Apr 2026 (to try again: the abstracts of its Market Share Analysis of 20 May 2026 and Forecast Analysis of 25 Aug 2025 for supply chain management software, and of its 2026 Magic Quadrant for Supply Chain Management Suites); Forrester RES173702 (abstract); Fraunhofer IIS/SCS's TOP 100 2024/2025 executive summary; Peerless Research Group's 2026 Outlook Survey in Logistics Management and the Supply Chain 24/7 article on its Software/Automation Outlook 2026 (to try again: the Modern Materials Handling article); Farrell and Klemperer (2007), the authors' 2004 draft and RePEc (to try again: the DOI at the publisher); Furneaux and Wade (2011), Lerner, Sørensen and Strömberg (NBER WP 14623) and Fracassi, Previtero and Sheen (NBER WP 27435), abstracts; to try again: CSCMP's State of Logistics page for the measured year, APQC's measure definitions and Ellram (1995)) | 29 May 2027 |
| SCE17 | 29 Nov 2026 (search on: Gartner's Magic Quadrant for Warehouse Management Systems of 1 June 2022 and its Magic Quadrant for Transportation Management Systems of 30 March 2026, read in copies on vendors' hosts; the abstract page of its Magic Quadrant for Distributed Order Management of 12 Nov 2026; its "How do I use a Gartner Magic Quadrant?" page, its Flex Reprints "Reprint Focused Guidelines" and its Peer Insights DOM market page; Infor's and Oracle's pages on the 2026 WMS Magic Quadrant (date and analysts only); to try again: the 29 April 2026 WMS Magic Quadrant (7780053) and its Critical Capabilities (7786153), Gartner's method page, FAQ and content compliance policy, the Peer Insights TMS and WMS pages, and the buying-guide and market-guide document pages 6046867, 5206663 and 7369930 (F142); Forrester's blog post of 8 May 2025 on the OMS Wave (its Wave methodology as SCE1 read it); Nucleus Research's "Understanding the Value Matrix" (X222), its releases of the 2025 TMS (14 Oct 2025) and WMS (11 Nov 2025) matrices and the 2026 OMS matrix (21 Apr 2026), its 2026 TMS (13 Oct 2026) and WMS (10 Nov 2026) matrices as summary pages and its research index, first page (to try again: the 2026 full vendor lists); IDC's MarketScape page (to try again: IDC's own pages for its 2026 TMS MarketScape and its 2026 MarketScape on AI-enabled order orchestration for retail); G2's TMS, order management and mid-market WMS pages; Manhattan Associates' Form 10-K for 2025, Item 1; WiseTech Global's Annual Report 2026 (its first 200,000 characters); Investor.gov's "How to Read an 8-K", ASX Guidance Note 8 and gov.uk's PSC guidance (version 4) and summary guidance (19 Nov 2025); Pollock and Williams (2009), the author's version (to try again: the publisher's page)) | 29 May 2027 |
| DD-SCE1 | 29 Nov 2026 (search on: the 2025 Third-Party Logistics Study (its respondent section read in full) and NTT DATA's pages for the 2026 and 2027 studies (gated; to try again: either report if a public copy exists); the University of Tennessee's page of 8 June 2026 on the study; C.H. Robinson's, GXO's and RXO's Forms 10-K for 2025 (to try again: GXO's Note 2 and Item 7 against a second copy); Maloni (2006), published version (to try again: whether the journal is peer-reviewed); Selviaridis and Spring (2007), Marasco (2008), Andersson and Norrman (2002), Selviaridis and Norrman (2014), Lukassen and Wallenburg (2010) and Jamili, van den Berg and de Koster (2025), abstracts at repository or index records (to try again: the publishers' pages, F294); HKQF unit LOCUOM402B; TU Darmstadt's SyD3 page; MIT CTL's summary of 7 Mar 2023; FMCSA's docket FMCSA-2023-0257 page, the Federal Register notice 2025-02707 and 49 CFR §371.3 in the Legal Information Institute's copy (to try again: the eCFR's §371.3 and the reginfo.gov record for RIN 2126-AC63, F95); CCJ of 31 Aug 2026, trade press, on the supplemental proposal; to add: one European-listed logistics provider's filing, F293) | 29 May 2027 |
| CE4 | 17 Dec 2026 (search on: ancient-DNA work on the origin of the Celtic languages) | 17 Jun 2027 |

## Finished courses

The unit tables of the finished courses (Brand + AI, User Experience, Personal Brand, Building with AI, Sport Psychology, and Personal Mythology's Greece and Rome) are in `docs/courses-index-archive.md` since 17 Nov 2026 (P30-F17). `kit/index_check.py` checks both files as one index, `kit/thin.py` reads both and writes a row where it finds it, and their staleness dates stay in the table above. A REWRITE verdict on any unit, archived or not, is recorded in the Staleness section of this file, so the rewrite gate is read here alone.

## Supply Chain Execution (public)

The public course **SCE · Supply Chain Execution for Product Teams**, created 19 Nov 2026 (row S-SCE0; syllabus drafted the same day on Fable 5.2, `docs/supply-chain-execution-syllabus.md`): written for someone who builds, sells or implements order, warehouse or transport software, or is moving into that work, with no operations background, an exception to the single-reader rule; the reader is the persona in each brief's preamble. Adapted from nothing: no source units; a seed bibliography of 41 references, 37 checked for existence only (3 seen only secondhand, 1 not opened) (`vault/supply-chain-execution/notes/bibliography.md`). The running case is three fictional operations, Corvane, Ostrel Foods and Tandric Logistics, and three fictional vendors, Halvern Systems, Varnby Software and Kestrow (`vault/supply-chain-execution/notes/case-facts.md`). Eighteen core units in an opening and three parts, and two deep dives, in the Supply Chain track, the first of its courses. 20 of 20 written. A unit is written when its file is in `courses/supply-chain-execution/` (the folder appears with the first one). Briefs: the course's Briefs page in Academy (`vault/supply-chain-execution/briefs.md`, with the Aim lines in `vault/supply-chain-execution/course.toml`). Build order: the Build order page, in syllabus order, with a gate after SCE6 (row P-SCE6); search on for SCE1, SCE6, SCE8, SCE9, SCE11, SCE12, SCE16, SCE17 and DD-SCE1. Sourcing: `docs/sourcing-standard.md` Parts 1 and 8. Syllabus flags: `vault/supply-chain-execution/notes/syllabus-flags.md`. Decisions: `docs/public-courses.md`. Prompts: `docs/supply-chain-execution-prompts.md`, printed by `kit/next_prompt.py`. Fresh checks: `audits/supply-chain-execution/`.

| # | Unit | Course | Title | Status | Model | Search | Path |
|---|---|---|---|---|---|---|---|
| 1 | SCE1 | SCE | The map, the words and the evidence | written 21 Nov 2026 (W-SCE1; fresh check `audits/supply-chain-execution/fresh-check-SCE1.md`, fix: 28 edits applied, 2 held) | Opus 5.5 | on | `courses/supply-chain-execution/SCE1-the-map-the-words-and-the-evidence.md` |
| 2 | SCE2 | SCE | Inbound and storage | written 21 Nov 2026 (W-SCE2; fresh check `audits/supply-chain-execution/fresh-check-SCE2.md`, fix: 27 edits applied, 0 held) | Opus 5.5 | off | `courses/supply-chain-execution/SCE2-inbound-and-storage.md` |
| 3 | SCE3 | SCE | Outbound: release, pick, pack, ship | written 24 Nov 2026 (W-SCE3; fresh check `audits/supply-chain-execution/fresh-check-SCE3.md`, keep: 22 edits applied, 0 held) | Opus 5.5 | off | `courses/supply-chain-execution/SCE3-outbound-release-pick-pack-ship.md` |
| 4 | SCE4 | SCE | Inventory and control | written 24 Nov 2026 (W-SCE4; fresh check `audits/supply-chain-execution/fresh-check-SCE4.md`, fix: 33 edits applied, 0 held) | Opus 5.5 | off | `courses/supply-chain-execution/SCE4-inventory-and-control.md` |
| 5 | SCE5 | SCE | The floor: people, devices and machines | written 24 Nov 2026 (W-SCE5; fresh check `audits/supply-chain-execution/fresh-check-SCE5.md`, fix: 15 edits applied, 0 held) | Opus 5.5 | off | `courses/supply-chain-execution/SCE5-the-floor-people-devices-and-machines.md` |
| 6 | SCE6 | SCE | The warehouse system as a product | written 24 Nov 2026 (W-SCE6; fresh check `audits/supply-chain-execution/fresh-check-SCE6.md`, fix: 14 edits applied, 0 held) | Opus 5.5 | on | `courses/supply-chain-execution/SCE6-the-warehouse-system-as-a-product.md` |
| 7 | SCE7 | SCE | Transportation in practice | written 24 Nov 2026 (W-SCE7; fresh check `audits/supply-chain-execution/fresh-check-SCE7.md`, keep: 17 edits applied, 1 held) | Opus 5.5 | off | `courses/supply-chain-execution/SCE7-transportation-in-practice.md` |
| 8 | SCE8 | SCE | The transport system as a product | written 27 Nov 2026 (W-SCE8; fresh check `audits/supply-chain-execution/fresh-check-SCE8.md`, fix: 14 edits applied, 2 held) | Opus 5.5 | on | `courses/supply-chain-execution/SCE8-the-transport-system-as-a-product.md` |
| 9 | SCE9 | SCE | Order management | written 27 Nov 2026 (W-SCE9; fresh check `audits/supply-chain-execution/fresh-check-SCE9.md`, fix: 41 edits applied, 0 held) | Opus 5.5 | on | `courses/supply-chain-execution/SCE9-order-management.md` |
| 10 | SCE10 | SCE | The seams | written 28 Nov 2026 (W-SCE10; fresh check `audits/supply-chain-execution/fresh-check-SCE10.md`, fix: 21 edits applied, 1 held) | Opus 5.5 | off | `courses/supply-chain-execution/SCE10-the-seams.md` |
| 11 | SCE11 | SCE | The buying committee | written 28 Nov 2026 (W-SCE11; fresh check `audits/supply-chain-execution/fresh-check-SCE11.md`, keep: 21 edits applied, 2 held) | Opus 5.5 | on | `courses/supply-chain-execution/SCE11-the-buying-committee.md` |
| 12 | SCE12 | SCE | The sale | written 28 Nov 2026 (W-SCE12; fresh check `audits/supply-chain-execution/fresh-check-SCE12.md`, fix: 12 edits applied, 7 held) | Opus 5.5 | on | `courses/supply-chain-execution/SCE12-the-sale.md` |
| 13 | SCE13 | SCE | Users by role | written 28 Nov 2026 (W-SCE13; fresh check `audits/supply-chain-execution/fresh-check-SCE13.md`, fix: 16 edits applied, 2 held) | Opus 5.5 | off | `courses/supply-chain-execution/SCE13-users-by-role.md` |
| 14 | SCE14 | SCE | Implementers and administrators | written 28 Nov 2026 (W-SCE14; fresh check `audits/supply-chain-execution/fresh-check-SCE14.md`, fix: 16 edits applied, 2 held) | Opus 5.5 | off | `courses/supply-chain-execution/SCE14-implementers-and-administrators.md` |
| 15 | SCE15 | SCE | Demo versus shift | written 29 Nov 2026 (W-SCE15; fresh check `audits/supply-chain-execution/fresh-check-SCE15.md`, fix: 12 edits applied, 1 held) | Opus 5.5 | off | `courses/supply-chain-execution/SCE15-demo-versus-shift.md` |
| 16 | SCE16 | SCE | Money | written 29 Nov 2026 (W-SCE16; fresh check `audits/supply-chain-execution/fresh-check-SCE16.md`, fix: 33 edits applied, 0 held) | Opus 5.5 | on | `courses/supply-chain-execution/SCE16-money.md` |
| 17 | SCE17 | SCE | Reading the field | written 29 Nov 2026 (W-SCE17; fresh check `audits/supply-chain-execution/fresh-check-SCE17.md`, fix: 29 edits applied, 0 held) | Opus 5.5 | on | `courses/supply-chain-execution/SCE17-reading-the-field.md` |
| 18 | SCE18 | SCE | Capstone: one strategy memo | written 29 Nov 2026 (W-SCE18; fresh check `audits/supply-chain-execution/fresh-check-SCE18.md`, keep: 17 edits applied, 0 held) | Opus 5.5 | off | `courses/supply-chain-execution/SCE18-capstone-one-strategy-memo.md` |
| 19 | DD-SCE1 | SCE | Deep dive: the logistics provider's business | written 29 Nov 2026 (W-DD-SCE1; fresh check `audits/supply-chain-execution/fresh-check-DD-SCE1.md`, fix: 22 findings applied, 3 of them as extra exact replacements; the repository-record reading accepted and carried as F294; quality review `audits/supply-chain-execution/quality-review-DD-SCE1-2026-11-29.md`, fix: 12 applied, 2 held) | Opus 5.5 | on | `courses/supply-chain-execution/DD-SCE1-deep-dive-the-logistics-providers-business.md` |
| 20 | DD-SCE2 | SCE | Deep dive: peak and exceptions | written 29 Nov 2026 (W-DD-SCE2; fresh check `audits/supply-chain-execution/fresh-check-DD-SCE2.md`, fix: 24 findings applied, 9 extra exact replacements; quality review `audits/supply-chain-execution/quality-review-DD-SCE2-2026-11-29.md`, fix: 18 applied, 0 held) | Opus 5.5 | off | `courses/supply-chain-execution/DD-SCE2-deep-dive-peak-and-exceptions.md` |

## Supply Chain Planning (public)

The public course **SCP · Supply Chain Planning for Product Teams**, created 22 Nov 2026 (row S-SCP0; syllabus designed 21 Nov 2026 on Fable 5.2, `docs/supply-chain-planning-syllabus.md`): written for someone who builds, sells or implements planning software with no planning background, an exception to the single-reader rule; the reader is the persona in each brief's preamble. Adapted from nothing: no source units; a seed bibliography of 46 references, 43 checked for existence only, R3 in part, 2 not opened (`vault/supply-chain-planning/notes/bibliography.md`). The running case is three fictional companies, Corvane, Ostrel Foods and Pellward, and three fictional vendors, Lathmoor, Ebbfield and Varnby Software (`vault/supply-chain-planning/notes/case-facts.md`). Sixteen core units in an opening and four parts, and two deep dives, in the Supply Chain track, the second of its courses. 0 of 18 written. A unit is written when its file is in `courses/supply-chain-planning/`. Briefs: the course's Briefs page in Academy (`vault/supply-chain-planning/briefs.md`, with the Aim lines in `vault/supply-chain-planning/course.toml`). Build order: the Build order page, in syllabus order (SCP1 to SCP16, then DD-SCP1 and DD-SCP2), with no gate; search on for SCP1, SCP13, SCP15, DD-SCP1 and DD-SCP2. Sourcing: `docs/sourcing-standard.md` Parts 1 and 9. Syllabus flags: `vault/supply-chain-planning/notes/syllabus-flags.md`. Decisions: the syllabus's §8 and `docs/public-courses.md`. Prompts: `docs/supply-chain-planning-prompts.md`, printed by `kit/next_prompt.py`. Fresh checks: `audits/supply-chain-planning/`.

| # | Unit | Course | Title | Status | Model | Search | Path |
|---|---|---|---|---|---|---|---|
| 1 | SCP1 | SCP | The planning map, the words and the evidence | not written | Opus 5.5 | on | `courses/supply-chain-planning/SCP1-the-planning-map-the-words-and-the-evidence.md` |
| 2 | SCP2 | SCP | Demand and its data | not written | Opus 5.5 | off | `courses/supply-chain-planning/SCP2-demand-and-its-data.md` |
| 3 | SCP3 | SCP | Forecasting methods | not written | Opus 5.5 | off | `courses/supply-chain-planning/SCP3-forecasting-methods.md` |
| 4 | SCP4 | SCP | Forecast error and what it is used for | not written | Opus 5.5 | off | `courses/supply-chain-planning/SCP4-forecast-error-and-what-it-is-used-for.md` |
| 5 | SCP5 | SCP | Judgment, overrides and the demand planner | not written | Opus 5.5 | off | `courses/supply-chain-planning/SCP5-judgment-overrides-and-the-demand-planner.md` |
| 6 | SCP6 | SCP | Why inventory exists and how much | not written | Opus 5.5 | off | `courses/supply-chain-planning/SCP6-why-inventory-exists-and-how-much.md` |
| 7 | SCP7 | SCP | Replenishment | not written | Opus 5.5 | off | `courses/supply-chain-planning/SCP7-replenishment.md` |
| 8 | SCP8 | SCP | The network: stock in more than one place | not written | Opus 5.5 | off | `courses/supply-chain-planning/SCP8-the-network-stock-in-more-than-one-place.md` |
| 9 | SCP9 | SCP | Supply planning for makers | not written | Opus 5.5 | off | `courses/supply-chain-planning/SCP9-supply-planning-for-makers.md` |
| 10 | SCP10 | SCP | Retail and distribution planning | not written | Opus 5.5 | off | `courses/supply-chain-planning/SCP10-retail-and-distribution-planning.md` |
| 11 | SCP11 | SCP | Sales and operations planning | not written | Opus 5.5 | off | `courses/supply-chain-planning/SCP11-sales-and-operations-planning.md` |
| 12 | SCP12 | SCP | Where the plan meets execution | not written | Opus 5.5 | off | `courses/supply-chain-planning/SCP12-where-the-plan-meets-execution.md` |
| 13 | SCP13 | SCP | The planning system as a product | not written | Opus 5.5 | on | `courses/supply-chain-planning/SCP13-the-planning-system-as-a-product.md` |
| 14 | SCP14 | SCP | Planners as users | not written | Opus 5.5 | off | `courses/supply-chain-planning/SCP14-planners-as-users.md` |
| 15 | SCP15 | SCP | Buying planning software: what differs | not written | Opus 5.5 | on | `courses/supply-chain-planning/SCP15-buying-planning-software-what-differs.md` |
| 16 | SCP16 | SCP | Capstone: one planning product memo | not written | Opus 5.5 | off | `courses/supply-chain-planning/SCP16-capstone-one-planning-product-memo.md` |
| 17 | DD-SCP1 | SCP | Deep dive: planning as companies have published it | not written | Opus 5.5 | on | `courses/supply-chain-planning/DD-SCP1-deep-dive-planning-as-companies-have-published-it.md` |
| 18 | DD-SCP2 | SCP | Deep dive: the hard numbers | not written | Opus 5.5 | on | `courses/supply-chain-planning/DD-SCP2-deep-dive-the-hard-numbers.md` |

## AI in Supply Chain Execution (public)

The public course **AIE · AI in Supply Chain Execution**, created 23 Nov 2026 (row S-AIE0; syllabus designed 21 Nov 2026 on Fable 5.2, `docs/ai-in-supply-chain-execution-syllabus.md`): written for someone who builds, sells or implements order, warehouse or transport software and knows the ground of Supply Chain Execution for Product Teams, an exception to the single-reader rule; the reader is the persona in each brief's preamble. Adapted from nothing: no source units; a seed bibliography of 72 references, checked for existence only (of the 72 entries, checked in full (Crossref record read, or entry's own record/page read): 37 Crossref + 14 page read = 51, plus 11 carried from the first course's seed list (checked there on 19 Nov 2026, not re-read here); checked in part (search listing or a page that did not give the record): 9 (not counted as checked); not opened: 1. Leads, not found: 0; `vault/ai-in-supply-chain-execution/notes/bibliography.md`). The running case is the track's: three fictional operations, Corvane, Ostrel Foods and Tandric Logistics, and three fictional vendors, Halvern Systems, Varnby Software and Kestrow, with fictional AI features and six fictional claims (`vault/ai-in-supply-chain-execution/notes/case-facts.md`). Thirteen core units in an opening and three parts, and one deep dive, in the Supply Chain track, the third of its courses. 0 of 14 written. A unit is written when its file is in `courses/ai-in-supply-chain-execution/`. Briefs: the course's Briefs page in Academy (`vault/ai-in-supply-chain-execution/briefs.md`, with the Aim lines in `vault/ai-in-supply-chain-execution/course.toml`). Build order: the Build order page, in syllabus order (AIE1 to AIE13, then DD-AIE1), with no gate; search on for AIE1, AIE4, AIE10, AIE11, AIE12 and DD-AIE1. Sourcing: `docs/sourcing-standard.md` Parts 1 and 10. Syllabus flags: `vault/ai-in-supply-chain-execution/notes/syllabus-flags.md`. Decisions: the syllabus's §8 and `docs/public-courses.md`. Prompts: `docs/ai-in-supply-chain-execution-prompts.md`, printed by `kit/next_prompt.py`, in four bundles of up to four units. Fresh checks: `audits/ai-in-supply-chain-execution/`.

| # | Unit | Course | Title | Status | Model | Search | Path |
|---|---|---|---|---|---|---|---|
| 1 | AIE1 | AIE | What counts as AI here | not written | Opus 5.5 | on | `courses/ai-in-supply-chain-execution/AIE1-what-counts-as-ai-here.md` |
| 2 | AIE2 | AIE | Optimisation and rules: the AI that was already there | not written | Opus 5.5 | off | `courses/ai-in-supply-chain-execution/AIE2-optimisation-and-rules-the-ai-that-was-already-there.md` |
| 3 | AIE3 | AIE | Prediction: what machine learning adds | not written | Opus 5.5 | off | `courses/ai-in-supply-chain-execution/AIE3-prediction-what-machine-learning-adds.md` |
| 4 | AIE4 | AIE | Generative models and agents | not written | Opus 5.5 | on | `courses/ai-in-supply-chain-execution/AIE4-generative-models-and-agents.md` |
| 5 | AIE5 | AIE | The field evidence, read in full | not written | Opus 5.5 | off | `courses/ai-in-supply-chain-execution/AIE5-the-field-evidence-read-in-full.md` |
| 6 | AIE6 | AIE | In the warehouse | not written | Opus 5.5 | off | `courses/ai-in-supply-chain-execution/AIE6-in-the-warehouse.md` |
| 7 | AIE7 | AIE | In transport | not written | Opus 5.5 | off | `courses/ai-in-supply-chain-execution/AIE7-in-transport.md` |
| 8 | AIE8 | AIE | In order management | not written | Opus 5.5 | off | `courses/ai-in-supply-chain-execution/AIE8-in-order-management.md` |
| 9 | AIE9 | AIE | The person in the loop | not written | Opus 5.5 | off | `courses/ai-in-supply-chain-execution/AIE9-the-person-in-the-loop.md` |
| 10 | AIE10 | AIE | Risk, rules and accountability | not written | Opus 5.5 | on | `courses/ai-in-supply-chain-execution/AIE10-risk-rules-and-accountability.md` |
| 11 | AIE11 | AIE | Reading an AI claim | not written | Opus 5.5 | on | `courses/ai-in-supply-chain-execution/AIE11-reading-an-ai-claim.md` |
| 12 | AIE12 | AIE | Money and the pilot | not written | Opus 5.5 | on | `courses/ai-in-supply-chain-execution/AIE12-money-and-the-pilot.md` |
| 13 | AIE13 | AIE | Capstone: one feature, argued | not written | Opus 5.5 | off | `courses/ai-in-supply-chain-execution/AIE13-capstone-one-feature-argued.md` |
| 14 | DD-AIE1 | AIE | Deep dive: algorithmic management on the floor | not written | Opus 5.5 | on | `courses/ai-in-supply-chain-execution/DD-AIE1-deep-dive-algorithmic-management-on-the-floor.md` |

## Managing an Athlete's Career (public)

The public course **AC · Managing an Athlete's Career**, created 23 Nov 2026 (row S-AC0; syllabus designed 21 Nov 2026 on Fable 5.2, `docs/athlete-career-syllabus.md`): written for a coach of an athlete in an Olympic or federation sport, below the agency level, who also sponsors the athlete through a business of their own, helps them unpaid as representative, or both, an exception to the single-reader rule; the reader is the persona in each brief's preamble. Adapted from nothing: no source units; a seed bibliography of 38 references, checked for existence only (of the 38 entries, checked in full 19; checked in part 17 (not counted as checked); not opened 2; `vault/athlete-career/notes/bibliography.md`). The running case is Sport Psychology for Coaches' three athletes, Sara, Dani and Milan, with their coaches and a commercial layer: fictional sponsors, clubs and agents, and two coaches' small labels (`vault/athlete-career/notes/case-facts.md`, which agrees with that course's register). Fifteen core units in five parts, and three deep dives, in the Sports track, the second of its courses. 0 of 18 written. A unit is written when its file is in `courses/athlete-career/`. Briefs: the course's Briefs page in Academy (`vault/athlete-career/briefs.md`, with the Aim lines in `vault/athlete-career/course.toml`). Build order: the Build order page, in writing order (AC1 to AC15, then DD-AC2, DD-AC1 and DD-AC3), with no gate; search on for every unit but AC6, AC7, AC10 and AC15. Sourcing: `docs/sourcing-standard.md` Parts 1 and 11. Syllabus flags: `vault/athlete-career/notes/syllabus-flags.md`. Decisions: the syllabus's §8 and `docs/public-courses.md`. Prompts: `docs/athlete-career-prompts.md`, printed by `kit/next_prompt.py`, in five bundles of up to four units. Fresh checks: `audits/athlete-career/`.

| # | Unit | Course | Title | Status | Model | Search | Path |
|---|---|---|---|---|---|---|---|
| 1 | AC1 | AC | The job, the map and the evidence | not written | Opus 5.5 | on | `courses/athlete-career/AC1-the-job-the-map-and-the-evidence.md` |
| 2 | AC2 | AC | Three hats: coach, sponsor, representative | not written | Opus 5.5 | on | `courses/athlete-career/AC2-three-hats-coach-sponsor-representative.md` |
| 3 | AC3 | AC | The rules that bind what an athlete may sell | not written | Opus 5.5 | on | `courses/athlete-career/AC3-the-rules-that-bind-what-an-athlete-may-sell.md` |
| 4 | AC4 | AC | The minor first | not written | Opus 5.5 | on | `courses/athlete-career/AC4-the-minor-first.md` |
| 5 | AC5 | AC | Funding and the season's money | not written | Opus 5.5 | on | `courses/athlete-career/AC5-funding-and-the-seasons-money.md` |
| 6 | AC6 | AC | What the athlete has to sell | not written | Opus 5.5 | off | `courses/athlete-career/AC6-what-the-athlete-has-to-sell.md` |
| 7 | AC7 | AC | Building marketability without building a persona | not written | Opus 5.5 | off | `courses/athlete-career/AC7-building-marketability-without-building-a-persona.md` |
| 8 | AC8 | AC | What a sponsor buys | not written | Opus 5.5 | on | `courses/athlete-career/AC8-what-a-sponsor-buys.md` |
| 9 | AC9 | AC | Being the sponsor: a small brand's athlete programme | not written | Opus 5.5 | on | `courses/athlete-career/AC9-being-the-sponsor-a-small-brands-athlete-programme.md` |
| 10 | AC10 | AC | Finding other sponsors for the athlete | not written | Opus 5.5 | off | `courses/athlete-career/AC10-finding-other-sponsors-for-the-athlete.md` |
| 11 | AC11 | AC | Closing and keeping a sponsor | not written | Opus 5.5 | on | `courses/athlete-career/AC11-closing-and-keeping-a-sponsor.md` |
| 12 | AC12 | AC | Contracts and image rights as questions | not written | Opus 5.5 | on | `courses/athlete-career/AC12-contracts-and-image-rights-as-questions.md` |
| 13 | AC13 | AC | Agents: the profession, the handover, and where your help stops | not written | Opus 5.5 | on | `courses/athlete-career/AC13-agents-the-profession-the-handover-and-where-your-help-stops.md` |
| 14 | AC14 | AC | The career alongside and after sport | not written | Opus 5.5 | on | `courses/athlete-career/AC14-the-career-alongside-and-after-sport.md` |
| 15 | AC15 | AC | Capstone: the one-year career plan | not written | Opus 5.5 | off | `courses/athlete-career/AC15-capstone-the-one-year-career-plan.md` |
| 16 | DD-AC2 | AC | Deep dive: hard numbers, what the money is | not written | Opus 5.5 | on | `courses/athlete-career/DD-AC2-deep-dive-hard-numbers-what-the-money-is.md` |
| 17 | DD-AC1 | AC | Deep dive: comparables, documented careers below the agency level | not written | Opus 5.5 | on | `courses/athlete-career/DD-AC1-deep-dive-comparables-documented-careers-below-the-agency-level.md` |
| 18 | DD-AC3 | AC | Deep dive: Portugal, end to end | not written | Opus 5.5 | on | `courses/athlete-career/DD-AC3-deep-dive-portugal-end-to-end.md` |

## Egypt

The private course **EG · Egyptian history and mythology**, created 23 Nov 2026 (row S-EG0; syllabus designed 21 Nov 2026 on Fable 5.2, `docs/egypt-syllabus.md`): the third course of Personal Mythology, after Greece and Rome, read by the Project's own reader (`docs/reader.md`), on the History track. A markdown course (P71; syllabus decision D6), not the history family's form: its modules are EG1 to EG57 and DD-EG1 to DD-EG21 (decision D7), filed as `courses/egypt/<code>-<slug>.md`, in Personal Mythology's module anatomy (`kit/AGENT-SPEC.md`, its Egypt section). Written under the source-credibility floor (`docs/method.md` §9): no source units; a seed bibliography of 70 references, checked for existence only (of the 70 entries, checked in full 30; checked in part 40 (not counted as checked); not opened 0; struck 0; `vault/egypt/notes/bibliography.md`); no case register. Fifty-seven core modules in twelve syllabus units, and three deep dives of seven (the pyramids, Amarna, the afterlife books). 4 of 78 written. A module is written when its file is in `courses/egypt/`. Briefs: the course's Briefs page in Academy (`vault/egypt/briefs.md`, with the Takes lines in `vault/egypt/course.toml`). Build order: the Build order page, in code order (EG1 to EG57, then DD-EG1 to DD-EG21), with no gate; the search flag means a staleness check is owed, on for EG18, EG46, EG55, EG56 and DD-EG5. Sourcing: `docs/sourcing-standard.md` Parts 1 and 12. Syllabus flags: `vault/egypt/notes/syllabus-flags.md`. Decisions: the syllabus's §8. Prompts: `docs/egypt-prompts.md`, printed by `kit/next_prompt.py`, in twenty bundles of up to four modules. Fresh checks: `audits/egypt/`.

| # | Unit | Course | Title | Status | Model | Search | Path |
|---|---|---|---|---|---|---|---|
| 1 | EG1 | EG | How we know anything: the sources and the evidence key | written 13 Dec 2026 (fresh check: `audits/egypt/fresh-check-EG1.md`) | Opus 5.5 | off | `courses/egypt/EG1-how-we-know-anything-the-sources-and-the-evidence-key.md` |
| 2 | EG2 | EG | The land: river, flood, desert and neighbours | written 13 Dec 2026 (fresh check: `audits/egypt/fresh-check-EG2.md`) | Opus 5.5 | off | `courses/egypt/EG2-the-land-river-flood-desert-and-neighbours.md` |
| 3 | EG3 | EG | The timeline spine and how the dates are made | written 13 Dec 2026 (fresh check: `audits/egypt/fresh-check-EG3.md`) | Opus 5.5 | off | `courses/egypt/EG3-the-timeline-spine-and-how-the-dates-are-made.md` |
| 4 | EG4 | EG | Predynastic Egypt | written 13 Dec 2026 (fresh check: `audits/egypt/fresh-check-EG4.md`) | Opus 5.5 | off | `courses/egypt/EG4-predynastic-egypt.md` |
| 5 | EG5 | EG | Unification and Narmer | not written | Opus 5.5 | off | `courses/egypt/EG5-unification-and-narmer.md` |
| 6 | EG6 | EG | The first two dynasties | not written | Opus 5.5 | off | `courses/egypt/EG6-the-first-two-dynasties.md` |
| 7 | EG7 | EG | Kingship: the idea that held three thousand years | not written | Opus 5.5 | off | `courses/egypt/EG7-kingship-the-idea-that-held-three-thousand-years.md` |
| 8 | EG8 | EG | Djoser and the Third Dynasty | not written | Opus 5.5 | off | `courses/egypt/EG8-djoser-and-the-third-dynasty.md` |
| 9 | EG9 | EG | The Fourth Dynasty: Sneferu to Menkaure | not written | Opus 5.5 | off | `courses/egypt/EG9-the-fourth-dynasty-sneferu-to-menkaure.md` |
| 10 | EG10 | EG | The Fifth and Sixth Dynasties | not written | Opus 5.5 | off | `courses/egypt/EG10-the-fifth-and-sixth-dynasties.md` |
| 11 | EG11 | EG | How the Old Kingdom worked | not written | Opus 5.5 | off | `courses/egypt/EG11-how-the-old-kingdom-worked.md` |
| 12 | EG12 | EG | The end of the Old Kingdom and the First Intermediate Period | not written | Opus 5.5 | off | `courses/egypt/EG12-the-end-of-the-old-kingdom-and-the-first-intermediate-period.md` |
| 13 | EG13 | EG | Reunification and the Twelfth Dynasty | not written | Opus 5.5 | off | `courses/egypt/EG13-reunification-and-the-twelfth-dynasty.md` |
| 14 | EG14 | EG | The Middle Kingdom state: forts, towns and foreigners | not written | Opus 5.5 | off | `courses/egypt/EG14-the-middle-kingdom-state-forts-towns-and-foreigners.md` |
| 15 | EG15 | EG | The classical literature | not written | Opus 5.5 | off | `courses/egypt/EG15-the-classical-literature.md` |
| 16 | EG16 | EG | The Second Intermediate Period | not written | Opus 5.5 | off | `courses/egypt/EG16-the-second-intermediate-period.md` |
| 17 | EG17 | EG | Ahmose and the making of the New Kingdom | not written | Opus 5.5 | off | `courses/egypt/EG17-ahmose-and-the-making-of-the-new-kingdom.md` |
| 18 | EG18 | EG | Hatshepsut | not written | Opus 5.5 | on | `courses/egypt/EG18-hatshepsut.md` |
| 19 | EG19 | EG | Thutmose III and the empire | not written | Opus 5.5 | off | `courses/egypt/EG19-thutmose-iii-and-the-empire.md` |
| 20 | EG20 | EG | Amenhotep III: Egypt at its height | not written | Opus 5.5 | off | `courses/egypt/EG20-amenhotep-iii-egypt-at-its-height.md` |
| 21 | EG21 | EG | Akhenaten to Horemheb: the core account | not written | Opus 5.5 | off | `courses/egypt/EG21-akhenaten-to-horemheb-the-core-account.md` |
| 22 | EG22 | EG | Seti I and Ramesses II | not written | Opus 5.5 | off | `courses/egypt/EG22-seti-i-and-ramesses-ii.md` |
| 23 | EG23 | EG | Merneptah, the Libyans and the Exodus question | not written | Opus 5.5 | off | `courses/egypt/EG23-merneptah-the-libyans-and-the-exodus-question.md` |
| 24 | EG24 | EG | Ramesses III and the Sea Peoples | not written | Opus 5.5 | off | `courses/egypt/EG24-ramesses-iii-and-the-sea-peoples.md` |
| 25 | EG25 | EG | Deir el-Medina | not written | Opus 5.5 | off | `courses/egypt/EG25-deir-el-medina.md` |
| 26 | EG26 | EG | The end of the New Kingdom | not written | Opus 5.5 | off | `courses/egypt/EG26-the-end-of-the-new-kingdom.md` |
| 27 | EG27 | EG | The Third Intermediate Period | not written | Opus 5.5 | off | `courses/egypt/EG27-the-third-intermediate-period.md` |
| 28 | EG28 | EG | Kush and the Twenty-fifth Dynasty | not written | Opus 5.5 | off | `courses/egypt/EG28-kush-and-the-twenty-fifth-dynasty.md` |
| 29 | EG29 | EG | The Saite renaissance | not written | Opus 5.5 | off | `courses/egypt/EG29-the-saite-renaissance.md` |
| 30 | EG30 | EG | Persian Egypt and the last native kings | not written | Opus 5.5 | off | `courses/egypt/EG30-persian-egypt-and-the-last-native-kings.md` |
| 31 | EG31 | EG | Herodotus in Egypt: Book 2 as a source | not written | Opus 5.5 | off | `courses/egypt/EG31-herodotus-in-egypt-book-2-as-a-source.md` |
| 32 | EG32 | EG | The Ptolemies from the Egyptian side | not written | Opus 5.5 | off | `courses/egypt/EG32-the-ptolemies-from-the-egyptian-side.md` |
| 33 | EG33 | EG | Two cultures in one country | not written | Opus 5.5 | off | `courses/egypt/EG33-two-cultures-in-one-country.md` |
| 34 | EG34 | EG | Cleopatra VII and the Roman conquest | not written | Opus 5.5 | off | `courses/egypt/EG34-cleopatra-vii-and-the-roman-conquest.md` |
| 35 | EG35 | EG | Roman Egypt and the end of the old religion | not written | Opus 5.5 | off | `courses/egypt/EG35-roman-egypt-and-the-end-of-the-old-religion.md` |
| 36 | EG36 | EG | What Egyptian religion was | not written | Opus 5.5 | off | `courses/egypt/EG36-what-egyptian-religion-was.md` |
| 37 | EG37 | EG | The cosmogonies | not written | Opus 5.5 | off | `courses/egypt/EG37-the-cosmogonies.md` |
| 38 | EG38 | EG | The gods: a field guide | not written | Opus 5.5 | off | `courses/egypt/EG38-the-gods-a-field-guide.md` |
| 39 | EG39 | EG | Osiris, Isis, Seth and Horus | not written | Opus 5.5 | off | `courses/egypt/EG39-osiris-isis-seth-and-horus.md` |
| 40 | EG40 | EG | The sun's journey and the myths of Re | not written | Opus 5.5 | off | `courses/egypt/EG40-the-suns-journey-and-the-myths-of-re.md` |
| 41 | EG41 | EG | Ma'at | not written | Opus 5.5 | off | `courses/egypt/EG41-maat.md` |
| 42 | EG42 | EG | The person and the dead | not written | Opus 5.5 | off | `courses/egypt/EG42-the-person-and-the-dead.md` |
| 43 | EG43 | EG | Mummification | not written | Opus 5.5 | off | `courses/egypt/EG43-mummification.md` |
| 44 | EG44 | EG | The afterlife: judgement and the Field of Reeds | not written | Opus 5.5 | off | `courses/egypt/EG44-the-afterlife-judgement-and-the-field-of-reeds.md` |
| 45 | EG45 | EG | Tombs | not written | Opus 5.5 | off | `courses/egypt/EG45-tombs.md` |
| 46 | EG46 | EG | Tutankhamun's tomb | not written | Opus 5.5 | on | `courses/egypt/EG46-tutankhamuns-tomb.md` |
| 47 | EG47 | EG | The temple: the house of the god | not written | Opus 5.5 | off | `courses/egypt/EG47-the-temple-the-house-of-the-god.md` |
| 48 | EG48 | EG | Priests and the god's estate | not written | Opus 5.5 | off | `courses/egypt/EG48-priests-and-the-gods-estate.md` |
| 49 | EG49 | EG | Personal religion and magic | not written | Opus 5.5 | off | `courses/egypt/EG49-personal-religion-and-magic.md` |
| 50 | EG50 | EG | Family, women, law and work | not written | Opus 5.5 | off | `courses/egypt/EG50-family-women-law-and-work.md` |
| 51 | EG51 | EG | Grain, beer and the economy | not written | Opus 5.5 | off | `courses/egypt/EG51-grain-beer-and-the-economy.md` |
| 52 | EG52 | EG | Number, sky and body: Egyptian knowledge | not written | Opus 5.5 | off | `courses/egypt/EG52-number-sky-and-body-egyptian-knowledge.md` |
| 53 | EG53 | EG | The scripts and the decipherment | not written | Opus 5.5 | off | `courses/egypt/EG53-the-scripts-and-the-decipherment.md` |
| 54 | EG54 | EG | Reading a cartouche | not written | Opus 5.5 | off | `courses/egypt/EG54-reading-a-cartouche.md` |
| 55 | EG55 | EG | Reading Egyptian art, a site and a museum | not written | Opus 5.5 | on | `courses/egypt/EG55-reading-egyptian-art-a-site-and-a-museum.md` |
| 56 | EG56 | EG | Reception: how Egypt reached you | not written | Opus 5.5 | on | `courses/egypt/EG56-reception-how-egypt-reached-you.md` |
| 57 | EG57 | EG | Capstone: the whole thing in one sitting | not written | Opus 5.5 | off | `courses/egypt/EG57-capstone-the-whole-thing-in-one-sitting.md` |
| 58 | DD-EG1 | EG | From mastaba to true pyramid | not written | Opus 5.5 | off | `courses/egypt/DD-EG1-from-mastaba-to-true-pyramid.md` |
| 59 | DD-EG2 | EG | Quarry, river and harbour | not written | Opus 5.5 | off | `courses/egypt/DD-EG2-quarry-river-and-harbour.md` |
| 60 | DD-EG3 | EG | Raising the stone: ramps and their rivals | not written | Opus 5.5 | off | `courses/egypt/DD-EG3-raising-the-stone-ramps-and-their-rivals.md` |
| 61 | DD-EG4 | EG | Who built them: the workers' town | not written | Opus 5.5 | off | `courses/egypt/DD-EG4-who-built-them-the-workers-town.md` |
| 62 | DD-EG5 | EG | Inside the Great Pyramid | not written | Opus 5.5 | on | `courses/egypt/DD-EG5-inside-the-great-pyramid.md` |
| 63 | DD-EG6 | EG | The complex and its meaning | not written | Opus 5.5 | off | `courses/egypt/DD-EG6-the-complex-and-its-meaning.md` |
| 64 | DD-EG7 | EG | After Giza, and what is still unknown | not written | Opus 5.5 | off | `courses/egypt/DD-EG7-after-giza-and-what-is-still-unknown.md` |
| 65 | DD-EG8 | EG | Before the break: Amenhotep III and the sun | not written | Opus 5.5 | off | `courses/egypt/DD-EG8-before-the-break-amenhotep-iii-and-the-sun.md` |
| 66 | DD-EG9 | EG | The revolution year by year | not written | Opus 5.5 | off | `courses/egypt/DD-EG9-the-revolution-year-by-year.md` |
| 67 | DD-EG10 | EG | The theology of the Aten | not written | Opus 5.5 | off | `courses/egypt/DD-EG10-the-theology-of-the-aten.md` |
| 68 | DD-EG11 | EG | Akhetaten: the city | not written | Opus 5.5 | off | `courses/egypt/DD-EG11-akhetaten-the-city.md` |
| 69 | DD-EG12 | EG | The Amarna letters | not written | Opus 5.5 | off | `courses/egypt/DD-EG12-the-amarna-letters.md` |
| 70 | DD-EG13 | EG | Art, Nefertiti and the succession puzzle | not written | Opus 5.5 | off | `courses/egypt/DD-EG13-art-nefertiti-and-the-succession-puzzle.md` |
| 71 | DD-EG14 | EG | Aftermath and afterlives | not written | Opus 5.5 | off | `courses/egypt/DD-EG14-aftermath-and-afterlives.md` |
| 72 | DD-EG15 | EG | The Pyramid Texts | not written | Opus 5.5 | off | `courses/egypt/DD-EG15-the-pyramid-texts.md` |
| 73 | DD-EG16 | EG | The Coffin Texts | not written | Opus 5.5 | off | `courses/egypt/DD-EG16-the-coffin-texts.md` |
| 74 | DD-EG17 | EG | The Book of the Dead: how it was made | not written | Opus 5.5 | off | `courses/egypt/DD-EG17-the-book-of-the-dead-how-it-was-made.md` |
| 75 | DD-EG18 | EG | The Book of the Dead: reading it | not written | Opus 5.5 | off | `courses/egypt/DD-EG18-the-book-of-the-dead-reading-it.md` |
| 76 | DD-EG19 | EG | The books of the netherworld | not written | Opus 5.5 | off | `courses/egypt/DD-EG19-the-books-of-the-netherworld.md` |
| 77 | DD-EG20 | EG | The last afterlife texts | not written | Opus 5.5 | off | `courses/egypt/DD-EG20-the-last-afterlife-texts.md` |
| 78 | DD-EG21 | EG | What the Egyptians expected of death: the synthesis | not written | Opus 5.5 | off | `courses/egypt/DD-EG21-what-the-egyptians-expected-of-death-the-synthesis.md` |

## Persia

The private course **PE · Persian history and mythology**, created 13 Dec 2026 (row S-PE0; syllabus designed 13 Dec 2026 on Fable 5.2 by row S-HIST0, `docs/persia-syllabus.md`): the fourth course of Personal Mythology, after Greece, Rome and Egypt, read by the Project's own reader (`docs/reader.md`), on the History track. A markdown course (P71; syllabus decision D5), not the history family's form: its modules are PE1 to PE53 and DD-PE1 to DD-PE12 (decision D6), filed as `courses/persia/<code>-<slug>.md`, in Personal Mythology's module anatomy (`kit/AGENT-SPEC.md`, its Persia section). Written under the source-credibility floor (`docs/method.md` §9): no source units; a seed bibliography of 49 references, checked for existence only (of the 49 entries, checked in full 17; checked in part 32 (not counted as checked); not opened 0; struck 0; `vault/persia/notes/bibliography.md`); no case register. Fifty-three core modules in ten syllabus units, and two deep dives of six (Persepolis, reading the Shahnameh). 5 of 65 written. A module is written when its file is in `courses/persia/`. Briefs: the course's Briefs page in Academy (`vault/persia/briefs.md`, with the Takes lines in `vault/persia/course.toml`). Build order: the Build order page, in code order (PE1 to PE53, then DD-PE1 to DD-PE12), with no gate; the search flag means a staleness check is owed, on for PE14, PE51, PE52, DD-PE4, DD-PE6 and DD-PE12. Sourcing: `docs/sourcing-standard.md` Parts 1 and 13. Syllabus flags: `vault/persia/notes/syllabus-flags.md`. Decisions: the syllabus's §8. Prompts: `docs/persia-prompts.md`, printed by `kit/next_prompt.py`, in seventeen bundles of up to four modules. Fresh checks: `audits/persia/`.

| # | Unit | Course | Title | Status | Model | Search | Path |
|---|---|---|---|---|---|---|---|
| 1 | PE1 | PE | How we know anything: the sources and the evidence key | written 13 Dec 2026; fresh check `audits/persia/fresh-check-PE1.md` | Opus 5.5 | off | `courses/persia/PE1-how-we-know-anything-the-sources-and-the-evidence-key.md` |
| 2 | PE2 | PE | The land, the peoples and the names | written 13 Dec 2026; fresh check `audits/persia/fresh-check-PE2.md` | Opus 5.5 | off | `courses/persia/PE2-the-land-the-peoples-and-the-names.md` |
| 3 | PE3 | PE | The timeline spine and how the dates are made | written 13 Dec 2026; fresh check `audits/persia/fresh-check-PE3.md` | Opus 5.5 | off | `courses/persia/PE3-the-timeline-spine-and-how-the-dates-are-made.md` |
| 4 | PE4 | PE | Elam | written 14 Dec 2026; fresh check `audits/persia/fresh-check-PE4.md` | Opus 5.5 | off | `courses/persia/PE4-elam.md` |
| 5 | PE5 | PE | The Iranians arrive: Indo-Iranians and the Medes | written 14 Dec 2026; fresh check `audits/persia/fresh-check-PE5.md` | Opus 5.5 | off | `courses/persia/PE5-the-iranians-arrive-indo-iranians-and-the-medes.md` |
| 6 | PE6 | PE | Anshan, the Teispids and the young Cyrus | not written | Opus 5.5 | off | `courses/persia/PE6-anshan-the-teispids-and-the-young-cyrus.md` |
| 7 | PE7 | PE | Cyrus: Media, Lydia and Babylon | not written | Opus 5.5 | off | `courses/persia/PE7-cyrus-media-lydia-and-babylon.md` |
| 8 | PE8 | PE | The Cyrus Cylinder and the Cyrus of tradition | not written | Opus 5.5 | off | `courses/persia/PE8-the-cyrus-cylinder-and-the-cyrus-of-tradition.md` |
| 9 | PE9 | PE | Cambyses and Egypt | not written | Opus 5.5 | off | `courses/persia/PE9-cambyses-and-egypt.md` |
| 10 | PE10 | PE | Darius and Bisotun | not written | Opus 5.5 | off | `courses/persia/PE10-darius-and-bisotun.md` |
| 11 | PE11 | PE | Darius's empire in action | not written | Opus 5.5 | off | `courses/persia/PE11-dariuss-empire-in-action.md` |
| 12 | PE12 | PE | Kingship and royal ideology | not written | Opus 5.5 | off | `courses/persia/PE12-kingship-and-royal-ideology.md` |
| 13 | PE13 | PE | The royal cities: Pasargadae, Susa, Persepolis, Ecbatana, Babylon | not written | Opus 5.5 | off | `courses/persia/PE13-the-royal-cities-pasargadae-susa-persepolis-ecbatana-babylon.md` |
| 14 | PE14 | PE | The Persepolis archives: an empire in rations | not written | Opus 5.5 | on | `courses/persia/PE14-the-persepolis-archives-an-empire-in-rations.md` |
| 15 | PE15 | PE | Satraps, roads, tribute and the army | not written | Opus 5.5 | off | `courses/persia/PE15-satraps-roads-tribute-and-the-army.md` |
| 16 | PE16 | PE | The peoples of the empire | not written | Opus 5.5 | off | `courses/persia/PE16-the-peoples-of-the-empire.md` |
| 17 | PE17 | PE | Court, women and household | not written | Opus 5.5 | off | `courses/persia/PE17-court-women-and-household.md` |
| 18 | PE18 | PE | The Greek writers on Persia | not written | Opus 5.5 | off | `courses/persia/PE18-the-greek-writers-on-persia.md` |
| 19 | PE19 | PE | The Greek wars from the Persian side | not written | Opus 5.5 | off | `courses/persia/PE19-the-greek-wars-from-the-persian-side.md` |
| 20 | PE20 | PE | Xerxes | not written | Opus 5.5 | off | `courses/persia/PE20-xerxes.md` |
| 21 | PE21 | PE | Artaxerxes I to Artaxerxes II | not written | Opus 5.5 | off | `courses/persia/PE21-artaxerxes-i-to-artaxerxes-ii.md` |
| 22 | PE22 | PE | The last Achaemenids and Alexander | not written | Opus 5.5 | off | `courses/persia/PE22-the-last-achaemenids-and-alexander.md` |
| 23 | PE23 | PE | Seleucid Iran and the kings of Persis | not written | Opus 5.5 | off | `courses/persia/PE23-seleucid-iran-and-the-kings-of-persis.md` |
| 24 | PE24 | PE | The rise of the Arsacids | not written | Opus 5.5 | off | `courses/persia/PE24-the-rise-of-the-arsacids.md` |
| 25 | PE25 | PE | Parthia and Rome | not written | Opus 5.5 | off | `courses/persia/PE25-parthia-and-rome.md` |
| 26 | PE26 | PE | The Parthian state and its culture | not written | Opus 5.5 | off | `courses/persia/PE26-the-parthian-state-and-its-culture.md` |
| 27 | PE27 | PE | Ardashir and the making of the Sasanian state | not written | Opus 5.5 | off | `courses/persia/PE27-ardashir-and-the-making-of-the-sasanian-state.md` |
| 28 | PE28 | PE | Shapur I: Rome, the captives and the great inscription | not written | Opus 5.5 | off | `courses/persia/PE28-shapur-i-rome-the-captives-and-the-great-inscription.md` |
| 29 | PE29 | PE | Kerdir, Mani and the religion of the state | not written | Opus 5.5 | off | `courses/persia/PE29-kerdir-mani-and-the-religion-of-the-state.md` |
| 30 | PE30 | PE | The fourth and fifth centuries: Shapur II to Peroz | not written | Opus 5.5 | off | `courses/persia/PE30-the-fourth-and-fifth-centuries-shapur-ii-to-peroz.md` |
| 31 | PE31 | PE | Kavad, Mazdak and Khosrow I | not written | Opus 5.5 | off | `courses/persia/PE31-kavad-mazdak-and-khosrow-i.md` |
| 32 | PE32 | PE | Khosrow II and the last great war | not written | Opus 5.5 | off | `courses/persia/PE32-khosrow-ii-and-the-last-great-war.md` |
| 33 | PE33 | PE | The Arab conquest and the end of the empire | not written | Opus 5.5 | off | `courses/persia/PE33-the-arab-conquest-and-the-end-of-the-empire.md` |
| 34 | PE34 | PE | Sasanian society and court culture | not written | Opus 5.5 | off | `courses/persia/PE34-sasanian-society-and-court-culture.md` |
| 35 | PE35 | PE | Zarathustra: the man and the problem of his date | not written | Opus 5.5 | off | `courses/persia/PE35-zarathustra-the-man-and-the-problem-of-his-date.md` |
| 36 | PE36 | PE | The Avesta: what it is and how it reached us | not written | Opus 5.5 | off | `courses/persia/PE36-the-avesta-what-it-is-and-how-it-reached-us.md` |
| 37 | PE37 | PE | The Gathas | not written | Opus 5.5 | off | `courses/persia/PE37-the-gathas.md` |
| 38 | PE38 | PE | The divine beings: Ahura Mazda, the Amesha Spentas and the yazatas | not written | Opus 5.5 | off | `courses/persia/PE38-the-divine-beings-ahura-mazda-the-amesha-spentas-and-the-yazatas.md` |
| 39 | PE39 | PE | Cosmos: creation, the two spirits and the world-year | not written | Opus 5.5 | off | `courses/persia/PE39-cosmos-creation-the-two-spirits-and-the-world-year.md` |
| 40 | PE40 | PE | Death, judgement and the end of the world | not written | Opus 5.5 | off | `courses/persia/PE40-death-judgement-and-the-end-of-the-world.md` |
| 41 | PE41 | PE | Practice: fire, purity, priests and the dead | not written | Opus 5.5 | off | `courses/persia/PE41-practice-fire-purity-priests-and-the-dead.md` |
| 42 | PE42 | PE | Were the Achaemenids Zoroastrians? | not written | Opus 5.5 | off | `courses/persia/PE42-were-the-achaemenids-zoroastrians.md` |
| 43 | PE43 | PE | The rivals: Zurvan, Mani and Mazdak | not written | Opus 5.5 | off | `courses/persia/PE43-the-rivals-zurvan-mani-and-mazdak.md` |
| 44 | PE44 | PE | The Pahlavi books and the survival of the religion | not written | Opus 5.5 | off | `courses/persia/PE44-the-pahlavi-books-and-the-survival-of-the-religion.md` |
| 45 | PE45 | PE | The first kings: Gayomart to Jamshid, Zahhak and Feridun | not written | Opus 5.5 | off | `courses/persia/PE45-the-first-kings-gayomart-to-jamshid-zahhak-and-feridun.md` |
| 46 | PE46 | PE | The Kayanians and the wars with Turan | not written | Opus 5.5 | off | `courses/persia/PE46-the-kayanians-and-the-wars-with-turan.md` |
| 47 | PE47 | PE | Rostam and the Sistan cycle | not written | Opus 5.5 | off | `courses/persia/PE47-rostam-and-the-sistan-cycle.md` |
| 48 | PE48 | PE | From the Book of Lords to Ferdowsi | not written | Opus 5.5 | off | `courses/persia/PE48-from-the-book-of-lords-to-ferdowsi.md` |
| 49 | PE49 | PE | The Shahnameh as history | not written | Opus 5.5 | off | `courses/persia/PE49-the-shahnameh-as-history.md` |
| 50 | PE50 | PE | The scripts and the decipherment | not written | Opus 5.5 | off | `courses/persia/PE50-the-scripts-and-the-decipherment.md` |
| 51 | PE51 | PE | Reading Persian art, a site and a museum | not written | Opus 5.5 | on | `courses/persia/PE51-reading-persian-art-a-site-and-a-museum.md` |
| 52 | PE52 | PE | Reception: how Persia reached you | not written | Opus 5.5 | on | `courses/persia/PE52-reception-how-persia-reached-you.md` |
| 53 | PE53 | PE | Capstone: the whole thing in one sitting | not written | Opus 5.5 | off | `courses/persia/PE53-capstone-the-whole-thing-in-one-sitting.md` |
| 54 | DD-PE1 | PE | The terrace and how it was built | not written | Opus 5.5 | off | `courses/persia/DD-PE1-the-terrace-and-how-it-was-built.md` |
| 55 | DD-PE2 | PE | The Apadana and its reliefs | not written | Opus 5.5 | off | `courses/persia/DD-PE2-the-apadana-and-its-reliefs.md` |
| 56 | DD-PE3 | PE | The palaces, the Treasury and the tombs | not written | Opus 5.5 | off | `courses/persia/DD-PE3-the-palaces-the-treasury-and-the-tombs.md` |
| 57 | DD-PE4 | PE | The archives in depth | not written | Opus 5.5 | on | `courses/persia/DD-PE4-the-archives-in-depth.md` |
| 58 | DD-PE5 | PE | The burning | not written | Opus 5.5 | off | `courses/persia/DD-PE5-the-burning.md` |
| 59 | DD-PE6 | PE | Rediscovery, excavation and what is still unknown: the synthesis | not written | Opus 5.5 | on | `courses/persia/DD-PE6-rediscovery-excavation-and-what-is-still-unknown-the-synthesis.md` |
| 60 | DD-PE7 | PE | The poem as a made thing | not written | Opus 5.5 | off | `courses/persia/DD-PE7-the-poem-as-a-made-thing.md` |
| 61 | DD-PE8 | PE | Zahhak, Kaveh and Feridun, read closely | not written | Opus 5.5 | off | `courses/persia/DD-PE8-zahhak-kaveh-and-feridun-read-closely.md` |
| 62 | DD-PE9 | PE | Rostam and Sohrab, read closely | not written | Opus 5.5 | off | `courses/persia/DD-PE9-rostam-and-sohrab-read-closely.md` |
| 63 | DD-PE10 | PE | Siyavash, read closely | not written | Opus 5.5 | off | `courses/persia/DD-PE10-siyavash-read-closely.md` |
| 64 | DD-PE11 | PE | Rostam and Esfandiyar, read closely | not written | Opus 5.5 | off | `courses/persia/DD-PE11-rostam-and-esfandiyar-read-closely.md` |
| 65 | DD-PE12 | PE | The Shahnameh after Ferdowsi: the synthesis | not written | Opus 5.5 | on | `courses/persia/DD-PE12-the-shahnameh-after-ferdowsi-the-synthesis.md` |

## Norse

The private course **NS · Viking and Norse history and mythology**, created 13 Dec 2026 (row S-NS0; syllabus designed 13 Dec 2026 on Fable 5.2 by row S-HIST0, `docs/norse-syllabus.md`): the fifth course of Personal Mythology, after Greece, Rome, Egypt and Persia, read by the Project's own reader (`docs/reader.md`), on the History track. A markdown course (P71; syllabus decision D5), not the history family's form: its modules are NS1 to NS55 and DD-NS1 to DD-NS12 (decision D6), filed as `courses/norse/<code>-<slug>.md`, in Personal Mythology's module anatomy (`kit/AGENT-SPEC.md`, its Norse section). Written under the source-credibility floor (`docs/method.md` §9): no source units; a seed bibliography of 55 references, checked for existence only (of the 55 entries, checked in full 30; checked in part 23 (not counted as checked); not opened 2; struck 0; `vault/norse/notes/bibliography.md`); no case register. Fifty-five core modules in eleven syllabus units, and two deep dives of six (the ship, reading the sagas). 4 of 67 written. A module is written when its file is in `courses/norse/`. Briefs: the course's Briefs page in Academy (`vault/norse/briefs.md`, with the Takes lines in `vault/norse/course.toml`). Build order: the Build order page, in code order (NS1 to NS55, then DD-NS1 to DD-NS12), with no gate; the search flag means a staleness check is owed, on for NS5, NS6, NS16, NS19, NS24, NS53, NS54, DD-NS3 and DD-NS4. Sourcing: `docs/sourcing-standard.md` Parts 1 and 14. Syllabus flags: `vault/norse/notes/syllabus-flags.md`. Decisions: the syllabus's §8. Prompts: `docs/norse-prompts.md`, printed by `kit/next_prompt.py`, in seventeen bundles of up to four modules. Fresh checks: `audits/norse/`.

| # | Unit | Course | Title | Status | Model | Search | Path |
|---|---|---|---|---|---|---|---|
| 1 | NS1 | NS | How we know anything: the sources and the evidence key | written 13 Dec 2026 (fresh check: fix, `audits/norse/fresh-check-NS1.md`) | Opus 5.5 | off | `courses/norse/NS1-how-we-know-anything-the-sources-and-the-evidence-key.md` |
| 2 | NS2 | NS | The lands, the sea, the peoples and the names | written 13 Dec 2026 (fresh check: fix, `audits/norse/fresh-check-NS2.md`) | Opus 5.5 | off | `courses/norse/NS2-the-lands-the-sea-the-peoples-and-the-names.md` |
| 3 | NS3 | NS | The timeline spine and how the dates are made | written 13 Dec 2026 (fresh check: fix, `audits/norse/fresh-check-NS3.md`) | Opus 5.5 | off | `courses/norse/NS3-the-timeline-spine-and-how-the-dates-are-made.md` |
| 4 | NS4 | NS | The Bronze and early Iron Age north | written 13 Dec 2026 (fresh check: fix, `audits/norse/fresh-check-NS4.md`) | Opus 5.5 | off | `courses/norse/NS4-the-bronze-and-early-iron-age-north.md` |
| 5 | NS5 | NS | The Migration and Vendel periods | not written | Opus 5.5 | on | `courses/norse/NS5-the-migration-and-vendel-periods.md` |
| 6 | NS6 | NS | Runes | not written | Opus 5.5 | on | `courses/norse/NS6-runes.md` |
| 7 | NS7 | NS | Why the Viking Age happened | not written | Opus 5.5 | off | `courses/norse/NS7-why-the-viking-age-happened.md` |
| 8 | NS8 | NS | Ships and seafaring | not written | Opus 5.5 | off | `courses/norse/NS8-ships-and-seafaring.md` |
| 9 | NS9 | NS | The first raids: Britain and Ireland to 850 | not written | Opus 5.5 | off | `courses/norse/NS9-the-first-raids-britain-and-ireland-to-850.md` |
| 10 | NS10 | NS | Francia and the Continent | not written | Opus 5.5 | off | `courses/norse/NS10-francia-and-the-continent.md` |
| 11 | NS11 | NS | The Great Army and the Danelaw | not written | Opus 5.5 | off | `courses/norse/NS11-the-great-army-and-the-danelaw.md` |
| 12 | NS12 | NS | Ireland, Scotland and the Isles | not written | Opus 5.5 | off | `courses/norse/NS12-ireland-scotland-and-the-isles.md` |
| 13 | NS13 | NS | The Rus and the eastern roads | not written | Opus 5.5 | off | `courses/norse/NS13-the-rus-and-the-eastern-roads.md` |
| 14 | NS14 | NS | Byzantium, the Caliphate and the silver | not written | Opus 5.5 | off | `courses/norse/NS14-byzantium-the-caliphate-and-the-silver.md` |
| 15 | NS15 | NS | The North Atlantic: Faroe and Iceland | not written | Opus 5.5 | off | `courses/norse/NS15-the-north-atlantic-faroe-and-iceland.md` |
| 16 | NS16 | NS | Greenland and Vinland | not written | Opus 5.5 | on | `courses/norse/NS16-greenland-and-vinland.md` |
| 17 | NS17 | NS | Kings, chieftains and the thing | not written | Opus 5.5 | off | `courses/norse/NS17-kings-chieftains-and-the-thing.md` |
| 18 | NS18 | NS | Farm, household and slavery | not written | Opus 5.5 | off | `courses/norse/NS18-farm-household-and-slavery.md` |
| 19 | NS19 | NS | Women and gender | not written | Opus 5.5 | on | `courses/norse/NS19-women-and-gender.md` |
| 20 | NS20 | NS | Towns and trade | not written | Opus 5.5 | off | `courses/norse/NS20-towns-and-trade.md` |
| 21 | NS21 | NS | War: weapons, warriors and fortresses | not written | Opus 5.5 | off | `courses/norse/NS21-war-weapons-warriors-and-fortresses.md` |
| 22 | NS22 | NS | Art and craft | not written | Opus 5.5 | off | `courses/norse/NS22-art-and-craft.md` |
| 23 | NS23 | NS | Death and burial | not written | Opus 5.5 | off | `courses/norse/NS23-death-and-burial.md` |
| 24 | NS24 | NS | Denmark: Jelling and Harald Bluetooth | not written | Opus 5.5 | on | `courses/norse/NS24-denmark-jelling-and-harald-bluetooth.md` |
| 25 | NS25 | NS | Norway: from Harald Fairhair to Saint Olaf | not written | Opus 5.5 | off | `courses/norse/NS25-norway-from-harald-fairhair-to-saint-olaf.md` |
| 26 | NS26 | NS | Sweden: Svear, Götar and the rune stones | not written | Opus 5.5 | off | `courses/norse/NS26-sweden-svear-gotar-and-the-rune-stones.md` |
| 27 | NS27 | NS | The conversion | not written | Opus 5.5 | off | `courses/norse/NS27-the-conversion.md` |
| 28 | NS28 | NS | Cnut and the North Sea empire | not written | Opus 5.5 | off | `courses/norse/NS28-cnut-and-the-north-sea-empire.md` |
| 29 | NS29 | NS | 1066 and the ends of the Viking Age | not written | Opus 5.5 | off | `courses/norse/NS29-1066-and-the-ends-of-the-viking-age.md` |
| 30 | NS30 | NS | Iceland: the commonwealth that wrote it down | not written | Opus 5.5 | off | `courses/norse/NS30-iceland-the-commonwealth-that-wrote-it-down.md` |
| 31 | NS31 | NS | The Poetic Edda | not written | Opus 5.5 | off | `courses/norse/NS31-the-poetic-edda.md` |
| 32 | NS32 | NS | Skaldic poetry and the kenning | not written | Opus 5.5 | off | `courses/norse/NS32-skaldic-poetry-and-the-kenning.md` |
| 33 | NS33 | NS | Snorri Sturluson and the Prose Edda | not written | Opus 5.5 | off | `courses/norse/NS33-snorri-sturluson-and-the-prose-edda.md` |
| 34 | NS34 | NS | The sagas as sources | not written | Opus 5.5 | off | `courses/norse/NS34-the-sagas-as-sources.md` |
| 35 | NS35 | NS | The outside witnesses | not written | Opus 5.5 | off | `courses/norse/NS35-the-outside-witnesses.md` |
| 36 | NS36 | NS | What Norse religion was | not written | Opus 5.5 | off | `courses/norse/NS36-what-norse-religion-was.md` |
| 37 | NS37 | NS | Creation: Ginnungagap, Ymir and the first people | not written | Opus 5.5 | off | `courses/norse/NS37-creation-ginnungagap-ymir-and-the-first-people.md` |
| 38 | NS38 | NS | Yggdrasil and the shape of the world | not written | Opus 5.5 | off | `courses/norse/NS38-yggdrasil-and-the-shape-of-the-world.md` |
| 39 | NS39 | NS | Odin | not written | Opus 5.5 | off | `courses/norse/NS39-odin.md` |
| 40 | NS40 | NS | Thor | not written | Opus 5.5 | off | `courses/norse/NS40-thor.md` |
| 41 | NS41 | NS | Loki | not written | Opus 5.5 | off | `courses/norse/NS41-loki.md` |
| 42 | NS42 | NS | Freyr, Freyja, Njord and the Vanir | not written | Opus 5.5 | off | `courses/norse/NS42-freyr-freyja-njord-and-the-vanir.md` |
| 43 | NS43 | NS | The other gods and goddesses: a field guide | not written | Opus 5.5 | off | `courses/norse/NS43-the-other-gods-and-goddesses-a-field-guide.md` |
| 44 | NS44 | NS | Giants, dwarfs, elves, dísir, norns and valkyries | not written | Opus 5.5 | off | `courses/norse/NS44-giants-dwarfs-elves-disir-norns-and-valkyries.md` |
| 45 | NS45 | NS | The death of Baldr | not written | Opus 5.5 | off | `courses/norse/NS45-the-death-of-baldr.md` |
| 46 | NS46 | NS | Ragnarok | not written | Opus 5.5 | off | `courses/norse/NS46-ragnarok.md` |
| 47 | NS47 | NS | Cult: sacrifice, halls and sacred places | not written | Opus 5.5 | off | `courses/norse/NS47-cult-sacrifice-halls-and-sacred-places.md` |
| 48 | NS48 | NS | Seiðr, magic and the Sámi neighbours | not written | Opus 5.5 | off | `courses/norse/NS48-seir-magic-and-the-sami-neighbours.md` |
| 49 | NS49 | NS | Death and the afterlife | not written | Opus 5.5 | off | `courses/norse/NS49-death-and-the-afterlife.md` |
| 50 | NS50 | NS | Fate, honour and wisdom: the Hávamál and the heroic ethic | not written | Opus 5.5 | off | `courses/norse/NS50-fate-honour-and-wisdom-the-havamal-and-the-heroic-ethic.md` |
| 51 | NS51 | NS | Sigurd and the Volsungs | not written | Opus 5.5 | off | `courses/norse/NS51-sigurd-and-the-volsungs.md` |
| 52 | NS52 | NS | The other heroes: Helgi, Völund, Starkad and Ragnar | not written | Opus 5.5 | off | `courses/norse/NS52-the-other-heroes-helgi-volund-starkad-and-ragnar.md` |
| 53 | NS53 | NS | Reception: how the Vikings reached you | not written | Opus 5.5 | on | `courses/norse/NS53-reception-how-the-vikings-reached-you.md` |
| 54 | NS54 | NS | Reading a rune stone, a site and a museum | not written | Opus 5.5 | on | `courses/norse/NS54-reading-a-rune-stone-a-site-and-a-museum.md` |
| 55 | NS55 | NS | Capstone: the whole thing in one sitting | not written | Opus 5.5 | off | `courses/norse/NS55-capstone-the-whole-thing-in-one-sitting.md` |
| 56 | DD-NS1 | NS | Building a Viking ship | not written | Opus 5.5 | off | `courses/norse/DD-NS1-building-a-viking-ship.md` |
| 57 | DD-NS2 | NS | Sailing and navigating | not written | Opus 5.5 | off | `courses/norse/DD-NS2-sailing-and-navigating.md` |
| 58 | DD-NS3 | NS | Oseberg | not written | Opus 5.5 | on | `courses/norse/DD-NS3-oseberg.md` |
| 59 | DD-NS4 | NS | Gokstad, Tune, Ladby and the wider family | not written | Opus 5.5 | on | `courses/norse/DD-NS4-gokstad-tune-ladby-and-the-wider-family.md` |
| 60 | DD-NS5 | NS | Skuldelev, Roskilde and the ships that worked | not written | Opus 5.5 | off | `courses/norse/DD-NS5-skuldelev-roskilde-and-the-ships-that-worked.md` |
| 61 | DD-NS6 | NS | The ship in the mind: the synthesis | not written | Opus 5.5 | off | `courses/norse/DD-NS6-the-ship-in-the-mind-the-synthesis.md` |
| 62 | DD-NS7 | NS | How a saga works | not written | Opus 5.5 | off | `courses/norse/DD-NS7-how-a-saga-works.md` |
| 63 | DD-NS8 | NS | Egil's saga, read closely | not written | Opus 5.5 | off | `courses/norse/DD-NS8-egils-saga-read-closely.md` |
| 64 | DD-NS9 | NS | Njál's saga, read closely | not written | Opus 5.5 | off | `courses/norse/DD-NS9-njals-saga-read-closely.md` |
| 65 | DD-NS10 | NS | Laxdæla saga and Gísli's saga, read closely | not written | Opus 5.5 | off | `courses/norse/DD-NS10-laxdla-saga-and-gislis-saga-read-closely.md` |
| 66 | DD-NS11 | NS | The Vinland sagas and Heimskringla, read as history | not written | Opus 5.5 | off | `courses/norse/DD-NS11-the-vinland-sagas-and-heimskringla-read-as-history.md` |
| 67 | DD-NS12 | NS | What the sagas are evidence for: the synthesis | not written | Opus 5.5 | off | `courses/norse/DD-NS12-what-the-sagas-are-evidence-for-the-synthesis.md` |

## Celts

The private course **CE · Celtic history and mythology**, created 13 Dec 2026 (row S-CE0; syllabus designed 13 Dec 2026 on Fable 5.2 by row S-HIST0, `docs/celts-syllabus.md`): the sixth course of Personal Mythology, after Greece, Rome, Egypt, Persia and Norse, read by the Project's own reader (`docs/reader.md`), on the History track. A markdown course (P71; syllabus decision D5), not the history family's form: its modules are CE1 to CE49 and DD-CE1 to DD-CE12 (decision D6), filed as `courses/celts/<code>-<slug>.md`, in Personal Mythology's module anatomy (`kit/AGENT-SPEC.md`, its Celts section). Written under the source-credibility floor (`docs/method.md` §9): no source units; a seed bibliography of 48 references, checked for existence only (of the 48 entries, checked in full 11; checked in part 35 (not counted as checked); not opened 2; struck 0; `vault/celts/notes/bibliography.md`); no case register. Forty-nine core modules in ten syllabus units, and two deep dives of six (the Táin, the druids). 4 of 61 written. A module is written when its file is in `courses/celts/`. Briefs: the course's Briefs page in Academy (`vault/celts/briefs.md`, with the Takes lines in `vault/celts/course.toml`). Build order: the Build order page, in code order (CE1 to CE49, then DD-CE1 to DD-CE12), with no gate; the search flag means a staleness check is owed, on for CE4, CE16, CE34, CE47, CE48 and DD-CE11. Sourcing: `docs/sourcing-standard.md` Parts 1 and 15. Syllabus flags: `vault/celts/notes/syllabus-flags.md`. Decisions: the syllabus's §8. Prompts: `docs/celts-prompts.md`, printed by `kit/next_prompt.py`, in sixteen bundles of up to four modules. Fresh checks: `audits/celts/`.

| # | Unit | Course | Title | Status | Model | Search | Path |
|---|---|---|---|---|---|---|---|
| 1 | CE1 | CE | How we know anything: three kinds of evidence and the evidence key | written 13 Dec 2026 (W-CE1; fresh check `audits/celts/fresh-check-CE1.md`, fix: 39 edits applied, 0 held) | Opus 5.5 | off | `courses/celts/CE1-how-we-know-anything-three-kinds-of-evidence-and-the-evidence-key.md` |
| 2 | CE2 | CE | The word Celt, the languages, the lands and the names | written 17 Dec 2026 (W-CE2; fresh check `audits/celts/fresh-check-CE2.md`, fix: 24 edits applied, 0 held) | Opus 5.5 | off | `courses/celts/CE2-the-word-celt-the-languages-the-lands-and-the-names.md` |
| 3 | CE3 | CE | The timeline spine and how the dates are made | written 17 Dec 2026 (W-CE3; fresh check `audits/celts/fresh-check-CE3.md`, fix: 58 edits applied, 1 held) | Opus 5.5 | off | `courses/celts/CE3-the-timeline-spine-and-how-the-dates-are-made.md` |
| 4 | CE4 | CE | Where the Celtic languages came from | written 17 Dec 2026 (W-CE4; fresh check `audits/celts/fresh-check-CE4.md`, fix: 39 edits applied, 2 held) | Opus 5.5 | on | `courses/celts/CE4-where-the-celtic-languages-came-from.md` |
| 5 | CE5 | CE | Hallstatt: salt, princes and the Mediterranean | not written | Opus 5.5 | off | `courses/celts/CE5-hallstatt-salt-princes-and-the-mediterranean.md` |
| 6 | CE6 | CE | La Tène: the art and the warrior | not written | Opus 5.5 | off | `courses/celts/CE6-la-tene-the-art-and-the-warrior.md` |
| 7 | CE7 | CE | The migrations: Italy, Rome, Delphi and Galatia | not written | Opus 5.5 | off | `courses/celts/CE7-the-migrations-italy-rome-delphi-and-galatia.md` |
| 8 | CE8 | CE | The Celts of Iberia | not written | Opus 5.5 | off | `courses/celts/CE8-the-celts-of-iberia.md` |
| 9 | CE9 | CE | Oppida, coins and the late Iron Age | not written | Opus 5.5 | off | `courses/celts/CE9-oppida-coins-and-the-late-iron-age.md` |
| 10 | CE10 | CE | The Greek and Roman writers on the Celts | not written | Opus 5.5 | off | `courses/celts/CE10-the-greek-and-roman-writers-on-the-celts.md` |
| 11 | CE11 | CE | Gaul before Caesar | not written | Opus 5.5 | off | `courses/celts/CE11-gaul-before-caesar.md` |
| 12 | CE12 | CE | Caesar's war from the Gallic side | not written | Opus 5.5 | off | `courses/celts/CE12-caesars-war-from-the-gallic-side.md` |
| 13 | CE13 | CE | Roman Gaul and the long life of Gaulish | not written | Opus 5.5 | off | `courses/celts/CE13-roman-gaul-and-the-long-life-of-gaulish.md` |
| 14 | CE14 | CE | The druids: the core account | not written | Opus 5.5 | off | `courses/celts/CE14-the-druids-the-core-account.md` |
| 15 | CE15 | CE | The gods and cult of Gaul and Britain | not written | Opus 5.5 | off | `courses/celts/CE15-the-gods-and-cult-of-gaul-and-britain.md` |
| 16 | CE16 | CE | Iron Age Britain | not written | Opus 5.5 | on | `courses/celts/CE16-iron-age-britain.md` |
| 17 | CE17 | CE | The Roman conquest from the British side | not written | Opus 5.5 | off | `courses/celts/CE17-the-roman-conquest-from-the-british-side.md` |
| 18 | CE18 | CE | Roman Britain and what stayed British | not written | Opus 5.5 | off | `courses/celts/CE18-roman-britain-and-what-stayed-british.md` |
| 19 | CE19 | CE | Iron Age Ireland | not written | Opus 5.5 | off | `courses/celts/CE19-iron-age-ireland.md` |
| 20 | CE20 | CE | The Britons after Rome | not written | Opus 5.5 | off | `courses/celts/CE20-the-britons-after-rome.md` |
| 21 | CE21 | CE | Patrick and the conversion of Ireland | not written | Opus 5.5 | off | `courses/celts/CE21-patrick-and-the-conversion-of-ireland.md` |
| 22 | CE22 | CE | Early Irish society: kings, kin and law | not written | Opus 5.5 | off | `courses/celts/CE22-early-irish-society-kings-kin-and-law.md` |
| 23 | CE23 | CE | Monasteries, manuscripts and the travellers | not written | Opus 5.5 | off | `courses/celts/CE23-monasteries-manuscripts-and-the-travellers.md` |
| 24 | CE24 | CE | Wales to 1282 | not written | Opus 5.5 | off | `courses/celts/CE24-wales-to-1282.md` |
| 25 | CE25 | CE | Cornwall, Brittany, Man and the Gaelic north | not written | Opus 5.5 | off | `courses/celts/CE25-cornwall-brittany-man-and-the-gaelic-north.md` |
| 26 | CE26 | CE | Vikings, Normans and the end of the old order | not written | Opus 5.5 | off | `courses/celts/CE26-vikings-normans-and-the-end-of-the-old-order.md` |
| 27 | CE27 | CE | The Irish texts: manuscripts, dates and the nativist quarrel | not written | Opus 5.5 | off | `courses/celts/CE27-the-irish-texts-manuscripts-dates-and-the-nativist-quarrel.md` |
| 28 | CE28 | CE | The cycles and the kinds of tale | not written | Opus 5.5 | off | `courses/celts/CE28-the-cycles-and-the-kinds-of-tale.md` |
| 29 | CE29 | CE | The Book of Invasions | not written | Opus 5.5 | off | `courses/celts/CE29-the-book-of-invasions.md` |
| 30 | CE30 | CE | The Tuatha Dé Danann and the battles of Mag Tuired | not written | Opus 5.5 | off | `courses/celts/CE30-the-tuatha-de-danann-and-the-battles-of-mag-tuired.md` |
| 31 | CE31 | CE | The gods of Ireland: a field guide, and whether they are gods | not written | Opus 5.5 | off | `courses/celts/CE31-the-gods-of-ireland-a-field-guide-and-whether-they-are-gods.md` |
| 32 | CE32 | CE | The síd and the Otherworld | not written | Opus 5.5 | off | `courses/celts/CE32-the-sid-and-the-otherworld.md` |
| 33 | CE33 | CE | Sovereignty and the sacred king | not written | Opus 5.5 | off | `courses/celts/CE33-sovereignty-and-the-sacred-king.md` |
| 34 | CE34 | CE | The year: Samain, Imbolc, Beltaine, Lugnasad | not written | Opus 5.5 | on | `courses/celts/CE34-the-year-samain-imbolc-beltaine-lugnasad.md` |
| 35 | CE35 | CE | The Ulster Cycle: the court of Conchobar | not written | Opus 5.5 | off | `courses/celts/CE35-the-ulster-cycle-the-court-of-conchobar.md` |
| 36 | CE36 | CE | Cú Chulainn | not written | Opus 5.5 | off | `courses/celts/CE36-cu-chulainn.md` |
| 37 | CE37 | CE | The Táin Bó Cúailnge: the core account | not written | Opus 5.5 | off | `courses/celts/CE37-the-tain-bo-cuailnge-the-core-account.md` |
| 38 | CE38 | CE | Kings, fate and madness: the Cycles of the Kings | not written | Opus 5.5 | off | `courses/celts/CE38-kings-fate-and-madness-the-cycles-of-the-kings.md` |
| 39 | CE39 | CE | Finn and the fíana | not written | Opus 5.5 | off | `courses/celts/CE39-finn-and-the-fiana.md` |
| 40 | CE40 | CE | The Welsh texts: manuscripts and dates | not written | Opus 5.5 | off | `courses/celts/CE40-the-welsh-texts-manuscripts-and-dates.md` |
| 41 | CE41 | CE | The Four Branches of the Mabinogi | not written | Opus 5.5 | off | `courses/celts/CE41-the-four-branches-of-the-mabinogi.md` |
| 42 | CE42 | CE | Culhwch, the dreams and the romances | not written | Opus 5.5 | off | `courses/celts/CE42-culhwch-the-dreams-and-the-romances.md` |
| 43 | CE43 | CE | Are there Welsh gods? The children of Dôn and of Llŷr | not written | Opus 5.5 | off | `courses/celts/CE43-are-there-welsh-gods-the-children-of-don-and-of-llyr.md` |
| 44 | CE44 | CE | Taliesin, Aneirin and Myrddin: the early poetry | not written | Opus 5.5 | off | `courses/celts/CE44-taliesin-aneirin-and-myrddin-the-early-poetry.md` |
| 45 | CE45 | CE | Arthur in the Celtic sources | not written | Opus 5.5 | off | `courses/celts/CE45-arthur-in-the-celtic-sources.md` |
| 46 | CE46 | CE | Folklore and survival | not written | Opus 5.5 | off | `courses/celts/CE46-folklore-and-survival.md` |
| 47 | CE47 | CE | Reception: how the Celts were made | not written | Opus 5.5 | on | `courses/celts/CE47-reception-how-the-celts-were-made.md` |
| 48 | CE48 | CE | Reading Celtic art, a site and a museum | not written | Opus 5.5 | on | `courses/celts/CE48-reading-celtic-art-a-site-and-a-museum.md` |
| 49 | CE49 | CE | Capstone: the whole thing in one sitting | not written | Opus 5.5 | off | `courses/celts/CE49-capstone-the-whole-thing-in-one-sitting.md` |
| 50 | DD-CE1 | CE | The text and its makers | not written | Opus 5.5 | off | `courses/celts/DD-CE1-the-text-and-its-makers.md` |
| 51 | DD-CE2 | CE | The fore-tales and the reasons for the war | not written | Opus 5.5 | off | `courses/celts/DD-CE2-the-fore-tales-and-the-reasons-for-the-war.md` |
| 52 | DD-CE3 | CE | The boyhood deeds and the fords | not written | Opus 5.5 | off | `courses/celts/DD-CE3-the-boyhood-deeds-and-the-fords.md` |
| 53 | DD-CE4 | CE | Fer Diad | not written | Opus 5.5 | off | `courses/celts/DD-CE4-fer-diad.md` |
| 54 | DD-CE5 | CE | Medb, Fergus and the women of the Táin | not written | Opus 5.5 | off | `courses/celts/DD-CE5-medb-fergus-and-the-women-of-the-tain.md` |
| 55 | DD-CE6 | CE | What the Táin is evidence for: the synthesis | not written | Opus 5.5 | off | `courses/celts/DD-CE6-what-the-tain-is-evidence-for-the-synthesis.md` |
| 56 | DD-CE7 | CE | Every ancient passage, in order | not written | Opus 5.5 | off | `courses/celts/DD-CE7-every-ancient-passage-in-order.md` |
| 57 | DD-CE8 | CE | Caesar's druids against Posidonius's | not written | Opus 5.5 | off | `courses/celts/DD-CE8-caesars-druids-against-posidoniuss.md` |
| 58 | DD-CE9 | CE | The archaeology of ritual | not written | Opus 5.5 | off | `courses/celts/DD-CE9-the-archaeology-of-ritual.md` |
| 59 | DD-CE10 | CE | The druids of Ireland and Wales | not written | Opus 5.5 | off | `courses/celts/DD-CE10-the-druids-of-ireland-and-wales.md` |
| 60 | DD-CE11 | CE | The druids since 1500 | not written | Opus 5.5 | on | `courses/celts/DD-CE11-the-druids-since-1500.md` |
| 61 | DD-CE12 | CE | What can be said about the druids: the synthesis | not written | Opus 5.5 | off | `courses/celts/DD-CE12-what-can-be-said-about-the-druids-the-synthesis.md` |

## Courses to come (Personal Mythology)

Listed in `catalog.toml` (the History track's `planned`; the top-level `next` until P-DEC12) as coming soon, with a scope and reading spine each: English, Scottish, Chinese, Japanese (Egypt left the list on 23 Nov 2026 for its own section above, row S-EG0; Persia on 13 Dec 2026, row S-PE0; Norse on 13 Dec 2026, row S-NS0; Celtic on 13 Dec 2026, row S-CE0). A new course is added with the `new-course` skill.

## Courses to come (Supply Chain)

Listed in `catalog.toml` (`planned` of the Supply Chain track in `tracks`, `THEMES` in `kit/courses.py`) as coming soon, after Supply Chain Execution for Product Teams, Supply Chain Planning for Product Teams and AI in Supply Chain Execution and in this order, each with its title, its scope line and its teaser, word for word from the design chat's list of 19 Nov 2026 (syllabus decision D12): Warehouse Automation and Robotics; Last Mile and Omni-channel Fulfilment. None has a syllabus, a brief, a data folder or a writing row; each needs its own design chat on Fable before anything is queued for it (row P-SCE10). A course on the logistics provider's business is left off: it is promised only if DD-SCE1 proves too thin.
