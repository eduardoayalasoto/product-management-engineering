# Today mode

What `/pm:start today` runs. The PM opens the day: it asks what you want to do, or, if you do not know, tells you what to do. It reads the real state, proposes, and writes nothing until you approve.

Use it when: you start a work session and ask "what do I do today?", "what is next?", or answer "I don't know".

## Steps

1. **Resolve the profile** and load what `references/diagnostic-mode.md` step 1 loads. Run `pm_diagnose` (or read the registers). Read `.pm/today.md` (the day log) for what was planned and left open yesterday.
2. **Ask one question, once**: "What do you want to do today?" If the user answers, treat the answer as the goal and go to step 4. If they have no answer, or say "you tell me", go to step 3. Never ask more than this question before proposing.
3. **Build the day from evidence**, in this priority order:
   1. Blockers and impediments that stop others (`/pm:scrum`, impediments register).
   2. Anything overdue or due today: risks, dependencies, decisions pending, reports due.
   3. The next queue item that can run (`/pm:orchestration`, `queue_next`).
   4. The next milestone on the critical path.
   5. Housekeeping: inbox over a week, stale index rows (`/pm:folders`, `audit`).
4. **Propose the day**: at most **three** items, each with the skill that does it, the output expected, an estimate in time boxes, and why now. Add one line for what is deliberately not done today and why.
5. **Wait for approval**, then run the first item through its skill. After each item, close it against that skill's `## How you can tell it worked` bullets and show the evidence.
6. **Close the day** when the user says so: summarize what closed, what moved to tomorrow and why, new decisions, risks or dependencies to register. Propose the entry for `.pm/today.md`.

## Output (fixed format)

```
# Today · <product> · <date>

Goal: <the user's answer, or "proposed by the PM">

| # | Item | Skill | Expected output | Time box | Why now (source) |

Not today: <what and why>
Heads-up: <at most 2 risks or dates approaching, with source>
Proposed file changes: <file → what> (nothing applied until you approve)
```

## The day log

`.pm/today.md` is append-only: one block per day with the goal, what closed (with evidence), what carried over and the next first action. Never edit an earlier day. Add it as `paths.today` in the profile when it lives elsewhere.

## Limits

- Maximum three items, to protect focus; the rest stay in the queue.
- No item without an owner role, an expected output and a source for "why now".
- Missing data becomes `[pending: confirm with <role>]`, never a guess.
- Nothing is sent, published or moved on its own.

## How you can tell it worked

- The user leaves with at most three concrete items, each with its skill and expected output.
- Every "why now" cites a register row, a date, a meeting note or a queue item.
- At the end of the day, each item is closed with evidence or carried over with a reason, and the log has one new block.
