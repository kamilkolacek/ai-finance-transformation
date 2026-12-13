# AI Workflow Automation Plan by Finance Process

**Northwind Cloud, Inc.** (fictional example company) · Version 1.0 · Owner: Director, Finance Transformation · Reviewed by: Controller, VP FP&A, VP Accounting Ops, Internal Audit

This plan goes through each finance workflow end to end and decides, step by step, where AI should automate the work, where it should assist a person, and where people stay in charge. It turns the [transformation plan](transformation-plan.md) into a process-level roadmap. Every step it recommends still follows the [use-case playbook](../04-delivery/use-case-playbook.md): intake, scope test, evaluation, shadow run, then supervised production.

## 1. How to read this plan

Each workflow step is given one of three AI roles:

| AI role | What it means | Who decides | Year 1 example |
| --- | --- | --- | --- |
| **Automate** | The system does the work end to end; people handle exceptions and review results. Uses deterministic rules or proven models. | Exceptions go to a person; outputs are reviewed by sample or in full | Matching bank lines to cash receipts |
| **Assist** | AI drafts, extracts, suggests or flags; a person reviews and decides every item | A named person, every time | Drafting flux commentary; suggesting GL coding |
| **Human-led** | The step needs judgment, negotiation or accountability that AI should not take on. AI may help with research only. | A person | Revenue recognition judgments; approving payments |

**Two rules apply in every workflow during Year 1:**

1. No AI agent posts journal entries, releases payments, changes master data or approves anything. Where this plan says "Automate", the automation runs in the system of record (NetSuite, BlackLine) under existing configuration and IT general controls, with people reviewing the results.
2. Every step that feeds the financial statements goes through the [ICFR scope assessment](../03-controls/icfr-scope-assessment.md) before it is built.

**Waves:** Wave 1 = months 1 to 6; Wave 2 = months 7 to 12; Year 2 = after the first year of evidence.

## 2. Summary across workflows

| # | Workflow | AI opportunity | Control sensitivity | Lead use case | Wave |
| --- | --- | --- | --- | --- | --- |
| 1 | Order-to-cash | High | Medium | Cash application and collections prioritization | 1 |
| 2 | Procure-to-pay and purchase orders | High | Medium | Invoice capture, coding and PO matching | 1 |
| 3 | Revenue recognition | Medium | High | Contract data extraction for review | 2 |
| 4 | GL and balance sheet reconciliations | High | High | Reconciliation preparation and matching | 1 |
| 5 | Bank and cash reconciliations | High | High | AI-assisted bank matching | 1 |
| 6 | Journal entries and accruals | Medium | High | Journal entry anomaly review | 1 |
| 7 | Intercompany | Medium | High | Intercompany matching and mismatch triage | 1 |
| 8 | Month-end close management | High | Medium | Close monitoring and flux commentary | 1 |
| 9 | Consolidation and financial statements, incl. cash flow | Medium | High | Cash flow statement build checks and tie-outs | 2 |
| 10 | Fixed assets and leases | Medium | Medium | Capitalization review and lease data extraction | 2 |
| 11 | Payroll accounting and expense management | Medium | Medium | Expense audit and payroll reconciliation | 2 |
| 12 | Tax | Low to medium | High | Tax provision data gathering; indirect tax review | Year 2 |
| 13 | Treasury and cash forecasting | High | Medium | 13-week cash forecast | 2 |
| 14 | FP&A planning and forecasting | High | Low to medium | Driver-based forecast and variance commentary | 2 |
| 15 | Management reporting and analytics | High | Low | Management pack commentary and self-service Q&A | 2 |

**Opportunity** reflects volume, repeatability and hours at stake. **Control sensitivity** reflects how directly the step feeds the financial statements and SOX key controls. The highest-priority workflows are the ones with high opportunity and a reviewer already in place, which is why reconciliations, bank recs, P2P, O2C and close management lead Wave 1.

## 3. Workflow plans

### 3.1 Order-to-cash

**Scope:** from signed contract to cash in the bank, including billing, collections, cash application and credit.

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Contract and order entry | Assist | Extract order terms (products, prices, dates, billing frequency) from signed contracts and flag differences from the CRM opportunity | Claude Enterprise; NetSuite |
| Billing and invoicing | Automate | Recurring billing runs from contract schedules in the ERP; AI flags unusual invoices (price changes, missing PO numbers) before sending | NetSuite billing |
| Cash application | Automate | Match incoming payments to open invoices, including partial and bundled payments, using remittance data read from emails and PDFs | NetSuite AI matching; AR automation tool |
| Collections | Assist | Rank accounts by likelihood of late payment; draft dunning emails in the customer's context for the collector to send | AR automation tool; Claude Enterprise |
| Disputes and credits | Assist | Summarize the dispute history and supporting documents; suggest a resolution; a person approves any credit | Claude Enterprise |
| Credit decisions | Human-led | AI summarizes credit reports and payment history for the credit analyst | Claude Enterprise |
| Bad debt reserve | Assist | Model expected losses from aging and payment behavior; the Controller approves the reserve | Snowflake; Excel |

**Controls and guardrails:** credit memos and write-offs keep existing approval limits; AI-drafted customer emails are reviewed before sending; cash application exceptions route to AR staff.

**KPIs:** auto-applied cash rate; DSO; collector hours per account; unapplied cash balance.

**Wave and dependencies:** Wave 1 for cash application and collections prioritization. Needs clean remittance data and the AR aging in Snowflake.

### 3.2 Procure-to-pay and purchase orders

**Scope:** from purchase request to vendor payment, including PO creation, vendor onboarding, invoice processing and payment runs.

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Purchase requisitions | Assist | Turn a plain-language request into a requisition with suggested vendor, category, GL account and cost center | Procurement tool; Claude Enterprise |
| PO creation and approval | Assist | Pre-fill POs from requisitions and contracts; flag POs that split spend to avoid approval limits | NetSuite |
| Vendor onboarding | Assist | Extract data from W-9s and bank letters; check for duplicates and sanctions hits; a person approves every new vendor and bank detail | Vendor management tool |
| Invoice capture and coding | Automate | Read invoices, extract fields, suggest GL coding from history and the PO | NetSuite embedded AI; AP automation tool |
| Two- and three-way matching | Automate | Match invoice, PO and receipt within tolerance; route exceptions with a suggested reason | NetSuite |
| Vendor inquiries | Assist | Answer "where's my payment?" questions from ERP data; a person sends the reply | Claude Enterprise |
| Payment runs | Human-led | AI flags duplicate invoices, changed bank details and unusual amounts before the run; a person approves the run | NetSuite; anomaly checks |
| Spend analytics | Assist | Classify spend, spot savings and off-contract purchases | Snowflake Cortex |

**Controls and guardrails:** vendor bank detail changes always need call-back verification by a person; coding above $10,000 or with low confidence goes to an AP reviewer; no AI involvement in payment approval.

**KPIs:** touchless invoice rate; cost per invoice; invoice cycle time; duplicate payments prevented; PO compliance rate.

**Wave and dependencies:** Wave 1 for invoice capture, coding and matching. Wave 2 for requisitions and spend analytics.

### 3.3 Revenue recognition

**Scope:** accounting for customer contracts under ASC 606: performance obligations, standalone selling prices, revenue schedules and contract modifications.

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Contract review | Assist | Extract key terms (performance obligations, non-standard terms, termination rights, discounts) into a review checklist | Claude Enterprise |
| Performance obligations and allocation | Human-led | AI summarizes similar past contracts and the policy for the revenue accountant | Claude Enterprise |
| Revenue schedules | Automate | Schedules generated in the ERP from approved contract data | NetSuite revenue management |
| Contract modifications | Assist | Flag amendments that may be modifications and draft the analysis for review | Claude Enterprise |
| Deferred revenue roll-forward | Assist | Reconcile billings, revenue and deferred revenue; explain movements | Snowflake; BlackLine |

**Controls and guardrails:** every judgment on performance obligations, allocation and modifications stays with the revenue accountant and the Controller. Extracted terms are checked against the contract before use. Tier 1 under the charter.

**KPIs:** contracts reviewed per accountant per week; time to book a non-standard contract; deferred revenue reconciliation time.

**Wave and dependencies:** Wave 2 for contract extraction. Needs a contract repository and a standard review checklist.

### 3.4 GL and balance sheet reconciliations

**Scope:** monthly reconciliation of balance sheet accounts to subledgers, schedules and supporting evidence.

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Gather support | Automate | Pull subledger balances, schedules and statements into the reconciliation | BlackLine; NetSuite |
| Prepare the reconciliation | Assist | Draft the reconciliation, identify reconciling items and suggest explanations | BlackLine AI; Claude Enterprise |
| Low-risk account certification | Automate | Auto-certify low-risk accounts with zero or small balances under rules approved by the Controller | BlackLine |
| Investigate reconciling items | Assist | Trace items to transactions and draft the explanation | Claude Enterprise |
| Review and approve | Human-led | The reviewer approves; AI highlights changes from last month and aged items | BlackLine |

**Controls and guardrails:** auto-certification rules are an existing BlackLine feature, approved by the Controller and tested by Internal Audit. Preparers certify every AI-prepared reconciliation. See the [account reconciliation runbook](../05-runbooks/account-reconciliation/account-reconciliation-runbook.md).

**KPIs:** hours per reconciliation; share auto-certified; aged reconciling items; reconciliations completed by business day 4.

**Wave and dependencies:** Wave 1.

### 3.5 Bank and cash reconciliations

**Scope:** daily and monthly matching of bank activity to the GL across all bank accounts and entities.

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Load bank data | Automate | Daily bank feeds into the reconciliation tool | BlackLine; bank connections |
| Match transactions | Automate | Rules-based matching plus AI suggestions for one-to-many, partial and FX matches | BlackLine AI; NetSuite AI bank matching |
| Explain unmatched items | Assist | Suggest the likely cause (timing, fee, error) and the entry needed | Claude Enterprise |
| Propose entries for bank fees and interest | Assist | Draft the entry for a person to post | NetSuite |
| Certify | Human-led | The preparer certifies; the reviewer approves | BlackLine |

**Controls and guardrails:** every AI-proposed match is reviewed before certification; any false match above $50,000 is a Sev 2 incident; seeded test exceptions each quarter. This is the reference Tier 1 use case.

**KPIs:** match rate; precision of matches; hours per bank reconciliation; unreconciled cash older than 30 days.

**Wave and dependencies:** Wave 1, first use case live.

### 3.6 Journal entries and accruals

**Scope:** manual and recurring journal entries, accruals, prepaid amortization and reclassifications.

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Recurring entries | Automate | Recurring and allocation entries scheduled in the ERP | NetSuite |
| Accrual estimates | Assist | Estimate accruals from open POs, receipts, contracts and history; the preparer adjusts and books | Snowflake; NetSuite |
| Entry preparation and support | Assist | Draft the entry, attach support and write the description | Claude Enterprise |
| Entry review | Assist | Score 100% of entries for anomalies (unusual accounts, users, timing, amounts) to focus the reviewer | Snowflake Cortex; Claude Enterprise |
| Approval and posting | Human-led | Existing approval limits and segregation of duties | NetSuite |

**Controls and guardrails:** the AI anomaly review is a detective aid; the existing journal entry approval control does not change. Accrual estimates beyond a set variance from history need Controller review.

**KPIs:** share of entries reviewed by anomaly detection; accrual true-up variance; manual entries per close.

**Wave and dependencies:** Wave 1 for anomaly review; Wave 2 for accrual estimates.

### 3.7 Intercompany

**Scope:** intercompany transactions, matching, settlement and eliminations across 14 entities.

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Transaction recording | Automate | Paired entries created from intercompany agreements and charges | NetSuite |
| Matching | Automate | Match counterpart entries across entities, including FX differences | BlackLine |
| Mismatch triage | Assist | Explain mismatches (timing, FX, missing entry) and draft the fix | Claude Enterprise |
| Eliminations | Automate | Elimination entries in consolidation | NetSuite |
| Transfer pricing documentation | Assist | Gather data and draft documentation for tax review | Claude Enterprise |

**Controls and guardrails:** mismatch corrections go through normal journal entry approval; eliminations are reviewed in the consolidation review.

**KPIs:** intercompany mismatches at business day 2; time to resolve mismatches; unsettled balances older than 60 days.

**Wave and dependencies:** Wave 1, alongside bank reconciliations.

### 3.8 Month-end close management

**Scope:** planning, tracking and reviewing the close calendar across Accounting.

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Close calendar and task tracking | Automate | Task status, dependencies and late-task alerts | BlackLine; NetSuite Intelligent Close Manager |
| Close risk monitoring | Assist | Predict which tasks will run late and why; suggest where to move resources | NetSuite Intelligent Close Manager |
| Flux analysis and commentary | Assist | Flag accounts over threshold and draft explanations for owners to edit | Flux agent (see [runbook](../05-runbooks/flux-commentary/flux-commentary-runbook.md)) |
| Close status reporting | Assist | Draft the daily close status note for the Controller | Claude Enterprise |
| Close retrospective | Assist | Summarize delays and root causes after each close | Claude Enterprise |

**Controls and guardrails:** commentary is signed off by account owners; the Controller reviews material accounts.

**KPIs:** business days to close; tasks completed late; flux hours per cycle; edit rate on commentary.

**Wave and dependencies:** Wave 1.

### 3.9 Consolidation and financial statements, including the cash flow statement

**Scope:** consolidation, the balance sheet, income statement, cash flow statement, equity roll-forward and supporting schedules.

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Consolidation and FX translation | Automate | Consolidation and translation in the ERP | NetSuite |
| Balance sheet and income statement | Automate | Statements generated from the mapped trial balance | NetSuite; reporting tool |
| Cash flow statement build | Automate | Indirect-method statement built from mapped balance sheet movements | Excel or reporting tool from Snowflake data |
| Cash flow classification checks | Assist | Flag new accounts without a cash flow mapping, unusual non-cash items, and movements whose classification looks wrong (for example, capex accrued but unpaid, lease additions, FX effects) | Claude Enterprise; Snowflake |
| Tie-outs and cross-checks | Automate | Check that cash flow totals tie to the change in cash, and that schedules tie to the statements | Excel; Snowflake |
| Flux and variance explanations | Assist | Draft explanations of period-over-period changes for the statement review | Claude Enterprise |
| Statement review and sign-off | Human-led | Controller and CAO review and approve | — |

**Controls and guardrails:** the cash flow mapping is maintained by the Financial Reporting team and changes go through review. AI checks are detective aids; the Financial Reporting manager reviews every flag.

**KPIs:** time to produce statements after close; tie-out exceptions; review comments per statement.

**Wave and dependencies:** Wave 2. Needs a documented account-to-cash-flow mapping and the trial balance in Snowflake.

### 3.10 Fixed assets and leases

**Scope:** capitalization, depreciation, disposals, impairment indicators and lease accounting under ASC 842.

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Capitalization review | Assist | Flag expenses that may be capital and capital items below threshold, using invoice descriptions | Claude Enterprise; NetSuite |
| Asset additions | Automate | Create asset records from approved capital invoices | NetSuite fixed assets |
| Depreciation | Automate | Depreciation runs in the ERP | NetSuite |
| Lease data extraction | Assist | Extract term, payments, options and escalations from lease agreements for the lease accountant | Claude Enterprise |
| Lease accounting | Automate | Schedules and entries from approved lease data | Lease accounting tool |
| Impairment indicators | Human-led | AI gathers indicators (idle assets, closed sites) for the Controller's assessment | Claude Enterprise |

**Controls and guardrails:** extracted lease terms are checked against the agreement; capitalization decisions follow policy and are made by a person.

**KPIs:** time to set up a new lease; capitalization errors found in review; fixed asset reconciliation time.

**Wave and dependencies:** Wave 2.

### 3.11 Payroll accounting and expense management

**Scope:** payroll journal entries and reconciliations, and employee travel and expense (T&E).

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Payroll journal entries | Automate | Entries generated from the payroll system through the integration | Payroll system; NetSuite |
| Payroll reconciliation | Assist | Reconcile payroll registers to the GL and explain differences | BlackLine; Claude Enterprise |
| Expense report audit | Automate | Check receipts against policy, flag duplicates and out-of-policy items | Expense management tool |
| Expense exceptions | Human-led | A person reviews flagged reports and decides | Expense management tool |
| Commissions and bonus accruals | Assist | Estimate accruals from plan data; the Controller approves | Snowflake; Excel |

**Controls and guardrails:** payroll data is Restricted and is processed only in approved workflows by authorized users. No AI access to individual pay data outside the payroll and accounting systems.

**KPIs:** expense reports audited (target 100%); out-of-policy spend found; payroll reconciliation time.

**Wave and dependencies:** Wave 2.

### 3.12 Tax

**Scope:** income tax provision, indirect taxes (sales tax and VAT) and tax compliance support.

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Provision data gathering | Assist | Pull trial balance data, book-tax differences and prior-year support into the provision workbook | Snowflake; Excel |
| Indirect tax review | Assist | Flag invoices with unexpected tax treatment and nexus exposure from sales data | Tax engine; Snowflake |
| Tax research | Assist | Summarize rules and prior positions for the tax team, with sources | Claude Enterprise |
| Provision calculations and positions | Human-led | Tax team and external advisers | — |

**Controls and guardrails:** tax positions and provision judgments stay with the tax team. Research outputs must cite sources that the tax team checks.

**KPIs:** provision cycle time; indirect tax exceptions resolved before filing.

**Wave and dependencies:** Year 2, after the provision process is documented.

### 3.13 Treasury and cash forecasting

**Scope:** daily cash positioning, the 13-week cash forecast, FX exposure and bank relationship data.

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Daily cash position | Automate | Bank balances consolidated each morning | Bank connections; treasury tool |
| 13-week cash forecast | Assist | Forecast receipts from AR payment behavior and payments from AP and payroll schedules; the treasurer adjusts | Snowflake; Adaptive Planning |
| Forecast variance explanation | Assist | Explain the gap between forecast and actual cash each week | Claude Enterprise |
| FX exposure | Assist | Summarize exposures by currency from AR, AP and intercompany balances | Snowflake |
| Hedging, investment and funding decisions | Human-led | Treasurer and CFO | — |

**Controls and guardrails:** no AI involvement in moving money or executing trades; forecasts are management estimates reviewed by the treasurer.

**KPIs:** 13-week forecast accuracy by week; time to produce the forecast; idle cash.

**Wave and dependencies:** Wave 2. Depends on AR payment-behavior data from O2C.

### 3.14 FP&A planning and forecasting

**Scope:** annual plan, rolling forecasts, headcount planning, scenario analysis and budget versus actual (BvA).

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Actuals load and data validation | Automate | Load actuals and check completeness before the forecast cycle | Adaptive Planning; Snowflake |
| Driver-based baseline forecast | Assist | Produce a statistical baseline for revenue and opex lines; run as a shadow forecast before analysts rely on it | Adaptive Planning; Snowflake |
| Headcount and compensation planning | Assist | Draft headcount plans from the hiring pipeline and attrition trends | Adaptive Planning |
| Scenario analysis | Assist | Answer what-if questions in plain language and build scenarios for analysts to check | Adaptive Planning Agent |
| BvA commentary | Assist | Draft variance explanations from actuals and drivers for budget owners | Adaptive Planning Agent; Claude Enterprise |
| Forecast decisions and sign-off | Human-led | FP&A and budget owners | — |

**Controls and guardrails:** shadow forecasts are compared with analyst forecasts for at least two cycles before use. Forecasts are management estimates, outside ICFR, but they feed guidance, so changes are reviewed before external use.

**KPIs:** forecast error (MAPE) by line; forecast cycle time; time to answer leadership questions.

**Wave and dependencies:** Wave 2. Needs clean history from Wave 1 data work.

### 3.15 Management reporting and analytics

**Scope:** monthly management pack, board materials, KPI dashboards and ad hoc analysis.

| Step | AI role | How AI helps | Tools |
| --- | --- | --- | --- |
| Data refresh and KPI calculation | Automate | Scheduled refresh of governed KPIs | Snowflake; BI tool |
| Pack commentary | Assist | Draft the narrative for each section from the numbers and prior commentary | Claude Enterprise |
| Self-service questions | Assist | Answer business partners' questions from governed data, with the query shown | Snowflake Cortex Analyst; Adaptive Planning Agent |
| Board and investor materials | Human-led | AI drafts are allowed only after figures are final and with MNPI controls | Claude Enterprise (approved workflow) |

**Controls and guardrails:** AI-drafted content is labeled until its owner has reviewed it; board and investor materials use only final figures and follow MNPI rules.

**KPIs:** pack production hours; time to answer ad hoc requests; self-service adoption.

**Wave and dependencies:** Wave 2.

## 4. Sequencing across workflows

| Period | Workflows and steps |
| --- | --- |
| **Wave 1 (months 1 to 6)** | Bank and cash reconciliations; GL reconciliations; intercompany matching; journal entry anomaly review; close monitoring and flux commentary; AP invoice capture, coding and matching; O2C cash application and collections prioritization |
| **Wave 2 (months 7 to 12)** | Accrual estimates; revenue contract extraction; cash flow statement checks; fixed assets and lease extraction; expense audit and payroll reconciliation; 13-week cash forecast; FP&A shadow forecast and BvA commentary; management pack commentary; P2P requisitions and spend analytics |
| **Year 2** | Tax provision support; self-service analytics at scale; moving proven use cases to sampling; reviewing whether any steps can earn limited autonomy under the charter |

**Why this order:** Wave 1 workflows have high volumes, clear right answers and reviewers already in place, so accuracy can be measured and controls are simple to design. Wave 2 depends on data and patterns built in Wave 1: AR payment behavior for the cash forecast, clean actuals for the FP&A forecast, and the evaluation and review patterns for judgment-heavier work. Tax and any form of autonomy wait for a year of evidence.

## 5. Common foundations every workflow needs

- **Governed data:** trial balance, subledgers and operational data in Snowflake with documented lineage and refresh schedules
- **Clean master data:** chart of accounts, vendors, customers and cost centers with owners
- **Documented processes:** current SOX narratives and process maps, since AI cannot follow a process nobody has written down
- **Evaluation sets:** prior-period data with known right answers for each use case
- **Connectors:** secure, read-only access for agents to NetSuite, BlackLine, Adaptive and Snowflake
- **People:** a business owner and trained reviewers for every workflow
