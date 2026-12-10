# 05 · Incident record and release decision

**INC-CL-001 · Pre-launch validation finding · Open · Release held**

**Intake.** In fictional case C02, the decision record listed insufficient income for the requested credit amount. The draft instead cited delinquent payment history. C03 separately omitted a second recorded principal reason. No live applicant, customer transmission, or confirmed consumer impact exists in this exercise.

**Containment.** Do not install the drafting workflow in the live notice process. Keep existing manual notice handling. Preserve fixtures and original outputs. A suspected cause is that the original drafting step allowed model text to replace the adjudication-linked mapping. This is a simulation assumption, not a proven root cause from actual execution logs.

**Retest.** The redesign improved route and output correctness from 4/12 to 11/12. For **C12**, the output used the correct payment-history ID, but the displayed text was unrelated. An independent comparison identified the mismatch; the simulated redesign itself still put it into the reviewer queue. The fixture demonstrates why checking IDs without checking rendered text cannot close the incident.

**What would change my decision.**
- Product Engineering implements an independently locked final renderer using approved catalog strings, plus application/decision/version binding. No model text becomes the final reason field. Required regression result: 12/12 with zero unsafe drafts and no false holds, plus new varied and negative tests chosen by independent Compliance Testing.
- Lending Operations demonstrates manual queue intake, ownership and final dispatch for held records, including a near-deadline case, failed dispatch, credit-report routing and a mismatched record. Reconcile every simulated case and retain timestamps. No unresolved missing/late notices.
- Compliance Testing reviews a representative, risk-based pre-pilot set across supported products, reasons and templates. Include human-review capacity, full rendered notices, source traceability and comparison with manual handling; document scope/limits. Have the designated function evaluate fair-lending risk, not infer fairness from 12 authored cases.
- Compliance and Lending Operations approve the scope and written rollback plan only after independent validation; retain the release version, owners, approval dates, evidence links and any exception decisions. No exception may allow unsupported reasons or unauthorized sending.

**If a similar defect were discovered live.** Stop the route, preserve records, reconcile the full potentially affected population from the first affected version through shutdown (including stale versions and all channels), check which notices were actually sent and their deadlines, and have Compliance/Legal decide corrective notices, consumer remediation and any reporting obligations. Do not imply this happened here.

| Action | Owner | Status |
|---|---|---|
| Replace reason rendering and verify exact wording | Product Engineering | Open |
| Demonstrate manual fallback, dispatch timing and reconciliation | Lending Operations | Open |
| Independently retest and document release recommendation | Compliance Testing | Open |
| Close incident and approve any limited pilot | Head of Compliance | Hold |
