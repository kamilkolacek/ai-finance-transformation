# AI Finance Transformation Playbook

A practical toolkit for running an AI transformation in the finance and accounting function of a medium to large tech company. It covers strategy, governance, controls, delivery and enablement, written to the standard a CFO, CAO and external auditor would expect.

The approach starts with controllership work that is high-volume and rules-based, proves every use case in a shadow run before anyone relies on it, and builds ICFR evidence into the work from day one.

## What's here

| Folder | Contents |
| --- | --- |
| [`01-strategy`](01-strategy) | [Transformation plan](01-strategy/transformation-plan.md), [30-day diagnostic workplan](01-strategy/30-day-diagnostic-workplan.md), [AI workflow automation plan](01-strategy/ai-workflow-automation-plan.md), [audit committee briefing](01-strategy/audit-committee-briefing.md), [business case model](01-strategy/business-case-model.xlsx), [CFO steering committee deck](01-strategy/cfo-steering-committee-deck.pptx) |
| [`02-governance`](02-governance) | [Governance charter](02-governance/governance-charter.md), [AI acceptable use policy](02-governance/ai-usage-policy.md), [AI inventory register](02-governance/ai-inventory-register.xlsx) |
| [`03-controls`](03-controls) | [ICFR scope assessment](03-controls/icfr-scope-assessment.md), [AI risk and control matrix](03-controls/ai-risk-control-matrix.xlsx), [vendor due diligence](03-controls/vendor-ai-due-diligence.md), [incident response runbook](03-controls/ai-incident-response-runbook.md) |
| [`04-delivery`](04-delivery) | [Use-case playbook](04-delivery/use-case-playbook.md), [intake form](04-delivery/use-case-intake-form.md), [evaluation and test plan](04-delivery/evaluation-and-test-plan.md), [gate checklist](04-delivery/gate-checklist.md), [shadow-run workbook](04-delivery/shadow-run-workbook.xlsx) |
| [`05-runbooks`](05-runbooks) | [Account reconciliation](05-runbooks/account-reconciliation/account-reconciliation-runbook.md) and [flux commentary](05-runbooks/flux-commentary/flux-commentary-runbook.md) runbooks |
| [`06-agents`](06-agents) | Agent code, prompts, skills and evaluation sets (coming) |
| [`07-enablement`](07-enablement) | [Training curriculum](07-enablement/training-curriculum.md), [champion guide](07-enablement/champion-guide.md), [change and communications plan](07-enablement/change-and-communications-plan.md) |

Every document is in Markdown with a formatted Word version beside it. Excel workbooks use working formulas: blue cells are inputs. The steering committee deck is a PowerPoint file.

## Playbook vs. runbook

- **Playbook:** the program's method. It covers how any use case moves from intake to production, with templates at each gate.
- **Runbook:** the operating manual for one agent in production. It covers schedule, inputs, review steps, exception handling, fallback to the manual process and escalation contacts.

## Example company

Materials that need a company use **Northwind Cloud, Inc.**, a fictional B2B SaaS company with about $600M ARR, 14 legal entities and a 130-person finance organization. It runs NetSuite, BlackLine, Workday Adaptive Planning, Snowflake and Claude Enterprise. All names and figures are illustrative.

## Building the files

Markdown is the source of truth for documents. To regenerate the Word files next to their sources:

```bash
./scripts/build.sh --inplace     # or without --inplace to write Word and PDF to dist/
python3 scripts/build_workbooks.py
node scripts/build_deck.js        # needs pptxgenjs, react, react-dom, react-icons, sharp
```

Requires [pandoc](https://pandoc.org/installing.html), `python-docx` and `openpyxl`. The governance charter's Word file is hand-built and is not regenerated.

## Author

Kamil Kolacek: finance systems and EPM lead with 9+ years implementing Workday Adaptive Planning, and a builder of AI agents for FP&A and accounting. [LinkedIn](https://www.linkedin.com/in/kamil-kolacek)

## License

[MIT](LICENSE). Use and adapt freely. These materials are a starting point, not legal, audit or accounting advice; confirm control design with your Internal Audit team and external auditor.
