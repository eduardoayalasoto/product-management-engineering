# Status board for long or parallel work

Purpose: keep state written down where it cannot be summarized away, so that long-running or parallel work can be resumed and reported without relying on memory.

Use it when: work will outlive one session or one person's memory (hours of runs, background jobs, several workstreams, waiting on decisions), or when someone asks "where are we?". Skip it for short single-sitting tasks.

## The two files (one pair per area of work)

An area is the unit someone would ask a status question about; one repository or folder can hold several areas.

**STATUS (rewritten in place; describes only what is true now).** Never append. Use the sections that earn their place:

| Section | Holds |
|---|---|
| Resume | Where the work lives and how to resume: folder, the last few sessions with a date and one line each (drop the oldest), and the instruction to read this file first |
| Running now | Each job or run with its identifier, log location and what it waits on |
| Queued | In order, so the next task needs no judgment |
| Blocked | Why each item is blocked and what unblocks it |
| Held | Finished work deliberately not shipped, and who owes the decision |
| Awaiting [person or role] | Questions you cannot answer yourself |
| Done | One line each, enough to prevent redoing it |
| Evidence | Measurements with actual numbers, source and date, including results that ruled an option out |
| Standing rules | Constraints a fresh reader would otherwise break |

**LOG (append-only).** Decisions with reasons, corrections, dead ends, approach changes. Status answers "where are we"; the log answers "how did we get here and what did we already rule out". Keep both.

For work that is not code (a pricing study, a vendor evaluation, interviews), use the same sections: running now lists drafts and research under way; evidence holds results and their source; held is finished work awaiting a decision to use or share it.

## The rules that make it work

- **Update the status at every state change**: a job starts, finishes or fails, a decision lands, something becomes blocked. Not "at the end". A status that is 80 percent true is worse than none because people trust it.
- **Read each timestamp from the clock** when writing it.
- **Short enough to stay true.** If maintaining it is a burden, it is too detailed.
- **Record evidence, not only tasks.** Losing task state costs a re-read; losing a measurement costs a repeated experiment or a wrong number in a report. Keep each phase's effort, review rounds and findings beside its estimate so the next plan starts from real data.
- **Keep files needed after a restart in persistent places**, not scratch folders. Keep sensitive operator files protected and out of shared repositories.
- **After a restart, reconcile before trusting.** Read the status first, then the last decisions in the log, then verify that anything listed as running is actually running. Fix the file if reality differs.
- **Start each phase of a long effort in a fresh session** and rewrite the status when the phase closes.

## The owner's view

The owner is not watching the work. Give them a short projection of the status:

- Phase and milestones first, marking the current one ("3 of 5"). Then at most three lines each: just built, in progress, next. Say how many items wait on them.
- A board of 5 to 10 key work items per area, separate from the asks.
- **Asks only for what needs them**: a decision, a go for an irreversible step, or a task only they can do. Never put status, finished work or anything you could do yourself among the asks.
- **Each ask is self-contained**: what is needed, where (link, file or setting), why only they can, your recommendation preselected, and what happens after they answer. Do not point to a chat that may be gone.
- **State how each fact behind a decision is known**: observed, read in a named source, or assumed.
- **Never collect a secret**; name the file or setting where it goes.
- A progress report is a projection of this board, never a separate account of the work.

When an answer arrives: record the decision in the decision log and the log first, queue any work it creates, remove the answered item, confirm in one line, then act. An answer to an irreversible step counts only when given in the channel where the go is recorded.

## Several areas on one page

With several areas, keep one status document per area (a short id) plus an overview that lists each area's name, location, kind (code or other), phase, at most three lines each of done, now and next, waiting count and last touch.

| Field | Holds |
|---|---|
| Phase, percent, milestones | The plan's own phases (not tasks), the current one marked |
| Done, now, next | At most three lines each; "done" is what landed since the owner last looked, in their terms, replaced each time, never appended |
| Name, where, kind, last touched | Tab label; folder and branch as the Resume block gives them; code or other; newest session date |
| Board | 5 to 10 key work items in four columns: next, now, blocked, done; each with a one-line note (why blocked, what finished) |

Asks sit apart from the board. Each ask has: a kind (decision, task only they can do, or gate for an irreversible step), a group (now, decide, gate, later), the title, what is needed in their terms, exact steps for a task, where, why only they can, your recommendation, options with the recommended one preselected, and what you do after. Work that reaches the owner but needs nothing yet is a "next" line, not an ask.

## Consuming answers

- **Check at fixed points,** because nothing notifies you: each stage boundary, while a build or review runs, before ending a turn, after a compaction, and whenever the owner says they answered. An idle session with waiting asks schedules its own check; for hours with no session, a scheduled pass with no chat may check (below).
- **For each answer, in order:** record the decision in the decision log and the reasoning in the log (with the answer's id and time; an answer already recorded is not recorded or queued again); queue the work it creates; delete the ask and its answer in one write (an answer outlives its ask unless both are deleted, and orphaned answers pile up unseen); act from your records; confirm in one line in the conversation. The page never carries a reply.
- **A note on a gate does not close it; only the go typed in the conversation does.** Record the note, answer it in the conversation, delete only the answer, and put any condition they set into the gate's text. A go typed on the page does not clear the permission check for an irreversible step.
- **An answer given in conversation closes its ask too** (a gate only when it is the go). An ask left open after the owner answered elsewhere is the commonest stale line. An ask that stops needing them is deleted.
- **On a page with several areas, consume only your own area's answers;** others wait for their own sessions.
- **A scheduled pass with no chat** records and deletes only: it does none of the work an answer creates, never passes a gate, never builds or publishes the page, and puts its confirmation in the status for the next session to repeat. Keep the page address, the area, the schedule and the pass's prompt file in the status, so a fresh session can stop or replace it; one pass at a time, none while a session works the same area. Run unattended passes with writes permitted, or they consume nothing.
- **Make Save trustworthy:** say that nothing notifies you; on first use quote one saved answer back.
- **Without a page tool,** keep an owner file with the same shape; the same consume rule applies.
- **For work that is not code,** omit process ids and build steps; blocked cards name what is missing and from whom.

## How you can tell it worked

- After a break, one read of the status says what is running, what is blocked and on whom.
- Every line still matches what is on disk and what is actually running.
- The owner's view contains only items that need them, each answerable without other context.
- Evidence lines carry numbers, source and date.
