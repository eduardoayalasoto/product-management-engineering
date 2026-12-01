# Compliance audit

The auditor's checklist and report format. Use it at the end of every run, before reporting to the user, and whenever someone asks whether the skills were used as required. The mechanical part is `audit_queue`; the judgment part is yours.

## Checklist

### A. Queue hygiene
- A Running item older than its expected duration (or with no Started on): stale.
- A Closed item without Closing evidence, or with E0 evidence.
- A Running or Closed item whose `Depends on` item is not Closed.
- A Skipped item without a reason.
- A Blocked item without an impediment id or named blocker.
- More Running items than the WIP limit.
- Duplicate items for the same skill and purpose.

### B. Stage coverage
- Take the declared stage and the verified stage (`/pm:start`).
- Every required skill for it (`references/routing-and-sequencing.md`) must be queued, Closed, or Skipped with a reason.
- A skill required by the stage and absent from the queue is a gap.
- Items from earlier stages still open at the gate.

### C. Registers hygiene
- Defects from `pm_diagnose`: risks or dependencies overdue or without owner or plan, missing ceremonies, outdated indexes.
- Register rows touched by closed items still match their output.

### D. Approvals respected
- No draft marked sent; no write outside `limits.writable_paths`; no change applied without a preview the user approved (check the log).

### E. Contradictions
- The same fact in two sources with different values (plan vs capacity, report vs register). Show both; mark neither as truth (`/pm:records`).

## Severity and escalation

| Severity | Examples | Action |
|---|---|---|
| Critical | Item closed with no evidence at a gate; something sent; write outside allowed paths | Stop the run; reopen; tell the user first |
| High | Required skill for the stage missing; dependency unmet; contradiction on a date | Queue the fix now; ask the user a decision |
| Medium | Stale Running; Skipped without reason; WIP breach | Fix in this run |
| Low | Missing dates, wording, duplicate row | List; fix when touched |

Each finding has an owner role and a next action; none is left as "noted".

## Report format

Use `assets/audit-report.md`: scope and date, result (pass, pass with findings, fail), counts by severity, findings table (id, check, severity, evidence, owner, action), stage coverage table, contradictions with both sources, open decisions for the user. A run with any Critical finding reports "fail".

## Rules

- The audit reads; it changes nothing. Fixes become queue items.
- Findings cite the file and row; no finding without a source.
- Do not downgrade a finding to pass a run.

## How you can tell it worked

- Every check A to E has a result in the report, even when it is "none found".
- Each finding cites a source and has an owner and an action.
- The result matches the worst finding (any Critical means fail).
- The audit changed no file other than its own report.
