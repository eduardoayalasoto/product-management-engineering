# Retrospective

Purpose: run a structured retrospective that turns what the team experienced into two or three improvements someone owns and checks.

Use it when: a sprint or iteration closes, a milestone lands, or the team asks "why does this keep happening?".

## Inputs

Read first, if they exist: the plan for the period, velocity or throughput data, blocker notes, daily notes, survey answers or chat excerpts, and the previous retro's actions. State the period and the people covered.

## Step 1: Choose a format

| Format | Prompts | Pick it when |
|---|---|---|
| Start / stop / continue | What should we begin? What should we stop? What works and stays? | Default; short sessions; teams new to retros |
| 4L | Liked, learned, lacked, longed for | The team needs room for feelings and learning, not only process |
| Sailboat | Wind (what propels us), anchor (what holds us back), rocks (risks ahead), island (the goal) | A milestone or a long stretch; the team needs to see risks and direction together |

Rotate formats when answers start to repeat. Keep the same format for two retros in a row only when you are tracking a specific change.

## Step 2: Collect before discussing

If no feedback exists yet, gather it anonymously first so the most senior or loudest voice does not set the agenda. Two light mechanisms: a 1 to 5 mood rating, and written items on "went well" and "did not" that others can upvote. The method is in `references/anonymous-input-and-voting.md`.

## Step 3: Group the raw feedback into themes

- Merge items that say the same thing; keep the count of how many people raised each.
- Rank themes by frequency, then by the cost of leaving them alone.
- Note sentiment: frustration, energy, confusion. A theme raised by one person with strong feeling can matter more than a mild one raised by five.
- Separate causes from symptoms: "late reviews" may be a symptom of unclear ownership.

## Step 4: Review the period's performance

- Was the goal achieved, partly achieved or missed?
- Committed versus completed work. Was the team over- or under-committed, and why?
- Blockers: what blocked, for how long, how it was resolved, and what would have unblocked it sooner.
- Collaboration: handoffs that worked, handoffs that stalled, decisions that took too long.

## Step 5: Turn themes into actions

At most three actions. More will not get done.

| Priority | Action | Owner | Deadline | Signal it worked |
|---|---|---|---|---|
| 1 | One specific, assignable improvement | Role or person | Date | What you will observe if it worked |

Rules: every action is specific, has one owner, has a date and has a signal. If a theme has no feasible action, record it as a known constraint and who is told about it. Actions go into the plan or the task manager, not only into the minutes.

## Step 6: Check the previous retro's actions

| Previous action | Status (done, in progress, not started, dropped) | What happened |
|---|---|---|

An action that was not done is either carried over with a new date and a reason, or dropped explicitly. Never let it vanish.

## Summary template

```
## Retrospective: [period] - [date]

### Performance
- Goal: achieved / partly / missed
- Committed: [x] | Completed: [y]

### Key themes
1. [Theme] - [one-line summary] - raised by [n]

### Actions
1. [Action] - [owner] - [date] - [signal]

### Carry-over from the last retro
- [Action] - [status]
```

## Tone

Constructive: the aim is improvement, not blame. Talk about the process and the system, not individuals. Use roles in written output unless the team asks for names.

If the same friction returns retro after retro, move to `references/retro-to-improvement.md` and change the working setup itself.

## How you can tell it worked

- The summary lists at most three actions, each with owner, date and signal.
- The previous retro's actions each show a status.
- Feedback was collected before the discussion, not only spoken in the room.
- Actions appear in the plan or task manager the same day.
