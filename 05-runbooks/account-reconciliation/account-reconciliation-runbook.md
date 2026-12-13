# Runbook: AI-Assisted Account Reconciliation and Transaction Matching

**Northwind Cloud, Inc.** (fictional example company) · Version 1.0 · Use-case tier: 1 (ICFR in scope) · Business owner: Controller · Runbook owner: Senior Manager, General Accounting · Related SOX controls: R2R-04 (cash reconciliation), R2R-07 (intercompany reconciliation)

This runbook is how the team operates AI-assisted matching for bank and intercompany reconciliations. The AI proposes matches; preparers review every match and certify the reconciliation as before. The SOX control remains the preparer's certification and the reviewer's approval. The AI supports the preparer and does not replace either step.

## 1. Scope

| Item | Detail |
| --- | --- |
| Accounts in scope | 38 bank accounts across 14 entities; 22 intercompany account pairs |
| What the AI does | Proposes one-to-one, one-to-many and many-to-many matches with a reason and a confidence score; flags unmatched items |
| What people do | Preparers review and accept or reject every proposed match, investigate unmatched items, and certify. Reviewers approve as before |
| Tools | BlackLine transaction matching with AI suggestions; bank feeds; NetSuite GL via the standard connector |
| Not allowed | Auto-certifying reconciliations; posting adjusting entries; changing matching rules without change management |

## 2. Schedule

| When | Step | Who |
| --- | --- | --- |
| Daily, 5:00 PT | Bank feeds load; AI matching runs on new lines | Scheduler |
| Daily | Preparers clear proposed matches for their accounts | Preparers |
| Business day 2 | Intercompany matching run after the intercompany cut-off | Scheduler |
| Business days 2 and 3 | Preparers finish reviewing matches, investigate unmatched items, propose adjusting entries through NetSuite | Preparers |
| Business day 4 | Reconciliations certified | Preparers |
| Business day 5 | Reviewer approval | Reviewers |
| Business day 6 | Monthly metrics logged | Runbook owner |

## 3. Preparer procedure

1. **Open the match queue** for your accounts in BlackLine. Proposed matches are grouped by confidence: High, Medium and Low.
2. **Review every proposed match,** including High confidence. Confirm amount, date, counterparty and reference. For one-to-many and many-to-many matches, confirm the totals agree.
3. **Accept or reject** each match. Add a reason when you reject.
4. **Investigate every unmatched item.** Classify it as a timing difference, error, missing entry or other, and document the resolution.
5. **Propose adjusting entries** in NetSuite through the normal journal entry process. The AI never posts entries.
6. **Certify** the reconciliation once all items are matched or explained. Certification means you have reviewed every match, not only the exceptions.

**Extra care is needed for:**

- Matches with FX differences or partial amounts
- Any single match above $50,000
- Matches spanning month-end (possible cut-off issues)
- Matches the AI explains with a generic reason ("amount match only")

## 4. Reviewer procedure

The reviewer's approval is unchanged by the AI. In addition, the reviewer:

1. Samples five accepted AI matches per reconciliation and re-performs them.
2. Checks the rejection log for patterns, such as the AI repeatedly proposing the same wrong match.
3. Confirms the preparer's certification note states that all proposed matches were reviewed.

## 5. Exceptions

| Situation | Action |
| --- | --- |
| Matching run failed | Runbook owner reruns once; if it fails again, use rules-based matching only and notify the agent owner |
| A wrong match is found after certification | Reopen the reconciliation, correct it, and report a Sev 2 incident under the incident runbook |
| A false match above $50,000 is found at any point | Report as Sev 2 the same day; the runbook owner pauses AI suggestions for the affected account |
| Rejection rate for an account exceeds 10% in a month | Agent owner reviews the matching configuration for that account |
| New bank account or intercompany pair | Run in shadow mode for one close before AI suggestions are used |

## 6. Manual fallback

If AI suggestions are paused, matching falls back to the existing BlackLine rules-based matching plus manual matching. This adds about 1.5 days of preparer effort to the close. The runbook owner decides on the fallback and records it in the run log.

## 7. Evidence retained

| Evidence | Where | Retention |
| --- | --- | --- |
| Proposed match, reason and confidence | BlackLine match history | 7 years |
| Accept or reject decision, user and timestamp | BlackLine audit trail | 7 years |
| Model and configuration version | Run log | 7 years |
| Certified reconciliation and reviewer approval | BlackLine | 7 years |
| Reviewer re-performance sample | BlackLine reviewer notes | 7 years |

## 8. Monitoring and thresholds

| Metric | Threshold | Action if breached |
| --- | --- | --- |
| Precision of accepted matches (from reviewer re-performance) | 99% or more | Agent owner review within 5 business days |
| AI match rate | 85% or more | Configuration review |
| Preparer rejection rate | 5% or less | Configuration review |
| False matches above $50,000 | 0 | Sev 2 incident |
| Seeded test exceptions caught by preparers (quarterly) | 100% | Reviewer retraining; Internal Audit informed |
| Hours per reconciliation | 30% or more below baseline | Value review |

## 9. Changes

Changes to matching rules, AI configuration or the underlying model follow IT general controls change management: a ticket, a regression run on the evaluation set, business owner approval, and notice to Internal Audit for changes to Tier 1 controls.

## 10. Contacts

| Role | Contact |
| --- | --- |
| Runbook owner | Senior Manager, General Accounting |
| Agent owner (technical) | BlackLine administrator and Finance AI builder |
| Business owner | Controller |
| Control owner | Assistant Controller |
| Incidents | Program lead, under the [AI incident response runbook](../../03-controls/ai-incident-response-runbook.md) |
