# 04 · Human review, timing and exam evidence

## What the reviewer does
1. Open the decision record from the system of record, not from a link suggested by the AI. Match application ID, final decision ID, decision version, and completed-application status.
2. Compare the final principal reason IDs and the **complete text** rendered for each against the approved catalog version. Look for omissions, substitutions, wrong-record mappings and conflicting text. Reject and assign to manual handling if anything differs.
3. Open the full notice, check the applicable template, verify action, creditor identity and applicable notices, and record approval. No self-approval of review changes. An authorized sender dispatches using the existing workflow and records delivery evidence or exceptions.
4. Record who did what and when. Unclear or conflicting reasons go to the decision owner for validation and Compliance if needed. Do not let an operational correction overwrite the original evidence.

## Time-sensitive operations
- Lending Operations owns a daily list of all completed applications requiring notice, including blocked drafts. Separately retain completion date, notice due date, dispatch time and actual status. Draft creation, review, and dispatch are not interchangeable.
- Internal escalation begins **five calendar days** before the applicable due date if dispatch isn't documented; same-day escalation for unknown completion dates, cases due within two days, or potentially overdue cases. Ops takes immediate manual ownership of any routing hold. A timer never restarts because a draft was regenerated.
- Reconcile counts daily by decision ID: all due notices = dispatched with evidence + open staffed queue + documented exceptions. No orphan records. If the AI route stops, work still goes through the established manual process.

## What I would pull for an exam or complaint
Per case: completion and final decision; reason-ID evidence and decision/catalog versions; original draft and rejected text; approved final notice; reviewer and sender events; dispatch evidence or exception; complaint/remediation linkage where applicable. Log UTC timestamps with the date rule and timezone used by the responsible team. Keep access limited and retain under approved rules. A public portfolio must never include this information from a real case.

## Monitoring during any future limited pilot
Review every notice; report weekly totals for eligible completed declines, held/manual cases, reason mismatches, near-due cases, on-time dispatch with evidence and complaints tied to notice reasons. Report counts and denominators, then check outliers by product/queue and evaluate potential disparities with Compliance and counsel using lawful data. Any confirmed unsupported/missing reason in the reviewer queue, unexplained record loss or unauthorized dispatch triggers stop and escalation. No low-volume test waives these rules.
