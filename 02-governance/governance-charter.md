# AI in Finance & Accounting Program: Governance Charter

**Northwind Cloud, Inc.** (fictional example company)

| Document      | Charter detail                                                                                                     |
|-------------------|------------------------------------------------------------------------------------------------------------------------|
| Version           | 1.0 (approved)                                                                                                         |
| Effective date    | February 1, 2027                                                                                                       |
| Charter owner     | Director, Finance Transformation                                                                                       |
| Executive sponsor | Chief Financial Officer                                                                                                |
| Review cycle      | Annually, or after any material change in AI use, regulation or audit guidance                                         |
| Company profile   | B2B SaaS, about \$600M ARR, 14 legal entities, 130-person finance organization, SOX 404 compliant                      |
| Systems in scope  | NetSuite (ERP), BlackLine (close), Workday Adaptive Planning (EPM), Snowflake (data), Claude Enterprise (approved LLM) |

*Illustrative example. Company name, people and figures are fictional and should be replaced before use.*

## 1. Purpose

This charter sets out how Northwind Cloud selects, builds, approves, operates and retires artificial intelligence (AI) in its finance and accounting functions. It establishes who has authority to make decisions, the minimum standards every AI use case must meet, and how the program reports value and risk to executive leadership and the Audit Committee.

The charter exists to capture the efficiency and decision-quality benefits of AI while keeping financial reporting accurate, internal control over financial reporting (ICFR) effective, and company data protected.

## 2. Scope

### 2.1 In scope

- All AI used by the Finance organization: Controllership, Accounting Operations (AP, AR, payroll accounting), FP&A, Tax, Treasury and Investor Relations.
- Embedded AI features in finance systems (for example NetSuite, BlackLine and Adaptive Planning agents), whether licensed or included at no cost.
- Custom agents, prompts, skills and models built by or for Finance, including those built on Claude Enterprise or Snowflake Cortex.
- Third-party vendors and service providers that use AI in processes affecting Northwind's financial records.

### 2.2 Out of scope

- AI used outside Finance, which is governed by the company-wide AI Policy. This charter adds to that policy and does not replace it.
- General-purpose productivity use (drafting emails, summarizing public documents) that does not touch financial records, provided it follows the AI Acceptable Use Policy.

## 3. Guiding principles

1. **A human stands behind every number.** AI may prepare, match, draft and flag. A named person approves every output that affects the financial statements.
2. **Embed, then extend, then build.** Use AI already in licensed systems first, the approved LLM second, and custom builds only where they create clear advantage.
3. **Prove before relying.** No AI output is relied on until it has matched human results in a shadow run against an agreed evaluation set.
4. **Evidence by design.** Inputs, outputs, model versions and reviewer sign-off are captured when the work happens, not reconstructed for the auditor.
5. **Value over activity.** Use cases are funded, continued or stopped on measured results against a baseline.
6. **Redeploy, not reduce.** Capacity released in the first program year is redeployed to analysis, business partnering and controls work.

## 4. Governance structure

Three bodies govern the program. Decisions are made at the lowest level that holds the authority, and escalated only when the matter exceeds that authority.

| Body                      | Chair                        | Members                                                                                                     | Cadence     | Decision rights                                                                                                 |
|-------------------------------|----------------------------------|-----------------------------------------------------------------------------------------------------------------|-----------------|---------------------------------------------------------------------------------------------------------------------|
| AI Finance Steering Committee | CFO                              | CAO, CIO, VP FP&A, VP Accounting Ops; Chief Audit Executive (non-voting observer)                               | Monthly         | Strategy and portfolio; funding tranches; go/no-go at program gates; Tier 1 use-case approval; risk acceptance      |
| AI Finance Council            | Director, Finance Transformation | Controller, FP&A lead, IT enterprise architect, Information Security, Internal Audit adviser, Legal (as needed) | Every two weeks | Tier 2 and 3 approval; evaluation sign-off; AI inventory; standards and templates; escalation to Steering Committee |
| Use-case pods                 | Business owner                   | Builder or forward-deployed engineer, process analyst, control owner                                            | Weekly          | Design, build and testing within an approved scope and budget                                                       |

**Quorum.** The Steering Committee requires the CFO (or delegate) and the CAO. The Council requires the chair, the Controller and Information Security. Decisions are recorded in minutes within two business days.

**Audit Committee.** The CFO and CAO brief the Audit Committee each quarter on the AI inventory, the financial statement areas that rely on AI, test results and open issues.

## 5. Roles and responsibilities

R = responsible, A = accountable, C = consulted, I = informed.

| Activity                           | CFO | CAO | Program lead | Business owner | IT / Security | Internal Audit | Ext. auditor |
|----------------------------------------|---------|---------|------------------|--------------------|-------------------|--------------------|------------------|
| Approve program strategy and funding   | A       | C       | R                | I                  | C                 | I                  | I                |
| Approve a Tier 1 use case              | A       | R       | R                | C                  | C                 | C                  | I                |
| Approve a Tier 2 or 3 use case         | I       | C       | A                | R                  | C                 | C                  | –                |
| ICFR scope determination               | I       | A       | C                | R                  | I                 | C                  | C                |
| Evaluation set and go/no-go thresholds | I       | C       | A                | R                  | C                 | C                  | –                |
| Vendor and model security review       | I       | I       | C                | C                  | A/R               | I                  | –                |
| Operate and review AI outputs          | I       | I       | C                | A/R                | I                 | –                  | –                |
| Independent testing of AI controls     | I       | I       | C                | C                  | C                 | A/R                | C                |
| Maintain the AI inventory              | I       | I       | A/R              | C                  | C                 | I                  | I                |

## 6. Risk tiering

Every use case is assigned a tier at intake. The tier sets the approving body and the depth of testing and evidence required.

| Tier         | Definition                                                                                              | Examples                                                                                | Approval and evidence                                                                             |
|------------------|-------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------|
| Tier 1: High     | Generates, transforms or classifies data that feeds the financial statements, or supports a SOX key control | Reconciliation matching, accrual estimates, journal entry anomaly review, revenue schedules | Steering Committee; full evaluation, two-close shadow run, Internal Audit review, auditor walkthrough |
| Tier 2: Moderate | Informs management decisions or external communication but does not feed the ledger                         | BvA commentary, forecast models, board pack drafts, cash forecast                           | AI Finance Council; evaluation set, one-close shadow run, owner sign-off                              |
| Tier 3: Low      | Productivity or knowledge use with no effect on records or reported numbers                                 | Policy Q&A assistant, memo drafting, Excel formula help                                     | AI Finance Council (may be delegated to the program lead); acceptable use attestation                 |

A use case is Tier 1 if the answer to either question is yes: (1) does the tool generate, transform or classify data that feeds the financial statements, and (2) could an error in its output cause a misstatement that no human review would catch? Human review alone does not lower the tier.

## 7. Use-case lifecycle and approval gates

| Stage                 | Required before exit                                                                  | Approver                                  |
|---------------------------|-------------------------------------------------------------------------------------------|-----------------------------------------------|
| 1\. Intake                | One-page proposal: problem, baseline metric, data used, proposed tier, business owner     | Program lead                                  |
| 2\. Define                | Process and control map; ICFR scope decision; success and kill criteria                   | Council (Tier 1 also CAO)                     |
| 3\. Build and evaluate    | Evaluation set from prior periods; results against thresholds; security review            | Council                                       |
| 4\. Shadow run            | AI runs in parallel with no reliance; variance analysis versus human results              | Business owner and Internal Audit adviser     |
| 5\. Supervised production | 100% human review with logged sign-off for at least two periods                           | Tier 1: Steering Committee. Tier 2/3: Council |
| 6\. Scale and monitor     | Thresholds sustained for three periods before any move to sampling; drift monitoring live | CAO (Tier 1), Council (Tier 2/3)              |
| 7\. Retire                | Replacement or shutdown plan; evidence retained per record retention policy               | Council                                       |

## 8. Minimum control standards

Every Tier 1 and Tier 2 use case must meet these standards. Exceptions require written risk acceptance by the Steering Committee.

- **Named reviewer.** Each output has a named reviewer whose precision of review is documented and evidenced in the system.
- **Audit trail.** Inputs, outputs, model and prompt versions and reviewer sign-off are captured at run time and kept for seven years.
- **Change management.** Changes to prompts, models, skills or configurations follow the IT general controls change process, including regression testing against the evaluation set.
- **Least privilege.** Agents run on dedicated service accounts with read-only access by default. No agent may post journal entries, release payments or change master data during the first program year.
- **Monitoring.** Accuracy, edit rate and drift are reported monthly. Breach of a threshold triggers review within five business days.
- **Reviewer vigilance.** Known test exceptions are seeded into review queues each quarter to detect automation bias.
- **Vendor assurance.** A SOC 1 Type II report covering AI features is obtained for Tier 1 vendors, including carve-outs for underlying model providers and compensating controls.

## 9. Data and security standards

- Only approved tools may process Confidential or Restricted finance data. Claude Enterprise and the embedded AI in NetSuite, BlackLine and Adaptive Planning are approved as of the effective date.
- Vendor contracts must prohibit training on Northwind data and specify data residency, retention and deletion.
- Material non-public information (MNPI) may be processed only in tools approved for it, by users on the insider list for that period.
- Personal data from payroll and HR follows the Privacy Policy and is masked unless the use case requires it.
- Use of unapproved AI tools with company financial data is a policy violation and is reported to Information Security.

## 10. Escalation and incident management

An AI incident is any AI output that was, or could have been, relied on and was materially wrong, or any data exposure through an AI tool.

1. The business owner suspends reliance on the use case immediately and reverts to the manual process.
2. The owner notifies the program lead and the Controller within one business day.
3. The Council assesses root cause, financial statement impact and whether a control deficiency exists, with Internal Audit.
4. The CAO determines deficiency classification and any disclosure, and informs the Steering Committee and, where required, the Audit Committee and external auditor.
5. The use case resumes only after the Council approves the fix and a regression test passes.

## 11. Funding and value tracking

Funding is released in three tranches at Steering Committee gates: tranche 1 at approval of this charter (diagnostic, core team and pilots), tranche 2 at Gate 1 (Day 90), and tranche 3 at Gate 2 (Month 6). Each use case reports value against its Day-30 baseline: hours released, cycle time, quality measures and adoption. A use case that misses its thresholds for two consecutive review periods is redesigned or stopped.

## 12. Review and amendment

The charter owner reviews this charter annually. Amendments that change decision rights, risk tiers or minimum control standards require Steering Committee approval and the signatures below. Editorial changes may be approved by the AI Finance Council and recorded in the version history.

## 13. Approval

By signing, the undersigned approve this charter and agree to act within the authorities it sets out.

| Role                                 | Name | Signature | Date |
|------------------------------------------|----------|---------------|----------|
| Chief Financial Officer (Sponsor)        | \[Name\] |               |          |
| Chief Accounting Officer                 | \[Name\] |               |          |
| Chief Information Officer                | \[Name\] |               |          |
| Chief Information Security Officer       | \[Name\] |               |          |
| Chief Audit Executive (acknowledged)     | \[Name\] |               |          |
| Director, Finance Transformation (Owner) | \[Name\] |               |          |

*The Chief Audit Executive acknowledges the charter to preserve Internal Audit's independence; acknowledgment is not approval of management's controls.*
