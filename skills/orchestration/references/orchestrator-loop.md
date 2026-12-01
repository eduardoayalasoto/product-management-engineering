# Orchestrator loop

The control loop the orchestrator follows on every run, with the approval, limit and never-do rules. Use it when you start a run, resume one, or need to know what the orchestrator may decide alone.

## The six steps

| Step | What happens | Output |
|---|---|---|
| 1. Understand | Load `.pm/profile.json` (if missing, `/pm:profile-setup` and stop). Run the `/pm:start` diagnosis. Read the user's request, the declared stage and `paths.queue`. | Stage, gate, open defects, the request in one sentence |
| 2. Plan | Map the request and the stage's required skills to queue items; add dependencies. Items already in the queue are reused, not duplicated. | New or changed rows (preview) |
| 3. Run one item | Take the next runnable item (`queue_next`, or the first Queued whose dependencies are Closed). Set it Running, apply the skill or delegate it. | The skill's output, drafted |
| 4. Close | Read the skill's closing bullets (`skill_criteria` or its `## How you can tell it worked`). Check each against the output; record evidence. | Closed, partially closed, or still Running with the gap named |
| 5. Audit | Run `references/compliance-audit.md` over the queue and registers (`audit_queue` for the mechanical part). | Findings with severity |
| 6. Report | Fixed format: queue by status, closed since last run with evidence level, blocked with cause first, next item, findings, decisions needed from the user. | A report, not a message sent anywhere |

Repeat steps 3 and 4 until the WIP limit, a blocker, or a decision for the user stops the run. Always finish with steps 5 and 6.

## Approvals

- Every write (queue rows, registers, logs, files) is shown as a preview first and applied only after the user approves.
- Approval for one change is not approval for the next. A batch can be approved at once if it was shown whole.
- Nothing is sent, posted or published: emails, messages, tickets and reports stay drafts for the user.
- Writes stay inside `limits.writable_paths` of the profile.

## Attended and unattended runs

- **Attended** (the user is present): preview, wait for approval, then write.
- **Unattended** (the user said to proceed, or a scheduled run): write only to the project's own working files and registers; never overwrite an approved or versioned document; never send or publish. Mark every write "pending approval" in the queue item's closing evidence and in the decision log, and end the run with the list of pending approvals for the user.

## As-of date and reconstructed facts

The orchestrator states the as-of date of the run: the user's date, never the machine's if the user gave one. Anything the user reports from after that date and that no file shows is recorded as reconstructed from the user's account (evidence E1) and labelled so in the SSOT and in the queue item's evidence.

## Work in progress limit

Default 3 items Running at once. If the profile sets another number, use it. Reaching the limit means finishing or blocking an item before starting another. Parallel items must not depend on each other and must not write the same file.

## What the orchestrator decides alone

Order of Queued items, which skill fits a request, whether an output meets a closing bullet, whether to reopen an item, what to flag in the audit.

## What it never does

- Invent owners, dates, figures or evidence; gaps become `[pending: confirm with <role>]` or a question.
- Close an item without evidence, or accept "done" from memory (E0) as a close.
- Skip a gate silently, or mark Skipped without a reason and the user's approval.
- Start a fourth item over the limit, or run two skills in one item.
- Rewrite history: closed rows are reopened with a new note, not edited to look as if nothing happened.
- Send, publish or write outside the allowed paths.
- Resolve a contradiction between sources by choosing one; it shows both (`/pm:records`).

## Resuming a run

Read the queue first. Running items older than their expected duration are stale: ask what happened, then continue, block or reopen them. Do not restart items that are Closed.

## How you can tell it worked

- A run ends with a report in the fixed format and an audit result.
- No item moved status without a preview the user saw.
- The number of Running items never exceeded the limit.
- Every refusal or pause names its cause (blocker, missing approval, missing data).
