# 30-Day Diagnostic Workplan

**Northwind Cloud, Inc.** (fictional example company) · Version 1.0 · Owner: Director, Finance Transformation · Sponsor: CFO

The first 30 days produce three things: a baseline of how finance work is done today, a ranked backlog of AI use cases, and a governance charter ready to sign. No new tool is bought in this period. The diagnostic ends with a readout to the CFO and CAO on Day 30, where they decide on Wave 1.

## 1. Outcomes and success criteria

| Outcome | Done when |
| --- | --- |
| Baseline scorecard | Close, reconciliation, journal entry, flux, forecast and reporting metrics measured and agreed by the Controller and VP FP&A |
| Ranked use-case backlog | At least 15 candidates scored on value, feasibility, control complexity and sponsor readiness |
| Wave 1 recommendation | Three to five use cases with named owners, risk tiers and draft success criteria |
| Governance ready to sign | Charter, AI usage policy and ICFR scope test reviewed by the CAO, CIO, CISO and Internal Audit |
| Licensed-AI inventory | Every AI feature the company already pays for, with its status and the effort to switch it on |
| Momentum | 20 champions using the approved LLM on low-risk work, with feedback collected |

## 2. Team and time commitment

| Role | Person | Time in the 30 days |
| --- | --- | --- |
| Diagnostic lead | Director, Finance Transformation | Full time |
| Process analyst | Senior analyst (seconded from Controllership) | Full time |
| Data analyst | Finance systems analyst | 50% |
| Controls adviser | Internal Audit manager | 4 hours per week |
| IT and security contact | Enterprise architect; security partner | 4 hours per week |
| Executive sponsor | CFO | 1 hour per week plus interviews and readout |

## 3. Day-by-day schedule

Days are business days. The readout falls on business day 22, about 30 calendar days after kickoff.

| Days | Activity | Owner | Output | Depends on |
| --- | --- | --- | --- | --- |
| 1 | CFO announcement to Finance: purpose, the commitments on jobs and controls, the time survey | CFO | Announcement sent | Approved message |
| 1–2 | Book all leadership interviews; issue the data request | Diagnostic lead | Calendar set; data request sent | Interviewee list |
| 2–3 | Kickoff with Internal Audit and IT: scope, access, how controls will be assessed | Diagnostic lead | Agreed approach | — |
| 3 | Launch the champion pilot (20 users, low-risk work only) | Diagnostic lead | Access granted; usage rules briefed | AI policy draft; Security sign-off |
| 3–12 | Leadership interviews (10 to 12 interviews, 45 minutes each) | Diagnostic lead | Interview notes | Calendar |
| 4–13 | Two-week time survey across Controllership, Accounting Ops and FP&A | Process analyst | Hours by activity, by team | Survey issued Day 3 |
| 5–12 | Close walk-through: shadow one close end to end, task by task | Process analyst | Close map with day, owner, hours, control | Close calendar |
| 5–15 | Data pulls and system profiling (see Section 5) | Data analyst | Baseline data set; data quality notes | Data request |
| 8–15 | Licensed-AI audit across ERP, close, EPM and data tools | Data analyst; IT contact | Inventory of available AI features | Vendor contacts |
| 10–17 | Controls baseline: key controls per process, deficiency history, auditor reliance | Controls adviser; process analyst | Control map by candidate process | SOX narratives |
| 14–18 | Draft governance charter, AI policy and ICFR scope test; review rounds | Diagnostic lead | Drafts reviewed by CAO, CIO, CISO, Internal Audit | Interviews |
| 15–18 | Build the long list of use cases; score with the Controller and VP FP&A | Diagnostic lead; process analyst | Scored backlog | Baseline data; control map |
| 16 | Champion pilot feedback session | Diagnostic lead | Lessons and quick wins | Pilot running |
| 17–19 | Draft readout; pre-wire with Controller, VP FP&A, CIO and Internal Audit | Diagnostic lead | Readout draft; issues resolved | Scored backlog |
| 20–21 | Pre-wire with CAO; final edits | Diagnostic lead | Final readout | Pre-wire feedback |
| 22 | Steering committee readout: decisions on Wave 1, charter and tranche 1 | CFO (chair) | Decisions recorded | Final readout |

## 4. Interview guide

Each interview is 45 minutes. Send the three common questions in advance. Take notes in a shared template, and ask permission before quoting anyone by name in the readout.

**Common questions for everyone**

1. Where does your team spend time that you would most like to get back?
2. What would make you confident, or nervous, about AI touching your area?
3. What would a successful program look like to you in 12 months?

**Role-specific questions**

| Interviewee | Questions |
| --- | --- |
| CFO | What does the board expect from AI in finance? Is the goal capacity, speed, decision quality or cost? What would you stop the program for? |
| CAO / Controller | Which close tasks cause the most late nights or post-close adjustments? Which controls are fragile today? Where would you never accept AI in Year 1? |
| VP FP&A | How long does the forecast cycle take, and where does the time go? Which questions from leadership take longest to answer? How accurate are forecasts today? |
| VP Accounting Ops | What are your volumes and backlogs in AP, AR and billing? Where do exceptions pile up? |
| Tax and Treasury | Which manual reconciliations or forecasts take the most effort? Which data do you rely on from Accounting? |
| CIO / Enterprise Architect | Which AI features are already licensed? What is the integration roadmap? Where do you want to avoid tool sprawl? |
| CISO | Which tools and data classes are approved for AI? What does Security need before a new AI tool goes live? |
| Chief Audit Executive | How should Internal Audit be involved without losing independence? What would you test first? |
| External audit partner | How is your firm approaching AI in clients' ICFR? What evidence will you expect? When should we brief you? |

## 5. Data request list

| Data | Source system | Period | From | Used for |
| --- | --- | --- | --- | --- |
| Close calendar and task list, with owners and completion times | BlackLine | Last 6 closes | Close manager | Days to close; bottlenecks |
| Reconciliation inventory: accounts, risk rating, preparer, time to certify, auto-certified flag | BlackLine | Last 6 closes | Close manager | Reconciliation baseline |
| Bank and intercompany transaction volumes and match rates | BlackLine; NetSuite | Last 6 months | GL team | Matching baseline |
| Manual journal entries: count, source, preparer, approver, top-side entries | NetSuite | Last 12 months | GL team | JE baseline; anomaly review scope |
| Post-close adjustments and audit adjustments | NetSuite; audit files | Last 4 quarters | Controller | Quality baseline |
| Flux thresholds and number of accounts flagged | BlackLine; close procedures | Last 6 closes | Close manager | Flux baseline |
| AP invoice volumes, touchless rate, exceptions, cycle time | NetSuite | Last 6 months | AP manager | AP baseline |
| Forecast versions and actuals by line | Adaptive Planning | Last 8 quarters | FP&A | Forecast error (MAPE) |
| Management and board pack production steps and hours | FP&A | Last 2 quarters | FP&A | Reporting baseline |
| Data lineage and refresh schedules for finance tables | Snowflake | Current | Data engineering | Data readiness |
| SOX narratives, key controls and deficiency history | Internal Audit | Current year and prior | Internal Audit | Controls baseline |
| Software contracts and AI add-ons | Procurement | Current | Procurement | Licensed-AI audit |

## 6. Time-study survey

Run for two consecutive weeks, ideally covering a close week and a non-close week. Each person spends about five minutes a day on it.

**Instructions to participants:** at the end of each day, enter the hours you spent on each activity, to the nearest half hour. The survey is used only to find where AI could help, not to judge performance. Team results are reported in aggregate.

| Activity category | Examples |
| --- | --- |
| Reconciliations and matching | Bank, intercompany, balance sheet reconciliations |
| Journal entries | Preparing, supporting, reviewing entries |
| Flux and variance analysis | Pulling data, investigating, writing commentary |
| Accruals and estimates | Calculations, true-ups, support |
| AP and AR processing | Invoice coding, exceptions, collections |
| Reporting packs | Management, board and investor materials |
| Forecasting and planning | Model updates, data loads, scenario requests |
| Ad hoc requests | Questions from leadership and business partners |
| Audit support | Requests from internal and external audit |
| Data gathering and cleanup | Pulling, reformatting, fixing data |
| Meetings and coordination | Status meetings, handoffs |
| Other | Please describe |

Also ask each participant: *Which single task would you most like to hand to an assistant, and why?*

## 7. Licensed-AI checklist

For each tool, record what is licensed, whether it is enabled, and the effort to switch it on.

| Tool | AI features to check | Licensed? | Enabled? | Effort to enable | Notes |
| --- | --- | --- | --- | --- | --- |
| NetSuite | Intelligent Close Manager; AI bank matching; flux analysis; Ask Oracle; AI connector for external assistants | | | | |
| BlackLine | AI matching; Verity agents; anomaly detection | | | | |
| Workday Adaptive Planning | Planning Agent; Decision Intelligence; forecasting; MCP access | | | | |
| Snowflake | Cortex AI functions; Cortex Analyst | | | | |
| Claude Enterprise | Seats; Excel and Microsoft 365 add-ins; connectors | | | | |
| Microsoft 365 | Copilot licenses in Finance | | | | |
| Other (AP automation, expense, billing) | Embedded AI capture, coding, collections | | | | |

## 8. Day-30 readout outline

The readout is a 45-minute steering committee meeting. Send the pre-read two business days before.

1. **The answer first:** the recommended Wave 1 portfolio and the three decisions requested
2. **What we heard:** themes from interviews, with anonymous quotes
3. **The baseline:** the scorecard, with where the hours go
4. **AI we already own:** the licensed-AI inventory and quick wins
5. **The backlog:** the scored list of use cases, shown on a value-versus-feasibility grid
6. **Wave 1 in detail:** use cases, owners, tiers, success criteria, risks
7. **Governance:** the charter, policy and scope test, ready to sign
8. **Champion pilot results:** usage, feedback and lessons
9. **The next 60 days and the funding request:** tranche 1 and the plan to Gate 1

## 9. Risks to the diagnostic

| Risk | Mitigation |
| --- | --- |
| Leaders are too busy for interviews during the close | Book on Day 1; avoid business days 1 to 5 of the close; offer 30-minute versions |
| Low survey response | CFO announcement; managers remind teams; show a team-level result back to each team |
| Data is late or incomplete | Issue the request on Day 2; agree a fallback of sample periods; flag gaps in the readout |
| Staff fear the diagnostic is a headcount exercise | Lead with the commitment to redeploy hours; report only aggregate results |
| Scope creep into building solutions | Capture ideas in the backlog; no builds before the Day-30 decision |
