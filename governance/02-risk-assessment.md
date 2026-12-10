# 02 · Risk and impact assessment

The consumer harm here is concrete. A person told they were denied because of payment history cannot tell whether the creditor made a mistake if the file actually shows insufficient income for the requested amount. A hold can also create harm if it silently becomes a missed notice.

Scores are judgment calls for this fictional case, not empirical estimates. Severity (S): 1 = minor rework, 2 = workflow disruption, 3 = potential consumer or regulatory impact. Likelihood (L): 1 = unlikely with demonstrated controls, 2 = plausible, 3 = expected without reliable controls. S × L: 1–2 low, 3–4 moderate, 6–9 high. Any unsupported reason, missing principal reason, unauthorized send, or missed deadline blocks release regardless of score.

| Risk | Inherent S×L | Proposed control and evidence | Provisional residual / status |
|---|---:|---|---|
| Wrong or vague reason; one principal factor omitted | 3×3 = 9 | Exact source-ID set and version check; approved full text comparison; reviewer compares to source | 3×2 = 6, open; C12 failed |
| Reasons pulled from a different decision | 3×2 = 6 | Bind decision and draft to application, decision and version; deny mismatches | 3×1 = 3, fixture only |
| Missing or mismatched record delays dispatch | 3×3 = 9 | Assign manual owner on hold; independent due-date queue; dispatch reconciliation | 3×2 = 6, no end-to-end dispatch retest |
| Incorrect federal notice workflow when credit report was used | 3×2 = 6 | Exclude from pilot; confirm handoff to workflow that evaluates Regulation B and FCRA | 3×2 = 6, handoff not retested end-to-end |
| Missing audit trail or model/data exposure | 3×2 = 6 | Minimize inputs; role-limited log; version and event reconciliation; no vendor retention without approval | 3×2 = 6, design only |
| Unequal exception rates or delayed notices across populations | 3×2 = 6 | Independent fair-lending review with lawful access to appropriate monitoring data; compare routing and timeliness before scale | 3×2 = 6, not measured |

The small fixture set tests selected failure modes. It does not support any fairness inference or prove that reviewers will catch errors at production volume.
