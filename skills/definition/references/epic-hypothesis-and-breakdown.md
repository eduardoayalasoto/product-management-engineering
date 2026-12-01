# Epic as a testable hypothesis, and how to break it down

Purpose: frame a large initiative as a hypothesis with a way to refute it, then split it into small stories that each keep value.
Use it when: defining a major initiative before roadmap or delivery planning, or when a backlog item is too large to estimate, sequence or finish in a sprint.

## 1. Epic hypothesis

An epic is a bet. Write it so a result can prove it wrong:

| Field | Content |
|---|---|
| Epic name | Outcome-oriented name |
| For | Target user or segment (by job or situation) |
| Problem | The problem or opportunity, with evidence and source |
| We believe that | The capability we will deliver |
| Will result in | The expected outcome (behavior or business change) |
| We will know we are right when | The measurable signal, threshold and time window |
| Riskiest assumptions | The two or three beliefs that most threaten it, with their risk area |
| Validation | The cheapest way to learn before building all of it (`/pm:discovery`) |
| Out of scope | What this epic will not do |
| Dependencies and constraints | Teams, data, rules |
| Decision on result | Continue, change or stop, and who decides |

Checks: the outcome is not a feature restated; the metric exists or can be instrumented; the validation costs far less than the epic; the epic has an owner.

## 2. Break it down

Rules: each story delivers value to someone, can be demonstrated alone and fits in one sprint. Split vertically (a thin slice through every layer) rather than horizontally (all database, then all screens).

| Pattern | Split by | Example |
|---|---|---|
| Workflow steps | Each step of the journey, thin end to end first | Request, approve, notify |
| Business rules | Each rule or variation | One pricing rule, then the next |
| Data variants | Each type or source of data | One file format, then others |
| User types | Role or segment | Administrator first |
| Operations | Create, read, update, delete | Read first |
| Happy path then exceptions | Normal flow, then each failure | Valid input, then each error |
| Simple to complex | Simplest case that works, then enhancements | Fixed list, then search |
| Interface variations | One channel or platform first | Web, then mobile |
| Defer performance | Make it work, then fast | Correct, then optimized |
| Spike | When uncertainty blocks estimation | Time-boxed investigation producing a decision |

## 3. Procedure

1. State the epic hypothesis and agree the validation.
2. List the user journey and map it (`references/user-story-mapping.md`).
3. Pick the split pattern that exposes the most value and risk in the first slice. Try two patterns and compare resulting slices.
4. Write the first slice as stories (`references/user-stories.md`); keep later slices as titles only.
5. Check each story with INVEST; if a story still does not fit a sprint, apply another pattern.
6. Order by value and learning, not by layer. Put the story that tests the riskiest assumption early.
7. Track epic-level progress by the signal in the hypothesis, not by percentage of stories done.

## Anti-patterns

- Splitting by layer or by team.
- Stories that only make sense together ("part 2 of 5").
- Epics with no stop condition; they run forever.
- Spikes without a time box or a decision to produce.

## How you can tell it worked

- The epic has a signal, a threshold, a window and a decision rule.
- The first slice is demonstrable by itself and tests the riskiest assumption.
- No story depends on an unfinished sibling to show value.
