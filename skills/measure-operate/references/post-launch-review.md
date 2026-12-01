# Post-launch review

Purpose: after launch, compare what happened with what was promised, decide what to keep, fix, change or stop, and capture lessons that apply beyond this product.

Use it when: the agreed review date after a launch arrives (commonly two to four weeks, and again at a longer horizon), a milestone closes, or the product is handed over. The metrics it reads are defined in `references/adoption-and-launch-metrics.md`.

## Before the review

1. Fix the date at launch and put it in the plan (`/pm:cadence`).
2. Gather: the success criteria and thresholds, the metric readings and trend, the incident log, support contacts and their themes, feedback received, the launch plan and what actually happened on launch day, open risks and dependencies, and the pre-mortem if one was run (`/pm:risks`).
3. Collect input from users, support, operations and the team, anonymously where candor matters (`/pm:cadence`).
4. Talk to people who did not adopt it.

## Agenda

| Section | Question |
|---|---|
| Promise versus result | Which criteria were met, which missed, by how much? Which thresholds were crossed and what action did each trigger? |
| Adoption | Who uses it, who does not, and why? Where does the funnel leak? |
| Quality and operations | Incidents, causes, time to resolve; support load and top reasons; data freshness |
| Delivery | What did we deliver versus plan; what slipped and why (cause before impact) |
| Risks | Which launch risks materialized? Which did we miss? Which paper tigers were really tigers? |
| Stakeholders | What did each group say; what surprised us? (`/pm:stakeholders`) |
| Cost and effort | Actual effort, cost and support burden versus estimate |
| Decisions | Keep, improve, extend, pause or retire? |

## Rules for the discussion

- Evidence first: numbers with definitions, quotes with sources, incidents with times. Mark opinions as opinions.
- Blameless: analyze the system and the decisions with the information available at the time, not individuals.
- Separate what was not known from what was ignored.
- Distinguish a launch problem (execution) from a product problem (value).
- Record disagreements and the data that would settle them.

## Output

```
## Post-launch review: [product] - [date]

### Verdict
Met / partly met / missed the success criteria - one line each, with the number and threshold.

### What worked and what did not
Evidence-based lists.

### Decisions
Keep, improve, extend, pause or retire - owner and date.

### Actions
| Action | Owner | Date | Signal it worked |

### Backlog changes
New items, reprioritized items, items removed (`/pm:definition`).

### Registers
Risks closed or new; dependencies; decisions logged (`/pm:records`).

### Lessons
Each as: situation, what happened, what to do next time, where it will live.
```

## Turning lessons into change

A lesson that stays in minutes is lost. Decide for each one where it goes: the plan or backlog, a checklist, a template, the project profile, or a skill. Automation beats prose where a check can hold the fix (`/pm:cadence`, the retro-to-improvement method). Record the receipt: date and what happened. Lessons that apply to other products move out of this product's folder into shared guidance.

## Communicate the outcome

Share a short summary with the stakeholders who were promised results: headline, verdict, what changes and the next review date (`/pm:stakeholders`). Drafts wait for approval. If the product continues, update the operations and support definitions (`/pm:measure-operate`); if it is retired, follow `references/end-of-life.md`.

## How you can tell it worked

- Each success criterion has a verdict with its number and threshold.
- Actions have owners, dates and signals, and decisions are recorded in the decision log.
- Every lesson names where it will live and is not left only in the minutes.
- The next review date is set, or the product's closure is recorded.
