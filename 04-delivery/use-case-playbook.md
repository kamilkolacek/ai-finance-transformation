# AI Use-Case Delivery Playbook

**Northwind Cloud, Inc.** (fictional example company) · Version 1.0 · Owner: Director, Finance Transformation

This playbook is the method every AI use case in Finance follows, from idea to production and eventual retirement. It sets out the stages, who does what, the templates to use and the exit criteria for each stage. A typical Tier 1 use case takes 8 to 12 weeks from intake to supervised production.

## 1. The seven stages at a glance

| Stage | Typical duration | Key output | Exit approver | Template |
| --- | --- | --- | --- | --- |
| 1. Intake | 1 week | Intake form, risk tier | Program lead | [Use-case intake form](use-case-intake-form.md) |
| 2. Define | 1 week | Process and control map, scope decision, success and kill criteria | AI Finance Council (Tier 1: also CAO) | [ICFR scope assessment](../03-controls/icfr-scope-assessment.md) |
| 3. Build and evaluate | 3 to 4 weeks | Configured tool or agent; evaluation results | AI Finance Council | [Evaluation and test plan](evaluation-and-test-plan.md) |
| 4. Shadow run | 1 to 2 closes | Side-by-side comparison with the manual process | Business owner and Internal Audit adviser | [Shadow-run workbook](shadow-run-workbook.xlsx) |
| 5. Supervised production | 2 closes | Live use with 100% review and logged sign-off | Tier 1: Steering Committee. Tier 2 and 3: Council | [Gate checklist](gate-checklist.md) |
| 6. Scale and monitor | Ongoing | Wider rollout, sampling (if approved), monthly monitoring | CAO (Tier 1), Council (Tier 2 and 3) | Runbook in `05-runbooks` |
| 7. Retire | As needed | Shutdown plan, evidence retained | AI Finance Council | n/a |

## 2. The pod

Every use case is delivered by a small pod that meets weekly.

| Role | Responsibility | Typical time |
| --- | --- | --- |
| Business owner | Owns the outcome and the decision to adopt; signs off on criteria and results | 10% |
| Builder or forward-deployed engineer | Configures the vendor tool or builds the agent; runs evaluations | 50 to 100% |
| Process analyst | Maps the process; builds the evaluation set; runs the shadow comparison | 50% |
| Control owner | Designs and documents the review control and evidence | 10 to 20% |
| Internal Audit adviser | Advises on control design (does not approve management's controls) | As needed |

## 3. Stage by stage

### Stage 1: Intake

**Purpose:** decide whether the idea is worth defining, and how much governance it needs.

- The requester completes the one-page intake form: the problem, the baseline metric, the data involved and a proposed owner.
- The program lead assigns a provisional risk tier within five business days and adds the idea to the backlog.
- The Council scores backlog items each month: value 40%, feasibility 30%, control complexity (inverse) 20%, sponsor readiness 10%.

**Exit criteria:** tier assigned, owner named, priority set.

### Stage 2: Define

**Purpose:** agree what good looks like before building anything.

- Map the current process step by step, with volumes, time spent and the controls that apply.
- Complete the ICFR scope assessment. Human review alone does not take a use case out of scope.
- Write success criteria (for example, 98% of matches correct) and kill criteria (for example, any false match above materiality in the shadow run).
- Choose the approach: embedded vendor feature first, then the enterprise LLM, then a custom build.

**Exit criteria:** scope decision signed, criteria agreed by the business owner and the Internal Audit adviser, approach chosen.

### Stage 3: Build and evaluate

**Purpose:** prove the tool works on our data, not just in a demo.

- Build the evaluation set from 3 to 6 prior closes with known right answers (certified reconciliations, approved commentary, flagged entries). Include edge cases and past errors.
- Configure the tool or build the agent in a sandbox, against a non-production copy of the data.
- Version-control prompts, skills and configuration in the repository.
- Run the evaluation and record results by metric. Iterate until thresholds are met or the kill criteria apply.
- Information Security completes its review; vendors complete the due diligence questionnaire.

**Exit criteria:** thresholds met on the evaluation set; security approved; runbook drafted.

### Stage 4: Shadow run

**Purpose:** confirm accuracy on a live close without relying on the AI.

- Run the AI in parallel while the team works as usual.
- Compare results line by line in the shadow-run workbook. Investigate every difference and classify it: AI error, human error or acceptable difference.
- Add any new failure patterns to the evaluation set.

**Exit criteria:** thresholds met on live data; no kill criteria triggered; reviewers trained on the runbook.

### Stage 5: Supervised production

**Purpose:** start relying on the output, with every item reviewed.

- The AI output becomes the starting point for the work; the named reviewer checks every item.
- Every sign-off is logged against the output it approved.
- Track edit rates, exceptions and time saved against the baseline.

**Exit criteria:** two closes at or above thresholds; evidence complete; gate checklist approved.

### Stage 6: Scale and monitor

**Purpose:** extend the benefit and keep it safe over time.

- Extend to more entities, accounts or teams in planned steps.
- Move from 100% review to risk-based sampling only after thresholds hold for three consecutive closes and Internal Audit agrees. Tier 1 sampling needs CAO approval.
- Report accuracy, edit rate, drift and value to the Council every month. Breaching a threshold triggers a review within five business days.
- Rerun the evaluation set before any model or prompt change.

### Stage 7: Retire

Retire a use case when a better tool replaces it, the process changes, or it misses thresholds for two consecutive review periods without a fix. Restore or redesign the manual process, update the AI inventory, and keep evidence under the record retention policy.

## 4. Decision rules

- **Embed, then extend, then build.** Prefer features already licensed in NetSuite, BlackLine or Adaptive; build only where needed.
- **Stop early.** A use case that cannot meet its thresholds after two build iterations goes back to the backlog.
- **One change at a time.** Do not change the model, the prompt and the data source in the same release.
- **No autonomy in Year 1.** No agent posts entries, releases payments, changes master data or approves anything.

## 5. Definition of done for a use case

- [ ] ICFR scope assessment signed
- [ ] Evaluation set stored in the repository with results
- [ ] Shadow run completed and documented
- [ ] Two closes of supervised production at thresholds
- [ ] Runbook published in `05-runbooks`
- [ ] Use case recorded in the AI inventory register
- [ ] Reviewers trained, with training recorded
- [ ] Value reported against the baseline
