# Audit Committee Briefing: AI in Finance and Accounting

**Northwind Cloud, Inc.** (fictional example company) · Q2 FY2027 briefing · Presented by: CFO and CAO · Prepared by: Director, Finance Transformation

## 1. Summary

Finance began a 12-month AI program in February 2027, governed by a charter signed by the CFO, CAO, CIO and CISO. Three AI use cases now support the close, all with a human reviewing every output, and none posts entries or releases payments. There have been no AI incidents affecting the financial statements. Management asks the Committee to note the program and the AI inventory, and to agree the oversight approach in Section 6.

## 2. Why this matters to the Committee

- Management remains fully responsible for the financial statements and for effective ICFR when AI is used. Using a vendor's AI does not shift that responsibility.
- The SEC Office of the Chief Accountant set out its expectations for AI in financial reporting in December 2026, and COSO published guidance on internal control over generative AI in February 2026. Both expect audit committees to understand where AI is used and how it is controlled.
- Our external auditor will consider AI-related controls in its FY2027 ICFR audit.

## 3. AI inventory: where AI touches financial reporting

| Use case | Process | Tier | ICFR in scope | Stage | Human review |
| --- | --- | --- | --- | --- | --- |
| Bank and intercompany matching | Cash and intercompany reconciliations | 1 | Yes | Supervised production | 100% of matches reviewed by preparer; reconciliation certified as before |
| Journal entry anomaly review | Journal entry review | 1 | Yes, as a detective aid | Supervised production | Flags reviewed by the Assistant Controller; existing JE approval control unchanged |
| Flux commentary drafts | Balance sheet and P&L flux review | 2 | No (owner writes final commentary) | Supervised production | Account owner edits and signs off on every comment |
| AP invoice capture and coding | Procure to pay | 1 | Yes | Shadow run | Not yet relied on |
| Finance knowledge assistant | Policy and research | 3 | No | Live | Productivity use only |

## 4. How AI controls work

1. **Scope test.** Each use case receives a documented ICFR scope assessment, approved by the CAO for Tier 1.
2. **Prove before relying.** Each use case runs alongside the manual process for at least one close and must meet agreed accuracy thresholds before use.
3. **Human in the lead.** A named reviewer approves every Tier 1 output, and the approval is logged against the output.
4. **Audit trail.** Inputs, outputs, model versions and approvals are captured at run time and kept for seven years.
5. **Change control.** Model and prompt changes follow IT general controls change management, with regression testing.
6. **Vendor assurance.** SOC 1 Type II reports are reviewed for AI coverage and carve-outs of model providers.
7. **Independent testing.** Internal Audit will test AI controls in Q3 as part of its SOX plan.

## 5. Results to date (against the January 2027 baseline)

| Measure | Baseline | Current | Target (Month 12) |
| --- | --- | --- | --- |
| Business days to close | 8 | 7 | 5 to 6 |
| Hours per reconciliation (in-scope accounts) | 3.0 | 2.0 | 1.5 |
| Journal entries reviewed by anomaly detection | Sample of 60 per quarter | 100% | 100% |
| AI incidents affecting financial statements | n/a | 0 | 0 |
| Post-close adjustments | 14 per quarter | 12 per quarter | 11 per quarter |

*Figures are illustrative.*

## 6. Proposed oversight approach

Management proposes that the Committee:

1. Receives this briefing each quarter, with the updated AI inventory and any Sev 1 or Sev 2 incidents.
2. Reviews Internal Audit's testing of AI controls when it is reported in Q3.
3. Hears the external auditor's view of AI-related controls during year-end planning.
4. Is told before any AI use case is allowed to post entries, release payments or draft external disclosures.

## 7. Questions the Committee may wish to ask

- Which financial statement areas rely on AI today, and how would we know if the AI were wrong?
- Can accounting staff and internal auditors challenge and override AI outputs, and do they?
- What happens when a vendor changes its model?
- How do we know reviewers are not simply approving AI output?
- What would cause management to stop a use case?
