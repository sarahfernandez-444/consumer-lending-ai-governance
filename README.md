# AI Governance in Consumer Lending
### Loan Denial Notices | Simulated Case Study
**Sarah Fernandez · Consumer-Lending Compliance Manager**

I built this work sample around a question I'd ask in a real compliance review: **Can we trace every reason on a denial notice back to the reason the lender actually relied on?** My work in consumer lending includes multi-state licensing, regulatory exams, complaint responses, and ongoing monitoring. This case applies that same approach to an AI-assisted workflow: trace the record, test the exceptions, and decide what evidence is needed before signing off.

## The decision: hold live use
A fictional installment lender wants AI to draft notices for completed applications it has already declined. The AI cannot make credit decisions, choose new reasons, or send notices. During a simulated pre-launch review, a draft substituted an unrelated reason for the one in the adjudication record. A second draft found the right reasons but dropped one of them.

The proposed redesign limits the AI to retrieving approved wording by reason ID. It performed better on an authored set of fixtures, but one case still produced **the right reason code with the wrong consumer-facing text**. A separate check caught it. A reviewer cannot fix this by checking codes alone, and a blocked draft still needs a timely compliant notice through the manual process.

| Synthetic test result | Original (v1) | Redesign (v2) |
|---|---:|---:|
| Correct route and output | 4 of 12 | 11 of 12 |
| Unsafe drafts released to reviewer queue by the simulated workflow | 7 | 1 |
| Eligible case unnecessarily blocked | 1 | 0 |

## What I tested and why

I used 12 fictional loan files and drafts with known errors to test the checks I’d use in a compliance review. For example, one draft had the correct reason code but showed the borrower a different reason. That’s why I’d check the actual wording on the notice, not just the code.

I didn’t run a live AI model or send any notices. The goal was to show how I’d decide whether the workflow was ready to launch. Before signing off in a real rollout, I’d test the actual tool and verify that flagged cases reach the manual queue and notices go out on time. These are authored regression examples, not measured model performance, a population estimate, or a legal compliance finding.

## Where to start
1. [Release decision and retest criteria](governance/05-incident-and-release.md)
2. [System inventory and scope](governance/01-inventory.md)
3. [Risk and impact assessment](governance/02-risk-assessment.md)
4. [Operating policy and source crosswalk](governance/03-policy-and-sources.md)
5. [Reviewer workflow and exam evidence](governance/04-review-and-monitoring.md)
6. [Test cases, draft examples, and scored results](evidence/README.md)
7. [GitHub and LinkedIn publishing checklist](PUBLISH.md)

All lender and applicant records are fictional. No real consumer information, client records, proprietary templates, or AI service outputs were used. The scope is the drafting and oversight workflow, not the underlying underwriting model or a complete legal review.
