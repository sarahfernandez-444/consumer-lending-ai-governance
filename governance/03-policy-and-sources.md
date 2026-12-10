# 03 · Operating policy and source crosswalk

## Mandatory controls
1. A draft must use the unaltered, approved text for **every** final principal reason from the correct adjudication record. Do not insert proxy reasons, substitute credit-score factors, add a reason that wasn't relied on, or let AI paraphrase approved wording.
2. The production notice renderer should insert exact catalog text by ID, independently of model output. If used at all, AI may assist with internal routing suggestions, never supply the final customer-facing wording. This is the recommendation after testing the proposed redesign, not a control already installed.
3. Every contemplated pilot notice is reviewed and dispatched by a separately authorized person. If the source reasons are genuinely unclear, return the item to the credit decision owner; reviewers may not invent or repair decision rationale.
4. A draft hold is not a notice hold. A manual owner takes the case immediately. Operational targets below leave time for correction and are not statutory grace periods.
5. Treat changes to adjudication, notice wording, routing, vendor/model, or integrations as controlled changes; require independent validation and Compliance release approval. Default to the existing manual path if controls fail.
6. Store an immutable evidence trail under the lender’s approved retention and access policies; have counsel confirm applicable periods and legal holds. The public repo contains none of those records.

## Federal baseline and design choices

| Source | What applies to the case | Proof expected |
|---|---|---|
| [Regulation B § 1002.9(a)–(b)](https://www.consumerfinance.gov/rules-policy/regulations/1002/9/) and [Official Interpretations](https://www.consumerfinance.gov/rules-policy/regulations/1002/interp-9/) | The completed application workflow generally requires notification within 30 days after receipt of the completed application. Regulation B permits either providing specific reasons directly or providing the prescribed right to request them; this fictional lender chooses direct disclosure. Reasons must be specific, principal, and reflect factors actually considered or scored. | Completion and actual dispatch timestamps, approved complete notice, source decision and reasons, exact draft/final text, manual escalation evidence |
| [Regulation B Appendix C](https://www.consumerfinance.gov/rules-policy/regulations/1002/c/) | Model forms are a reference, not permission to select a reason that merely sounds close. A complete notice also needs the applicable non-reason elements under § 1002.9, checked outside these reason-only fixtures. | Template approval with applicability review and full rendered notice test |
| [FCRA, 15 U.S.C. § 1681m(a)](https://www.govinfo.gov/content/pkg/USCODE-2024-title15/html/USCODE-2024-title15-chap41-subchapIII-sec1681m.htm) | Consumer-report-based adverse action can trigger separate disclosures. The pilot routes applications flagged for report use out; it does not try to satisfy FCRA with Regulation B reasons. | Routing, receiving queue acknowledgment, separate notice review where applicable |
| [NIST AI RMF 1.0](https://www.nist.gov/itl/ai-risk-management-framework) | Voluntary structure: Govern (owners and escalation), Map (scope and consumer impact), Measure (fixtures and independent retesting), Manage (hold, remediation, fallback). | Inventory, risk assessment, fixture pack, release record |

This is a design demonstration, not legal advice. Recheck current federal rules, creditor-specific obligations, state overlays and the approved notice template before a real deployment. Coverage exclusions do not imply an exemption.
