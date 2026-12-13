# Vendor AI Due Diligence Questionnaire

**Northwind Cloud, Inc.** (fictional example company) · Template version 1.0 · Owners: Information Security and Finance Transformation

Send this questionnaire to any vendor whose AI features will process Northwind finance data, and to any vendor of a Tier 1 or Tier 2 use case. Information Security scores the security sections, and Finance scores the accuracy and control sections. Attach the vendor's evidence to each answer.

**Scoring:** 2 = meets the requirement with evidence, 1 = partly meets or no evidence yet, 0 = does not meet. Questions marked **(required)** must score 2 for a Tier 1 use case.

## Section 1: Vendor and product

| # | Question | Response | Evidence | Score |
| --- | --- | --- | --- | --- |
| 1.1 | Which product features use AI, and which are generally available versus preview or roadmap? | | | |
| 1.2 | Which foundation models do the features use, from which providers, and in which regions are they hosted? | | | |
| 1.3 | How do you notify customers before changing a model or model version? How much notice do you give? | | | |
| 1.4 | Can we pin a model version, or opt out of automatic upgrades? | | | |
| 1.5 | Provide three reference customers of similar size and complexity using these features in production. | | | |

## Section 2: Data protection

| # | Question | Response | Evidence | Score |
| --- | --- | --- | --- | --- |
| 2.1 | **(required)** Is our data, including prompts and outputs, ever used to train or improve your models or your providers' models? | | | |
| 2.2 | **(required)** Where are our data, prompts and outputs stored and processed, and for how long? | | | |
| 2.3 | How is our data deleted at the end of the contract, and how do you certify deletion? | | | |
| 2.4 | Do AI features inherit the role-based permissions of the source system, so users see only what they could already see? | | | |
| 2.5 | Which subprocessors receive our data, including model providers? | | | |

## Section 3: Control and audit evidence

| # | Question | Response | Evidence | Score |
| --- | --- | --- | --- | --- |
| 3.1 | **(required)** Do you have a current SOC 1 Type II report? Does it cover the AI features in scope? | | | |
| 3.2 | **(required)** Does the SOC 1 report carve out the underlying model provider? If so, which complementary user entity controls (CUECs) and subservice controls apply? | | | |
| 3.3 | **(required)** Does the product log inputs, outputs, model version, timestamps and user approvals for every AI action? Can we export the logs? | | | |
| 3.4 | Can an AI output be traced back to the source records that support it? | | | |
| 3.5 | Do you hold SOC 2 Type II, ISO 27001 or ISO 42001 certification? (These add assurance but do not replace a SOC 1 Type II.) | | | |
| 3.6 | Can the AI take any action (post, pay, approve, change data) without a human approving it? Can we turn that off? | | | |

## Section 4: Accuracy and reliability

| # | Question | Response | Evidence | Score |
| --- | --- | --- | --- | --- |
| 4.1 | How do you measure the accuracy of each AI feature? Share your current results and methodology. | | | |
| 4.2 | Will you run a proof of concept on our evaluation set, using our data, before we sign? | | | |
| 4.3 | How does the product show confidence or uncertainty in an output, and flag items for human review? | | | |
| 4.4 | How do you test for regressions when you update models or prompts? | | | |
| 4.5 | What service levels apply to availability during our close window (business days 1 to 5)? | | | |

## Section 5: Commercial terms

| # | Question | Response | Evidence | Score |
| --- | --- | --- | --- | --- |
| 5.1 | How are AI features priced (seat, agent, consumption, included)? Model our expected volume at full scale. | | | |
| 5.2 | Can pricing change during the term? Are there caps on consumption charges? | | | |
| 5.3 | Will you commit contractually to the data protection answers in Section 2? | | | |
| 5.4 | What remedies apply if a roadmap feature we depend on is delayed? | | | |

## Summary and decision

| Section | Max score | Vendor score |
| --- | --- | --- |
| 1. Vendor and product | 10 | |
| 2. Data protection | 10 | |
| 3. Control and audit evidence | 12 | |
| 4. Accuracy and reliability | 10 | |
| 5. Commercial terms | 8 | |
| **Total** | **50** | |

**Decision:** Approved / Approved with conditions / Not approved

**Conditions and compensating controls:**

| Reviewer | Role | Date |
| --- | --- | --- |
| | Information Security | |
| | Finance Transformation | |
| | Controller (Tier 1 only) | |
