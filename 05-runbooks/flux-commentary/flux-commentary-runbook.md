# Runbook: Flux Commentary Drafting

**Northwind Cloud, Inc.** (fictional example company) · Version 1.0 · Use-case tier: 2 · Business owner: Controller · Runbook owner: Accounting Manager, Close · Agent owner: Finance AI builder

This runbook is how the team operates the flux commentary agent each month. The agent drafts explanations for balance sheet and P&L fluctuations above threshold. Account owners review, edit and sign off on every comment. The agent never changes the ledger.

## 1. What the agent does

| Item | Detail |
| --- | --- |
| Purpose | Draft first-pass explanations for accounts whose month-over-month or budget variance exceeds threshold |
| Thresholds | Balance sheet: change of $250,000 or more and 10% or more. P&L: variance to prior month or budget of $100,000 or more and 10% or more |
| Inputs | Trial balance by entity (NetSuite, via Snowflake); GL detail for flagged accounts; prior-month approved commentary; budget and forecast (Adaptive Planning); close checklist notes (BlackLine) |
| Output | A draft comment per flagged account in BlackLine, with the top transactions or drivers, amounts and a confidence label |
| Model and tools | Claude Enterprise via the flux agent (version pinned in `06-agents/flux-commentary/config.yaml`) reading Snowflake through a read-only service account |
| Not allowed | Writing to NetSuite, changing thresholds, approving commentary, using data outside the close period |

## 2. Schedule

| When | Step | Who |
| --- | --- | --- |
| Business day 3, 6:00 PT | Agent runs automatically after the preliminary trial balance lock | Scheduler |
| Business day 3, by 10:00 PT | Run check: confirm the run completed and flagged-account counts look normal | Runbook owner |
| Business days 3 and 4 | Account owners review, edit and sign off on each draft | Account owners |
| Business day 4, 17:00 PT | All flagged accounts signed off | Account owners |
| Business day 5 | Controller reviews commentary for material accounts | Controller |
| Business day 6 | Monthly metrics logged (edit rate, accounts reviewed, time spent) | Runbook owner |

If the trial balance is reopened after the run, the runbook owner reruns the agent for the affected entities only.

## 3. Run check (runbook owner)

1. Open the run log in BlackLine under *Close tasks → Flux agent run*.
2. Confirm the status is *Complete* and the run timestamp is after the trial balance lock.
3. Compare the number of flagged accounts with the last three months. A change of more than 30% needs a quick look: a threshold or data issue is more likely than a real business change.
4. Confirm every flagged account has a draft or an explicit "unable to explain" note.
5. Post "Flux drafts ready" in the #close channel.

## 4. Reviewing a draft (account owner)

Each draft is a starting point, not an answer. For every flagged account:

1. **Check the numbers.** Confirm the variance amount matches the trial balance and that the cited transactions exist and add up to the stated amount.
2. **Check the driver.** Ask whether the explanation is the real business reason, not just a restatement of the transactions. "Increase due to invoices from Vendor X" is a description. "Increase due to the annual security audit billed in March" is an explanation.
3. **Check what's missing.** Look for drivers the agent could not see, such as a manual reclassification, a contract change or a business event.
4. **Edit and sign off.** Edit the text as needed, set the edit level (none, minor, major, rewritten) and sign off in BlackLine. Sign-off means you stand behind the explanation.

**Treat these as red flags:**

- A confidence label of *Low*
- Transactions cited that you do not recognize
- An explanation that does not add up to at least 80% of the variance
- The same wording as last month for an account with a different driver

## 5. Exceptions

| Situation | Action |
| --- | --- |
| Agent run failed or did not start | Runbook owner reruns once. If it fails again, switch to the manual fallback and notify the agent owner |
| Draft is wrong in direction or driver | Rewrite the comment, set the edit level to *rewritten* and add a note. Two or more in a month triggers a review by the agent owner |
| Account owner disagrees with a threshold | Raise it with the Controller; agents never change thresholds |
| Data looks incomplete (missing entity, zero balances) | Stop review, tell the runbook owner, and check the Snowflake load |
| Suspected sensitive data in output (payroll detail, personal data) | Do not forward. Report to the runbook owner the same day under the incident runbook |

## 6. Manual fallback

If the agent is unavailable, suspended or unreliable, account owners write commentary manually using the flux template in BlackLine. This was the standard process before the agent, so it adds about one day of effort to the close. The runbook owner decides on the fallback and records it in the run log.

## 7. Evidence retained

| Evidence | Where | Retention |
| --- | --- | --- |
| Input snapshot (trial balance and GL detail used) | Snowflake, `close_ai.flux_inputs` | 7 years |
| Agent output (draft text, cited transactions, confidence) | BlackLine task attachment and Snowflake | 7 years |
| Model and prompt version | Run log | 7 years |
| Final commentary, editor, edit level, sign-off | BlackLine | 7 years |

## 8. Monitoring and thresholds

| Metric | Target | Review trigger |
| --- | --- | --- |
| Share of drafts with minor or no edits | 70% or more | Below 60% for one month |
| Drafts rewritten | 10% or less | Above 20% for one month |
| Direction or driver errors | 0 | Two or more in a month |
| Account owner time per flagged account | 50% below the pre-agent baseline | Less than 25% below baseline |

The runbook owner reports these to the AI Finance Council monthly. Any trigger leads to a review by the agent owner within five business days.

## 9. Changes

Changes to the prompt, model, thresholds or data sources follow change management: a ticket, a regression run on the evaluation set in `06-agents/flux-commentary/eval/`, and approval by the business owner before release. Never change more than one of these in the same release.

## 10. Contacts

| Role | Contact |
| --- | --- |
| Runbook owner | Accounting Manager, Close |
| Agent owner (technical) | Finance AI builder |
| Business owner | Controller |
| Incidents | Program lead, under the [AI incident response runbook](../../03-controls/ai-incident-response-runbook.md) |
