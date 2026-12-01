---
name: risks
description: "Use when you need to log, score, review, anticipate or mitigate project risks: writing a risk as cause, event and effect, scoring it (probability x impact), running the early-signal and milestone countdown checks, choosing a response (avoid, reduce, transfer, accept), running a pre-mortem before a launch, or drafting an escalation. Maintains a living risk register with fixed columns, flags open rows with no owner, mitigation or current review, and surfaces risks about to trigger. Reads and changes the register through the pm-registry MCP server when available, otherwise edits the Markdown file."
---

# Risks: register, score, anticipate, mitigate

A **risk** is an uncertain event that could affect a milestone, a cost or quality. An **issue** has already happened. An **assumption** is something taken as true without evidence (see `/pm:capacity-changes`). A materialized risk becomes an issue and is closed as a risk.

## Where the register lives

Living document: the file at `.pm/profile.json` → `paths.risks`. Template and exact columns: `assets/risk-register.md`.

When the plugin's MCP server `pm-registry` is available, prefer `registry_list`, `registry_add`, `registry_update` and `pm_diagnose` to read and change the register. Otherwise edit the Markdown file directly. Never rename or reorder the columns; the server and scripts parse them.

## How to write a risk

**Cause → event → effect**, cause first.

> Because the infrastructure team has not confirmed the production environment (cause), the pipelines could be deployed without being able to run (event), and the demo milestone would have no real data (effect).

## Score and levels

Probability (P) and impact (I), each 1 to 5. **Score = P × I.**

| Score | Level | What it requires |
|---|---|---|
| 15 to 25 | Critical | Owner, mitigation and Plan B written; reviewed every daily; goes into the executive report |
| 8 to 14 | High | Owner and mitigation; reviewed every week |
| 4 to 7 | Medium | Owner; reviewed every two weeks |
| 1 to 3 | Low | Watched; reviewed when the stage changes |

Suggested impact scale (the profile may adjust it): 1 no effect on milestones · 2 delays an activity · 3 delays a deliverable · 4 delays a milestone · 5 endangers the final milestone or the client relationship.

## Required fields for every open row

ID, risk (cause → event → effect), category, P, I, score, **early signal**, **triggers on** (date), mitigation, Plan B, owner (a role), next review, status. An open row with no owner, no mitigation or an overdue review is a defect that `pm_diagnose` reports.

**Statuses:** Open · Mitigating · Materialized · Accepted (with a recorded decision) · Closed.

**Suggested categories:** Scope · Schedule · External dependency · Capacity · Technical · Data · Security and compliance · User acceptance · Commercial or contractual.

## Anticipate

Anticipation turns the register into an alert board. Run it at every planning and in every diagnosis.

1. **Early signal:** each risk says what to watch and by when. If the signal fires, the risk becomes "Materialized" or its score goes up.
2. **Horizon:** any risk whose trigger date falls within the next 14 days (the profile can change this) appears under "Coming up".
3. **Milestone countdown:**

| Before the milestone | What to do |
|---|---|
| 14 days | Review the milestone's risks and dependencies; confirm with third parties that their dates still hold |
| 7 days | Close or escalate every unconfirmed dependency; decide Plan B if the signal fired |
| 3 days | Freeze the milestone scope; prepare the report; verify the evidence for the definition of done |
| 1 day | Rehearse the demo; no new changes |

4. **Age review:** a risk open for more than 21 days with no change of score or status is reviewed: either close it or explain why it stays the same.
5. **Context-change risks:** when the plan, the team, a date or a client decision changes, review the whole register.

## Mitigate

Four responses; pick one per risk: **avoid** (change the plan so the risk cannot happen), **reduce** (lower P or I), **transfer** (assign it in writing to whoever can manage it better) or **accept** (a recorded decision, naming who made it). Every mitigation is an action with an owner and a date, and also lives in the plan or your task manager.

## Pre-mortem

When: before a launch, at the end of the definition stage, or before a big decision. How:

1. Imagine the launch failed 14 days from now. What went wrong?
2. Classify each cause: **tiger** (a real problem, with evidence), **paper tiger** (a concern others raise that does not hold up; document it to align the team) or **elephant** (something nobody discusses that could be real; investigate it).
3. Give each tiger an urgency: **blocks the launch**, **fix within 30 days after launch** or **watch**.
4. Every blocking tiger gets a mitigation, an owner and a date, and enters the register.
5. Elephants surface better if people write their concerns anonymously before the discussion.
6. Repeat 2 or 3 weeks before the launch to verify the mitigations.

## Escalate

Default rule (the profile can adjust it): escalate the same day if a critical risk materializes or a critical-path dependency does not arrive (`/pm:dependencies`); escalate to leadership if a date committed to the client was missed. An escalation is a draft message with the cause, the effect, the decision requested and the deadline. Send it only with the user's approval.

## References

| File | Use it when |
|---|---|
| `references/pre-mortem.md` | Running a full pre-mortem before a launch, a big decision or the end of definition: tigers, paper tigers, elephants, urgency classes, action plans |

## How you can tell it worked

- No open row lacks an owner, a mitigation or a current review date.
- Every risk that materialized was already in the register, with its early signal.
- Risks whose trigger date is within the horizon appear in the diagnosis under "Coming up".
- The executive report shows the critical risks with the cause first.
