# AI Finance & Accounting Transformation: 12-Month Plan

*Version 1.0 · December 2026 · Written for a generic medium-to-large tech company; adapt targets to your Day-30 baseline.*

## Executive summary

We recommend a 12-month, gated program that starts in the Controller's organization, where work is high-volume, rules-based and easy to measure. FP&A follows in the second wave, once the data and the controls are proven. The program uses the AI already in the stack (ERP, close and EPM vendors) plus the approved enterprise LLM before it builds anything custom.

**The thesis.** In finance, the value of AI depends on trust. Auditors, the CAO and the board will accept AI in the close only if every output can be traced, reviewed and reproduced. Governance is therefore built into the work from day one, and Internal Audit helps design it rather than reviewing it after the fact.

**What we will deliver in 12 months** (targets to confirm against the Day-30 baseline):

- Close cycle shortened by 2 to 3 business days, with no increase in post-close adjustments
- Manual effort on reconciliations and flux commentary cut by 40 to 60% in the accounts in scope
- Forecast and BvA commentary cycle cut by about 30%, with forecast accuracy measured every month
- 15 to 20% of finance capacity moved from preparation to analysis, with no reduction in headcount promised up front
- An AI control framework that the external auditor has reviewed before year-end testing

**The ask.** A CFO-chaired steering committee, a named business owner for each use case, a core team of 6 to 8 people, and funding released in three tranches tied to the gates in the roadmap.

## Where to begin: a 30-day diagnostic

The first 30 days produce a baseline, a ranked backlog and a signed governance charter. No new tool is bought in this period. The diagnostic earns credibility with the CAO and Internal Audit, and it stops the program from automating a broken process.

1. **Week 1: Leadership interviews.** Speak with the CFO, CAO, Controller, VP FP&A, Tax, Treasury, CIO, CISO, the Chief Audit Executive and the external audit partner. In each conversation, establish their pain points, their appetite for risk and what a win at month 12 looks like to them.
2. **Weeks 1 and 2: Process and time study.** Map the close calendar task by task and day by day. Inventory reconciliations by risk rating, manual journal entries, flux thresholds, the forecast cycle and the hours spent on the reporting pack. Use data from the close tool and a two-week time survey.
3. **Weeks 2 and 3: Data and systems readiness.** Assess ERP, subledgers, EPM and warehouse data for quality, lineage and access. Audit AI features already licensed but not turned on, such as NetSuite Intelligent Close Manager or the Adaptive Planning Agent. These are often the cheapest first wins.
4. **Week 3: Controls baseline with Internal Audit.** List the SOX key controls that touch each candidate process, the history of deficiencies and where the auditor relies on those controls. This sets out which use cases fall inside ICFR scope and which do not.
5. **Week 4: Synthesis and readout.** Present the baseline scorecard, an opportunity heat map and the Wave 1 recommendation to the CFO and CAO for a decision.

**Baseline metrics to capture:** days to close, hours per close by team, the share of reconciliations auto-certified, manual journal entry volume, post-close adjustments, forecast error (MAPE) by line, and hours to produce the flash and BvA packs.

**Quick win in parallel:** give a cohort of about 20 finance champions the approved enterprise LLM, a prompt library and clear usage rules. Restrict it to productivity work outside ICFR, such as policy research, memo drafts and Excel help. This builds momentum and surfaces the champions for Wave 1.

## Stakeholder alignment and governance

Win the CAO first and frame the case for the CFO in board terms. The CAO can stop any close use case, so controls must be co-designed with the CAO and Internal Audit. The CFO needs a story that goes past headcount: boards weight decision quality and growth, yet a [Gartner survey](https://www.gartner.com/en/newsroom/press-releases/2026-07-20-gartner-survey-shows-45-percent-of-cfos-say-their-ai-investments-lean-towwards-productivity-while-20-percent-say-these-investments-lean-towards-decision-quality) found 45% of finance AI investment leans to productivity and only 20% to decision quality.

| Stakeholder | Primary concern | What earns buy-in | Role in the program |
| --- | --- | --- | --- |
| CFO | Return on investment, board narrative, capacity for growth | A value case tied to decision quality as well as efficiency; funding released in tranches | Executive sponsor; chairs the steering committee |
| CAO / Controller | Clean close, no audit findings, SOX | Controls co-designed with Internal Audit; human sign-off kept; auditor briefed early | Co-sponsor; owns the Wave 1 close use cases |
| VP FP&A | Forecast credibility, speed of answers to leadership | BvA commentary and scenario answers in hours, not days | Owns the Wave 2 planning use cases |
| VP Accounting Ops (AP, AR, shared services) | Volume, staffing pressure | Exception-only work queues and a clear redeployment plan | Owns the AP and AR use cases |
| CIO / Enterprise Architecture | Integration, cost, vendor sprawl | Reuse of existing platforms and one reference architecture | Design authority; owns the platforms |
| CISO, Legal, Privacy | Data leakage, vendor terms, model risk | Data classification, no training on company data, signed data processing terms | Approver at each gate |
| Chief Audit Executive | ICFR reliance, independence | A seat in control design and complete evidence logs | Advises on control design; gives independent assurance |
| External auditor | Evidence and reliance on controls | Walkthrough of the AI control framework before year-end testing | Consulted each quarter |
| Finance staff | Job security, workload | Training, career paths, credit for wins | Champions, testers, process owners |

**Governance cadence**

- **Steering committee (monthly):** CFO (chair), CAO, CIO, VP FP&A, with the Chief Audit Executive as observer. It releases funding tranches and makes go/no-go calls at each gate.
- **AI Finance Council (every two weeks):** the program lead, Controller, FP&A lead, IT architect, Security and an Internal Audit adviser. It approves use cases, reviews evaluation results and keeps the AI inventory.
- **Use-case pods (weekly):** a business owner, a forward-deployed engineer or builder, and a process analyst for each use case.
- **Audit committee (quarterly briefing):** the AI inventory, which financial statement areas rely on AI, and test results. This matches the questions the [SEC Chief Accountant's December 2026 statement](https://www.debevoise.com/insights/publications/2026/12/sec-chief-accountant-issues-guidance-on-use-of-ai) expects audit committees to ask.

## Use-case prioritization and the Wave 1 portfolio

Wave 1 targets controllership work that is high-volume and rules-based, where a human reviewer already exists as the control. This puts AI where results are easiest to measure and the control design is simplest. FP&A use cases follow in Wave 2, because forecasting and insight work take longer to pay back: a [Gartner survey of 160 finance leaders](https://www.gartner.com/en/newsroom/press-releases/2026-09-24-gartner-says-cfos-must-take-a-more-disciplined-approach) found data extraction, AP/AR automation and report creation return value within 9 to 10 months, while forecasting and insight generation take longer.

**Scoring model.** Each candidate is scored from 1 to 5 on four weighted criteria, using data from the diagnostic:

- **Value (40%):** hours released, days off the close, risk reduced, impact on decisions
- **Feasibility (30%):** data readiness, maturity of vendor capability, integration effort
- **Control complexity, inverse (20%):** ICFR exposure, effort to evidence the control
- **Sponsor readiness (10%):** a named owner who will run the pilot and adopt the result

| # | Use case | Wave | Why it ranks here | Business owner | Primary KPI |
| --- | --- | --- | --- | --- | --- |
| 1 | Reconciliations and transaction matching (bank, intercompany, high-volume balance sheet accounts) | 1 | High volume, rules-based and mature in vendor tools; the preparer still certifies | Controller | Share auto-matched; hours per reconciliation |
| 2 | Flux and variance commentary drafts | 1 | Pain felt in every team; output is a draft that the account owner reviews | Controller | Hours per flux cycle; reviewer edit rate |
| 3 | Journal entry anomaly review across 100% of entries | 1 | Adds control coverage instead of replacing a control, which auditors welcome | CAO | Population coverage; exceptions found |
| 4 | AP invoice capture, coding and PO matching | 1 | Fastest payback category in the Gartner data | VP Accounting Ops | Touchless invoice rate; cost per invoice |
| 5 | Finance knowledge assistant (policies, close checklist, technical accounting research) | 1 | Outside ICFR, quick to adopt, builds AI literacy | Controller | Weekly active users; time to answer |
| 6 | BvA and management pack commentary | 2 | Builds on the flux pattern from Wave 1 | VP FP&A | Pack cycle time |
| 7 | Driver-based forecast run as a shadow to the analyst forecast | 2 | Needs clean history from Wave 1 data work; proven in parallel before use | VP FP&A | Forecast error (MAPE) against analysts |
| 8 | Accrual estimates with variance thresholds | 2 | Needs the evidence and evaluation patterns proven in Wave 1 | Controller | Accrual true-up variance |
| 9 | 13-week cash forecast with AR collection prediction | 2 | High value to Treasury; depends on AR data quality | Treasurer | Cash forecast accuracy |

**Deferred beyond month 12:** posting journal entries without human approval, revenue recognition judgments, tax provision and external reporting drafts. These are heavy on judgment and high in ICFR exposure. They belong after the control framework has a year of evidence behind it.

## AI tooling landscape

The tooling rule is to switch on embedded AI first, extend it with the enterprise LLM second, and build custom agents last. Embedded features in the ERP, close and EPM tools are already licensed and governed, so they are the cheapest path to Wave 1 value. Custom agents on the enterprise LLM and the warehouse are where the company differentiates, and they come in once the data and controls are proven. This follows the build-and-buy approach [Gartner recommends](https://www.gartner.com/en/finance/trends/finance-top-priorities-for-cfos/unlocked) for 2026.

| Layer | Options to evaluate (December 2026) | Role in this program |
| --- | --- | --- |
| ERP-embedded AI | NetSuite [Intelligent Close Manager, AI bank matching and flux analysis](https://www.crowe.com/insights/netsuite-blog/netsuite-2026-2-release-brings-ai-into-the-erp-core) (2026.1 and 2026.2); the [Autonomous Close workspace](https://hpcwire.com/aiwire/2026/10/27/oracle-netsuite-adds-more-than-45-ai-skills-for-financial-and-operational-tasks) announced in October 2026; SAP Joule agents, including the [Accounting Accruals Agent](https://news.sap.com/?p=239691); Oracle Fusion AI agents; Workday Financials agents | Turn on in Wave 1 for close monitoring, bank matching and flux. Treat announced features as roadmap until they reach GA. |
| Close and reconciliation | BlackLine [Verity Prepare](https://www.barchart.com/story/news/3477217/blackline-advances-governed-ai-for-finance-with-general-availability-of-verity-prepare) (multi-agent preparation, GA); FloQast [Close AI package](https://www.datastudios.org/post/blackline-vs-floqast-month-end-close-ai-features-editions-pricing) (agents, AI matching, journal entry posting); [Numeric](https://www.numeric.io/blog/floqast-vs-blackline) (MCP access to close data); Trintech | Wave 1 reconciliations, matching and flux. Extend the platform already in place before adding a new one. |
| EPM and planning | Adaptive [Planning Agent](https://doc.workday.com/adaptive-planning/en-us/what-s-new/releases/2026r1-release-notes/ask-workday-for-adaptive-planning.html) (production March 2026), [Decision Intelligence and an MCP server](https://www.workday.com/en-au/products/adaptive-planning/ai-innovation.html); Anaplan [CoModeler, Custom Analyst and Agent Studio](https://www.anaplan.com/news/anaplan-announces-latest-ai-driven-innovations-applications-to-advance-enterprise-decision-making/); Pigment [Modeler and Analyst agents](https://resources.rework.com/de/tools/fpa-planning/pigment-vs-workday-adaptive-planning) | Wave 2 BvA commentary, scenarios and driver-based forecasting |
| Data and ML platform | Snowflake Cortex AI (SQL AI functions, Cortex Analyst); Databricks AI Functions, Agent Bricks and Genie | The governed data layer, the forecasting models and the data behind the commentary agents. Data stays in place under existing access controls. |
| Enterprise LLM and agents | Claude Enterprise with the [finance agent templates](https://www.anthropic.com/news/finance-agents) (including a month-end closer and a statement auditor) and the Excel and Microsoft 365 add-ins; ChatGPT Enterprise; Microsoft 365 Copilot | The knowledge assistant, commentary drafting and cross-system agents that reach the ERP, EPM and warehouse through MCP connectors |
| AP, AR and treasury | AP automation and AR collections platforms (for example Coupa, Tipalti, HighRadius); ERP-native capture | Wave 1 invoice capture and coding; Wave 2 collection prediction for the cash forecast |

**Selection criteria** (scored in a 2 to 3 week bake-off per category):

1. **Control evidence:** full logs of inputs, outputs, model versions and reviewer sign-off; a SOC 1 Type II that covers the AI features and names any carve-out for the underlying model provider
2. **Data protection:** no training on company data, data residency, role-based access inherited from the source system
3. **Openness:** MCP or API access, so that agents can work across systems without lock-in
4. **Accuracy on our data:** measured on the evaluation set from the diagnostic, not on the vendor demo
5. **Commercial model:** cost per agent, seat or consumption, modeled at scale
6. **Proof at our size:** reference customers of similar size and complexity

## How to test and implement

Every use case follows the same six-stage path, which takes 8 to 12 weeks from definition to supervised production. Nothing is relied on until it has matched human results in a shadow run. The design follows the [SEC Chief Accountant's December 3, 2026 statement](https://www.debevoise.com/insights/publications/2026/12/sec-chief-accountant-issues-guidance-on-use-of-ai): keep a human in the lead, review every output at first, and move to sampling only once accuracy is proven. It also follows COSO's [February 2026 guidance on internal control over generative AI](https://dart.deloitte.com/USDART/tree/vsid/924164).

1. **Define (weeks 0 to 1).** Map the process and its controls. The business owner and Internal Audit sign off on success criteria and kill criteria. Run the ICFR scope test: does the tool create, transform or classify data that feeds the financial statements, and could its error get through without a human catching it?
2. **Build the evaluation set (weeks 1 to 2).** Assemble a golden dataset from 3 to 6 prior closes with known answers: certified reconciliations, approved flux comments, entries that review flagged. This is the yardstick for every vendor and every build.
3. **Build in a sandbox (weeks 2 to 5).** Configure the vendor tool or build the agent against a non-production data copy. Prompts, skills and configurations are version-controlled like code.
4. **Shadow run (one to two closes).** The AI runs in parallel while people work as usual. Results are compared line by line, and no one relies on the AI output.
5. **Supervised production (two closes).** The AI output is used, every item is reviewed, and each sign-off is logged against the output it approved.
6. **Scale and monitor.** Move to risk-based sampling only after thresholds hold for three consecutive closes and Internal Audit agrees. Drift monitoring and monthly accuracy reports continue.

**Example go/no-go thresholds** (set per use case in the Define stage):

| Use case | Accuracy threshold | Hard stop |
| --- | --- | --- |
| Transaction matching | 98% or more of matches correct on the evaluation set | Any false match above the materiality threshold |
| Flux commentary | Reviewer edit rate below 30% after two closes | Any commentary that misstates the direction or the driver of a variance |
| Journal entry anomaly review | Recall of 95% or more on known exceptions | A known exception missed in the shadow run |
| Invoice coding | 95% or more of fields correct; 60% or more touchless | Coding errors that bypass the PO match |

**Control design for every use case**

- **AI inventory:** each tool, its owner, its ICFR scope decision and its model version
- **Review control:** a named reviewer with a documented precision of review, evidenced in the tool
- **Audit trail:** inputs, outputs, model version and reviewer sign-off captured at run time, because an AI output may not reproduce on a second run
- **Change management:** changes to prompts, models and configurations follow the ITGC change process, with regression tests against the evaluation set
- **Access:** agents run on least-privilege service accounts, with no rights to post entries in Year 1
- **Vendor assurance:** review of the SOC 1 Type II, carve-outs for model providers and compensating controls

## 12-month roadmap

The program runs in four quarterly phases across four workstreams. Funding is released in three tranches at the start, at Gate 1 and at Gate 2.

![12-month roadmap: 4 phases, 4 workstreams, 3 gates](assets/roadmap.png)

FP&A use cases enter production only after the close use cases have passed Gate 2. Each gate is a steering committee decision based on the scorecard and the go/no-go thresholds.

## Operating model, talent and change management

A small central team sets the standards and builds the shared tooling, and champions inside each finance team drive adoption. Technology is rarely the binding constraint. [Gartner](https://www.gartner.com/en/newsroom/press-releases/2026-09-24-gartner-says-cfos-must-take-a-more-disciplined-approach) now names low AI literacy as the most significant barrier to finance AI.

**Core team (6 to 8 people)**

- Program lead (Director, Finance Transformation), reporting to the CFO
- Two forward-deployed engineers or AI builders who sit with the process owners
- A finance data engineer for the warehouse, the data pipelines and the evaluation sets
- A controls lead with an audit background, the day-to-day partner to Internal Audit
- A change and enablement lead
- System integrator or vendor partners for each platform, brought in as needed

**Hub and spoke.** The hub, an AI Finance Center of Excellence, owns the standards, the evaluation sets, the AI inventory and the reference architecture. The spokes are champions in each team, about one for every 15 staff, who find use cases and support their peers.

**Role design.** Preparers become reviewers and exception analysts, and new roles appear, such as finance AI operator and agent owner. Gartner expects the finance pyramid to [become a diamond](https://www.gartner.com/en/finance/trends/finance-transformation-leader-agenda/unlocked) as AI removes entry-level work. The program needs a deliberate plan for how future controllers will learn the fundamentals.

**Training in three tiers**

1. **Everyone (4 hours):** AI literacy, the usage policy, and what may and may not go into a prompt
2. **Power users (2 days):** prompting, the Excel and EPM assistants, and reviewing AI output critically
3. **Builders (ongoing):** building agents, writing evaluations and managing changes under ITGC

**Change narrative.** The message is that hours are being moved, not jobs cut. Each business owner publishes where the released hours go: analysis, business partnering, controls work. Champions are recognized publicly, and adoption is tracked like any other KPI.

## Value scorecard

The steering committee reviews one scorecard each month, measured against the Day-30 baseline. Value is reported as capacity released and outcomes improved, never as AI activity. Gartner found that [only 7% of finance organizations](https://www.gartner.com/en/newsroom/press-releases/2026-06-08-gartner-says-cfos-need-structured-finance-ai-roadmaps) report high impact from AI, so the scorecard is how this program shows it is different.

| Dimension | KPI | Month 6 target | Month 12 target |
| --- | --- | --- | --- |
| Speed | Business days to close | 1 day faster | 2 to 3 days faster |
| Speed | Hours to produce the BvA and management pack | Baseline set | 30% lower |
| Efficiency | Hours per reconciliation (accounts in scope) | 30% lower | 50% lower |
| Efficiency | Touchless AP invoice rate | 40% | 60% or more |
| Quality and control | Post-close adjustments | No increase | 20% lower |
| Quality and control | Journal entries reviewed by anomaly detection | 100% | 100% |
| Quality and control | Audit findings tied to AI use cases | Zero | Zero |
| Decision quality | Forecast error (MAPE) on in-scope lines | Shadow forecast running | Better than the analyst-only forecast |
| Adoption | Weekly active users among finance staff | 50% | 80% |
| Capacity | Finance hours moved from preparation to analysis | 5 to 8% | 15 to 20% |

The financial value is the hours released multiplied by loaded cost, plus avoided hiring as the company grows. It is reported against program spend at each gate.

## Key risks and mitigations

The largest risk is not a wrong answer from the AI. It is a reviewer who stops reviewing. Most mitigations therefore target human behavior and evidence as much as the technology.

| Risk | Impact | Mitigation |
| --- | --- | --- |
| Automation bias: reviewers approve AI output without real review | High | Seeded test exceptions in review queues; reviewer accuracy tracked; Internal Audit tests the precision of review |
| Hallucinated or wrong commentary reaches leadership | High | Commentary limited to drivers found in the data, with links back to source; owner sign-off; hard stop on misstated drivers |
| ICFR scope misjudged, leading to an audit finding | High | Scope test signed by the CAO and Internal Audit for each use case; external auditor walkthrough before year-end |
| Poor data quality limits accuracy | Medium | Data readiness scored in the diagnostic; Wave 2 depends on data fixes in Wave 1 |
| Announced vendor features slip or underperform | Medium | Selection on GA features only; bake-offs on company data; contract terms tied to delivery |
| Shadow AI: staff paste sensitive data into unapproved tools | Medium | A sanctioned enterprise LLM in place from Day 1, a clear usage policy and data loss prevention controls |
| Staff resistance and fear for jobs | Medium | A published redeployment plan, champions in each team, adoption tracked as a KPI |
| Consumption costs grow faster than value | Medium | Unit economics per use case reviewed at each gate; usage budgets and alerts |
| Model or version changes alter outputs | Medium | Pinned model versions, regression tests against the evaluation set before any upgrade |
| Too much depends on a few builders | Low | Shared code repositories, documented agents, and a second owner for each agent |

## First 90 days

By Day 90, the diagnostic is complete, governance is chartered, and the first two Wave 1 use cases are in shadow runs on a live close.

**Days 1 to 30: diagnose**

- [ ] Hold leadership interviews, including Internal Audit and the external audit partner
- [ ] Finish the close time study and the reconciliation and journal entry inventories
- [ ] Audit AI features already licensed but not in use
- [ ] Launch the enterprise LLM pilot with 20 champions, outside ICFR scope
- [ ] Present the baseline scorecard and the Wave 1 recommendation to the CFO and CAO

**Days 31 to 60: mobilize**

- [ ] Ratify the steering committee and AI Finance Council charters, the AI usage policy and the ICFR scope test
- [ ] Staff the core team and name a business owner for each Wave 1 use case
- [ ] Build evaluation sets from prior closes for reconciliations and flux
- [ ] Turn on the embedded ERP and close-tool AI features in a sandbox
- [ ] Run vendor bake-offs where a capability gap remains

**Days 61 to 90: prove**

- [ ] Start shadow runs for reconciliations and flux commentary on a live close
- [ ] Turn on journal entry anomaly review for 100% of entries as a detective aid
- [ ] Walk the external auditor through the AI control framework
- [ ] Present the Gate 1 results and request tranche 2 funding

**Asks of the CFO**

1. Chair the steering committee and attend Gate 1 in person.
2. Release tranche 1 funding for the diagnostic, the core team and the pilots.
3. Have the CAO and Chief Audit Executive name delegates to the AI Finance Council by Day 30.
4. Agree with HR and the CAO that released capacity will be redeployed, not cut, in Year 1.
5. Sponsor a 30-minute briefing to the audit committee in the first quarter.

## Sources

- [SEC Chief Accountant statement on AI in financial reporting, December 3, 2026 (Debevoise summary)](https://www.debevoise.com/insights/publications/2026/12/sec-chief-accountant-issues-guidance-on-use-of-ai)
- [COSO, Achieving Effective Internal Control Over Generative AI, February 2026 (Deloitte DART)](https://dart.deloitte.com/USDART/tree/vsid/924164)
- [Gartner: CFOs must take a more disciplined approach to finance AI investment, September 2026](https://www.gartner.com/en/newsroom/press-releases/2026-09-24-gartner-says-cfos-must-take-a-more-disciplined-approach)
- [Gartner: 45% of CFOs say AI investments lean toward productivity, July 2026](https://www.gartner.com/en/newsroom/press-releases/2026-07-20-gartner-survey-shows-45-percent-of-cfos-say-their-ai-investments-lean-towwards-productivity-while-20-percent-say-these-investments-lean-towards-decision-quality)
- [Gartner: CFOs need structured finance AI roadmaps, June 2026](https://www.gartner.com/en/newsroom/press-releases/2026-06-08-gartner-says-cfos-need-structured-finance-ai-roadmaps)
- [Oracle NetSuite SuiteWorld 2026 announcements](https://hpcwire.com/aiwire/2026/10/27/oracle-netsuite-adds-more-than-45-ai-skills-for-financial-and-operational-tasks)
- [Anthropic: Agents for financial services, May 2026](https://www.anthropic.com/news/finance-agents)
- [Workday Adaptive Planning AI innovation](https://www.workday.com/en-au/products/adaptive-planning/ai-innovation.html)
- [Anaplan AI innovations, March 2026](https://www.anaplan.com/news/anaplan-announces-latest-ai-driven-innovations-applications-to-advance-enterprise-decision-making/)
