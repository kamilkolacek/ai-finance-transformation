# ICFR Scope Assessment for AI Use Cases

**Northwind Cloud, Inc.** (fictional example company) · Template version 1.0 · Owner: Controller · Reviewed by: Internal Audit

Complete this assessment for every AI use case at the Define stage, before any build begins. It decides whether the use case falls within the scope of internal control over financial reporting (ICFR), its risk tier, and the controls and evidence it needs. The CAO approves the conclusion for Tier 1 use cases.

## Part A: Use-case details

| Field | Response |
| --- | --- |
| Use-case name | |
| Business owner | |
| Process and sub-process (per SOX narrative) | |
| Tool and model (vendor, product, model version) | |
| Data inputs and their source systems | |
| Outputs and where they go | |
| Financial statement line items affected | |
| Related SOX key controls (control IDs) | |

## Part B: Scope questions

Answer each question yes or no, with a short explanation. A "yes" to question 1 or 2 puts the use case within ICFR scope. Human review alone does not take a use case out of scope.

| # | Question | Yes / No | Explanation |
| --- | --- | --- | --- |
| 1 | Does the tool generate, transform or classify data that feeds the general ledger, a subledger or the financial statements? | | |
| 2 | Could an error in the output cause a misstatement that the existing review would not reliably catch? | | |
| 3 | Is the output used as evidence for, or as part of, a SOX key control? | | |
| 4 | Does the tool change or replace an existing control activity, or the information a control relies on? | | |
| 5 | Does the output feed an estimate, a disclosure or a judgment (for example accruals, reserves, revenue schedules)? | | |
| 6 | Does a third party operate the AI for us, so that their controls matter to ours? | | |
| 7 | Could the tool act on its own (post, pay, approve or change data) without a person approving each action? | | |

## Part C: AI-specific risk assessment

Rate each risk high, medium or low for this use case, and name the control that addresses it.

| Risk | Description | Rating | Mitigating control |
| --- | --- | --- | --- |
| Inaccurate output | The model produces a wrong figure, match or explanation, including fabricated content | | |
| Multi-step agent error | An error early in an agent's workflow carries through later steps | | |
| Model drift or version change | Output quality changes when the vendor updates the model | | |
| Upstream data quality | Incomplete or wrong input data leads to wrong output | | |
| Automation bias | Reviewers approve output without real review | | |
| Non-reproducibility | The same input gives a different output on a second run, weakening the audit trail | | |
| Access and segregation of duties | The agent's permissions break segregation of duties or exceed what it needs | | |
| Vendor and service organization | A provider's controls, or a carve-out for its model provider, leave a gap | | |

## Part D: Conclusion

| Field | Response |
| --- | --- |
| ICFR in scope? | Yes / No |
| Risk tier | Tier 1 / Tier 2 / Tier 3 |
| New or changed controls required | |
| Evidence to be retained | |
| Testing approach (shadow run length, review coverage, Internal Audit involvement) | |
| Notify external auditor? | Yes / No, and when |

## Part E: Sign-off

| Role | Name | Signature | Date |
| --- | --- | --- | --- |
| Business owner (preparer) | | | |
| Controller | | | |
| Internal Audit adviser (consulted) | | | |
| CAO (Tier 1 only) | | | |

## Guidance for completing this form

- **When in doubt, scope in.** It is easier to take a use case out of scope after a period of evidence than to add controls after an audit finding.
- **Productivity aids can be out of scope.** A tool that only helps an employee alongside existing workflows, where the existing system and controls remain the sole basis for financial reporting, may be documented as out of scope. Record why.
- **Reassess on change.** Repeat this assessment when the tool, model, data inputs or use of the output change materially.
- **Reference guidance.** COSO, *Achieving Effective Internal Control Over Generative AI* (February 2026); SEC Office of the Chief Accountant statement on AI in financial reporting (December 3, 2026).
