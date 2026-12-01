# Handover

Purpose: write the one note that the next session, shift or person reads first, so work continues from what is true rather than from what the previous session remembers.

Use it when: a session or shift is ending, its context is about to be lost, work passes to another person or assistant, or you are leaving for several days.

## Step 1: Reconcile with reality before writing

An inherited report is a claim, including your own memory. Check it against the real state.

- **Files and versions:** what changed on disk, what is saved, what is only in a draft, what is not yet shared. Name unsaved or unsent work as such.
- **Running things:** every job, import, build, scheduled task or pending request started in this session is still running, finished (read its real result from the log, not from the notification), or gone.
- **Project state:** the plan, status board, backlog and the previous handover. Where reality contradicts them, correct those lines instead of copying them.
- **Waiting items:** replies you expected, approvals pending, tickets open. Say which ones arrived.

## Step 2: Write what the next session needs

| Section | Holds |
|---|---|
| Objective | What the work is for, in one line, and who asked for it |
| Where it stands | What is true now: drafted, saved, shared, approved, delivered, each stated plainly |
| Evidence | What was actually run or observed: the check, its result, the number, the verdict. Anything not verified says so |
| Left to do | In order, each item small enough to start on |
| Open decisions | Each with options, a recommendation and who decides |
| Where things are | Folders, files, links, tickets, processes still running and how to stop them |
| Next action | One concrete first step: a file to open, a command to run, a person to message. Never "continue" |

Keep it short enough to stay true, but never drop the evidence: evidence is the most expensive thing to lose. A re-run measurement costs time or money, and a number restated from memory is how a wrong one reaches the decision maker.

## Step 3: Put it where the project keeps such things

Use the project's own convention first: its status board, its plan's status lines, or an existing handoff file. If there is none, keep one handover file at the root of the working folder or the work-log section of the single source of truth, rewritten in place each time. It says what is true now, not the history.

For work that runs for hours across several sessions, use a status board instead of one note (`references/status-board.md`).

Name where secrets and credentials are kept without writing them into the handover: no keys, passwords or tokens.

## Step 4: Tell the owner how to start the next session

End with the starting line and anything left running. Example: "Read the handover file and start from its next action. The nightly import is still running; it finishes around the usual time and its log is in the working folder."

## Template

```
# Handover - [date]

Objective:
Where it stands:
- ...
Evidence:
- [check] -> [result] (verified / not verified)
Left to do:
1. ...
Open decisions:
- [Decision] - options A, B - recommend A - decided by [role]
Where things are:
- ...
Next action:
- ...
```

## How you can tell it worked

- A fresh reader, given only the note, can say what the work is for, what is verified and what is not.
- The reader can run the next action without asking what happened.
- Every "done" claim in the note was checked against the real state, and unsaved or unsent work is labeled as such.
- No secret appears in the note.
