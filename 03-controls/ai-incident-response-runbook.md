# AI Incident Response Runbook

**Northwind Cloud, Inc.** (fictional example company) · Version 1.0 · Owner: Director, Finance Transformation · Approved by: CAO

This runbook tells Finance what to do when an AI tool produces a materially wrong output, behaves unexpectedly, or exposes data. Speed matters most in the first hour: stop reliance first, then investigate.

## 1. What counts as an AI incident

| Severity | Definition | Examples | Response time |
| --- | --- | --- | --- |
| **Sev 1: Critical** | A wrong AI output was relied on for the financial statements, external reporting or a payment; or Restricted data or MNPI went to an unapproved tool or person | A misstated accrual was booked; unreleased results pasted into a consumer chatbot | Contain within 1 hour; CAO informed the same day |
| **Sev 2: High** | A wrong output was caught by review in a Tier 1 process, or an agent acted outside its approved scope | A reviewer catches a false bank match above materiality; an agent writes to a table it should only read | Contain within 4 hours |
| **Sev 3: Moderate** | Accuracy or drift thresholds were breached, or a Tier 2 output was wrong but not relied on | Flux commentary edit rate jumps from 20% to 55% after a model update | Review within 5 business days |
| **Sev 4: Low** | Minor quality issues or a policy question | Formatting errors; a user unsure whether a tool is approved | Next AI Finance Council meeting |

## 2. Roles

| Role | Responsibility |
| --- | --- |
| Reporter (anyone) | Spots the issue, stops using the output, reports it |
| Business owner | Leads containment for the use case; runs the manual fallback |
| Program lead (incident manager) | Coordinates the response, keeps the incident log, convenes the triage group |
| Controller | Assesses accounting impact and correcting entries |
| Information Security | Leads any data exposure response |
| Internal Audit adviser | Advises on control deficiency assessment |
| CAO | Decides deficiency classification and disclosure; informs the Steering Committee, Audit Committee and external auditor where required |

## 3. Response steps

### Step 1: Contain (within the response time)

1. Stop relying on the use case. The business owner switches to the manual fallback in the use case's runbook.
2. If an agent can act on its own, disable its service account or schedule.
3. For data exposure, Information Security revokes access, requests deletion from the recipient or vendor, and preserves logs.
4. Preserve evidence: inputs, outputs, model version, logs, screenshots and reviewer sign-offs. Do not rerun the tool before saving them.

### Step 2: Report (same day)

Log the incident with the program lead: what happened, when, which use case and model version, who found it, what was relied on, and the containment taken. The program lead assigns a severity and notifies the people below.

| Severity | Notify |
| --- | --- |
| Sev 1 | Controller, CAO, CISO (if data), Internal Audit, CFO |
| Sev 2 | Controller, Internal Audit adviser, CAO |
| Sev 3 | AI Finance Council |
| Sev 4 | AI Finance Council (monthly summary) |

### Step 3: Assess impact (within 2 business days for Sev 1 and 2)

- Find every period, entity and account the faulty output touched.
- Quantify any misstatement and book correcting entries through the normal approval process.
- Decide, with Internal Audit, whether a control did not operate or was not designed well enough, and the likely deficiency classification. The CAO makes the final call.

### Step 4: Find the root cause

Classify the cause, because the fix depends on it:

| Cause | Typical fix |
| --- | --- |
| Model error or drift | Pin or roll back the model version; add the case to the evaluation set |
| Prompt or configuration change | Revert through change management; add regression tests |
| Bad input data | Fix the upstream data and add a data-feed check |
| Review failure (automation bias) | Retrain reviewers; add seeded test exceptions; review reviewer workload |
| Scope creep | Restrict access; repeat the ICFR scope assessment |
| Policy breach | Handle under the AI Acceptable Use Policy; retrain |

### Step 5: Fix and resume

The use case resumes only when the AI Finance Council approves the fix and a regression test on the evaluation set passes. Sev 1 incidents also need CAO approval to resume.

### Step 6: Close and learn

Within 10 business days, the program lead writes a short post-incident review: timeline, impact, root cause, fix and lessons. Reviews are blameless and shared with the Council. Each Sev 1 and Sev 2 incident adds at least one case to the use case's evaluation set.

## 4. Incident log template

| Field | Entry |
| --- | --- |
| Incident ID | |
| Date and time found | |
| Reported by | |
| Use case and tier | |
| Tool and model version | |
| Severity | |
| Description | |
| Was the output relied on? Where? | |
| Containment actions and time | |
| Financial impact | |
| Control deficiency assessment | |
| Root cause category | |
| Fix and regression test result | |
| Resumed on (date) and approved by | |
| Post-incident review link | |
