# Progress, plans, problems (3P) update

Purpose: a short recurring update a leader can read in 30 to 60 seconds, covering what the team did, what it will do next and what slows it down.

Use it when: a team, group or whole organization needs a periodic update for executives, leadership or colleagues with some but not deep context. Shared rules are in `references/team-communications.md`.

## What each part means

| Part | Covers | Period |
|---|---|---|
| Progress | Things shipped, milestones reached, tasks completed or created | From one period ago to today |
| Plans | Top-of-mind, high-priority work for the next period | From today to the next period |
| Problems | Anything slowing the team: too few people, bugs or blockers, a deal that fell through | From one period ago to today |

The period is almost always one week. The larger the group, the coarser the items: a small team says "shipped feature, fixed defects"; a whole organization says "hired 20 people, closed 10 deals".

## Before writing

1. Confirm the team name; ask if it is missing.
2. Confirm the period (default: last week for progress and problems, next week for plans).
3. Gather facts from the connected sources or ask the user: posts by team members with many reactions, documents by key people with many views, mail threads with many replies, one-off meetings of weight such as reviews. If nothing is connected, the user supplies them and you only format.

## Format (strict, no other formatting)

```
[emoji that fits the team and the mood] [Team name] ([dates covered])
Progress: [1-3 sentences]
Plans: [1-3 sentences]
Problems: [1-3 sentences]
```

Rules:
- Each part is one to three sentences, clear and data-driven, with metrics where available.
- Matter-of-fact tone, little prose.
- Pick one emoji; do not add decoration beyond it.
- A part with nothing real to say says so briefly ("No blockers this week"); do not pad.
- A problem should name the cause and, if known, the help needed. For a blocker with an owner and a date, track it as a risk or dependency (`/pm:risks`, `/pm:dependencies`).

## Review pass

- Readable in 30 to 60 seconds.
- Progress states outcomes, not activity ("shipped X" rather than "worked on X").
- Plans are limited to the priorities, not the whole backlog.
- Every figure came from the user or a source.

## How you can tell it worked

- The update has exactly the heading line and the three labeled parts.
- Each part is at most three sentences.
- Period and team name are in the heading.
- At least one metric appears in progress, or the draft states that none was available.
