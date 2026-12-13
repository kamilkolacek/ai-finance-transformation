# Evaluation and Test Plan Template

**Northwind Cloud, Inc.** (fictional example company) · Template version 1.0 · Owner: Director, Finance Transformation

Complete one plan per use case during Stage 2 (Define) and record results in Stage 3 (Build and evaluate). The plan sets the yardstick the use case is judged by, before anyone sees results. It is reused for every regression test when the model, prompts or data change.

**Worked example in this template:** bank and intercompany transaction matching (Tier 1). Replace the example entries with your use case.

## 1. Use case

| Field | Entry |
| --- | --- |
| Use case | Bank and intercompany transaction matching |
| Tier | 1 |
| Business owner | Controller |
| Tool and model version | BlackLine transaction matching with AI suggestions (version as of build date) |
| What the AI does | Proposes matches between bank lines and GL cash entries, and between intercompany counterpart entries |
| What a human still does | Preparer reviews every proposed match; reconciliation certified as before |

## 2. Evaluation set

| Field | Entry |
| --- | --- |
| Source periods | Six closes, July to December 2026 |
| Entities and accounts | 14 entities; 38 bank accounts; 22 intercompany pairs |
| Number of items | About 42,000 bank lines and 6,500 intercompany entries |
| Known right answer | Matches certified in the completed reconciliations |
| Edge cases included | Partial payments, FX differences, bundled payments, reversals, timing differences across month-end, duplicate amounts |
| Known past errors included | Every reconciling item flagged by review or audit in the six periods |
| Storage | `06-agents/transaction-matching/eval/` (masked data only) |

## 3. Metrics and thresholds

| Metric | Definition | Threshold | Kill criterion |
| --- | --- | --- | --- |
| Match precision | Share of proposed matches that are correct | 98% or more | Any false match above materiality ($50,000) |
| Match rate | Share of matchable items the AI matches | 85% or more | Below 70% after two iterations |
| Exception recall | Share of true reconciling items left unmatched for review | 99% or more | Any known exception auto-matched |
| Explanation quality | Share of suggested matches with a correct stated reason | 95% or more | n/a |
| Time per reconciliation | Preparer minutes, including review | 30% below baseline | No time saved after two closes |

## 4. Test types

| Test | What it checks | When |
| --- | --- | --- |
| Baseline evaluation | Metrics on the full evaluation set | Stage 3 |
| Edge-case suite | Each edge-case category separately | Stage 3 |
| Reproducibility | Same input run three times gives the same matches | Stage 3 |
| Access test | Agent or tool cannot write outside its scope | Stage 3 |
| Shadow run | Metrics on a live close against human results | Stage 4 |
| Reviewer vigilance | Seeded wrong matches are caught by reviewers | Stage 5 onward, quarterly |
| Regression | Full evaluation set after any change to model, prompt, configuration or data source | Before every release |

## 5. Results log

| Run date | Version (model, prompt, config) | Precision | Match rate | Exception recall | Pass? | Notes |
| --- | --- | --- | --- | --- | --- | --- |
| | | | | | | |
| | | | | | | |
| | | | | | | |

## 6. Sign-off

| Role | Name | Decision | Date |
| --- | --- | --- | --- |
| Business owner | | Proceed / Iterate / Stop | |
| Program lead | | | |
| Internal Audit adviser (consulted) | | | |
