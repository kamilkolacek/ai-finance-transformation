# Gate Checklist: Go/No-Go for AI Use Cases

**Northwind Cloud, Inc.** (fictional example company) · Template version 1.0

Use this checklist at each stage gate in the [use-case playbook](use-case-playbook.md). Every item must be checked, or have an approved exception recorded at the end, before the use case moves on. Tier 3 use cases need only the items marked *(all tiers)*.

**Use case:** ____________________ **Tier:** ______ **Gate:** ______ **Date:** ____________

## Gate A: Define → Build

- [ ] Intake form complete and tier assigned *(all tiers)*
- [ ] Business owner named and committed *(all tiers)*
- [ ] Current process mapped, with volumes and baseline metrics
- [ ] ICFR scope assessment signed (CAO for Tier 1)
- [ ] Success and kill criteria agreed by the owner and the Internal Audit adviser
- [ ] Approach chosen: embedded feature, enterprise LLM or custom build, with the reason
- [ ] Budget and pod confirmed

## Gate B: Build → Shadow run

- [ ] Evaluation set built from prior periods, with edge cases and past errors
- [ ] Thresholds met on the evaluation set; results logged
- [ ] Reproducibility and access tests passed
- [ ] Prompts, skills and configuration version-controlled
- [ ] Information Security review complete *(all tiers)*
- [ ] Vendor due diligence complete, if a vendor is involved
- [ ] Draft runbook written, including the manual fallback

## Gate C: Shadow run → Supervised production

- [ ] Shadow run completed for at least one close (two for Tier 1)
- [ ] Every difference investigated and classified
- [ ] Thresholds met on live data; no kill criteria triggered
- [ ] Review control designed: named reviewer, precision of review, evidence
- [ ] Audit trail confirmed: inputs, outputs, model version, sign-offs captured
- [ ] Reviewers trained on the runbook; training recorded
- [ ] Use case added to the AI inventory register *(all tiers)*
- [ ] External auditor informed (Tier 1)

## Gate D: Supervised production → Scale

- [ ] Two closes at or above thresholds with 100% review
- [ ] Evidence complete and retrievable for each close
- [ ] Value measured against the baseline and reported
- [ ] Monitoring live: accuracy, edit rate, drift alerts
- [ ] Runbook final and published
- [ ] For any move to sampling: three consecutive closes at threshold, Internal Audit agreement, CAO approval (Tier 1)

## Decision

| Decision | Go / Go with conditions / No-go |
| --- | --- |
| Conditions or exceptions | |
| Next review date | |

| Approver | Role | Signature | Date |
| --- | --- | --- | --- |
| | Business owner | | |
| | Program lead | | |
| | Approving body (Council or Steering Committee) | | |
