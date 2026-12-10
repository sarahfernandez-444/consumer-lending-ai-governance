# 01 · System inventory

| Field | Simulated design |
|---|---|
| System ID | CL-AA-001 |
| Business | Fictional U.S. nonbank lender offering closed-end, unsecured consumer installment loans |
| Business owner | Lending Operations |
| Accountable control owner | Head of Compliance |
| Technical owner | Product Engineering |
| Independent verifier | Compliance Testing, separate from the team that built the change |
| Purpose | Prepare internal draft reason text for completed applications declined at origination |
| Authoritative source | Final adjudication record with stable application ID, decision ID, final principal reason IDs, and decision-policy version |
| Wording source | Versioned Compliance-approved reason catalog; separate from adjudication and credit-bureau score factors |
| Timing source | Application completion timestamp in system of record; dispatch evidence tracked separately from drafting |
| Inputs allowed | Internal record IDs, final action, completeness flag, principal reason IDs, version metadata, credit-report-used flag and workflow dates |
| Inputs excluded from AI | Names, contact data, SSNs, full credit reports, financial amounts, demographic data, complaint narratives and free-text notes |
| Outputs | Draft reason text for reviewer, or hold with specific routing code; never a consumer-facing send |
| Status | Simulated pre-launch hold; no production access or real consumer records |

**Routing.** Applications that are not completed declines go to the applicable operations workflow. Missing reason evidence, mismatched records, unapproved catalog versions, and unsupported notice variants go to the manual queue. Cases with consumer-report use are excluded from this pilot and routed separately; the exclusion does not remove their notification obligations.

**Boundaries.** The existing adjudication service determines principal reasons under its approved credit policy; AI may neither rerank nor infer them. The exercise verifies traceability to that recorded decision, not whether the decision itself is lawful or fair. Legal review of creditor identity, covered jurisdictions, notices, delivery rules, and any lender or bank-partner responsibilities is required before any real use.
