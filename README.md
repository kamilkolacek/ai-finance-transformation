# AI Finance Transformation Playbook

A practical toolkit for running an AI transformation in the finance and accounting function of a medium to large tech company. It covers strategy, governance, controls, delivery and enablement, written to the standard a CFO, CAO and external auditor would expect.

The approach starts with controllership work that is high-volume and rules-based, proves every use case in a shadow run before anyone relies on it, and builds ICFR evidence into the work from day one.

## What's here

| Folder | Contents | Status |
| --- | --- | --- |
| [`01-strategy`](01-strategy) | [12-month transformation plan](01-strategy/transformation-plan.md): diagnostic, stakeholder model, use-case prioritization, tooling landscape, test approach, roadmap, KPIs, risks | Done |
| [`02-governance`](02-governance) | [Governance charter](02-governance/governance-charter.md) with decision bodies, a RACI, risk tiers, lifecycle gates and minimum control standards ([Word version](02-governance/governance-charter.docx)) | Done |
| [`03-controls`](03-controls) | AI risk and control matrix, ICFR scope assessment, vendor due diligence, incident runbook | Planned |
| [`04-delivery`](04-delivery) | Use-case playbook, intake form, evaluation and test plan, gate checklist | Planned |
| [`05-runbooks`](05-runbooks) | One operating runbook per agent in production | Planned |
| [`06-agents`](06-agents) | Agent code, prompts, skills and evaluation sets | Planned |
| [`07-enablement`](07-enablement) | Training curriculum, champion guide, change and communications plan | Planned |

## Playbook vs. runbook

- **Playbook:** the program's method. It covers how any use case moves from intake to production, with templates at each gate.
- **Runbook:** the operating manual for one agent in production. It covers schedule, inputs, review steps, exception handling, fallback to the manual process and escalation contacts.

## Example company

Materials that need a company use **Northwind Cloud, Inc.**, a fictional B2B SaaS company with about $600M ARR, 14 legal entities and a 130-person finance organization. It runs NetSuite, BlackLine, Workday Adaptive Planning, Snowflake and Claude Enterprise. All names and figures are illustrative.

## Building Word files

Markdown is the source of truth. To generate Word files (and PDFs, if LibreOffice is installed) in `dist/`:

```bash
./scripts/build.sh
```

Requires [pandoc](https://pandoc.org/installing.html).

## Author

Kamil Kolacek: finance systems and EPM lead with 9+ years implementing Workday Adaptive Planning, and a builder of AI agents for FP&A and accounting. [LinkedIn](https://www.linkedin.com/in/kamil-kolacek)

## License

[MIT](LICENSE). Use and adapt freely. These materials are a starting point, not legal, audit or accounting advice; confirm control design with your Internal Audit team and external auditor.
