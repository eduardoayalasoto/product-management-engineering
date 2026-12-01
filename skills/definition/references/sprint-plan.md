# Sprint plan

Purpose: plan one iteration by estimating capacity, selecting and sequencing stories, mapping dependencies and risks, and writing a sprint goal and a definition of done.
Use it when: planning a sprint or a weekly cycle, checking whether a backlog fits capacity, or preparing the commitment for a review day. Ceremonies and weekly rhythm are in `/pm:cadence`.

## Procedure

1. **Gather context:** duration (one or two weeks), team composition and availability, sprint goal or focus, candidate backlog items, carry-over from last sprint, known interruptions (holidays, on-call, meetings).
2. **Estimate capacity:**
   - People and availability after time off, meetings and on-call.
   - Historical velocity: the average of the last three sprints (story points or ideal hours). Without history, plan at about 70% of theoretical capacity.
   - Reserve a 15 to 20% buffer for unplanned work, bugs and debt. Teams that plan at 100% always miss.
   - Show the breakdown per member.
3. **Select stories** from the prioritized backlog, highest first. Check each meets the definition of ready (clear criteria, estimated, no blockers; `references/backlog-refinement.md`). Flag stories needing refinement. Stop when capacity is reached. Balance quick wins and larger items. Every story has acceptance criteria.
4. **Map dependencies:** stories that depend on others or on outside teams; sequence them; list external owners; identify the critical path (`/pm:dependencies`).
5. **Identify risks and mitigations:** high uncertainty or complexity, external dependencies that may slip, knowledge held by one person, under-specified stories or ones needing design input (`/pm:risks`).
6. **Write the sprint goal:** one sentence stating the value delivered.

## Output

```
Sprint plan: <name or number>
Duration: <dates>      Goal: <one sentence>
Capacity: member | available days | points or hours | notes
Total capacity: X     Recommended commitment: Y (with buffer)
Stories: # | story | points | owner | dependencies | risk
Risks: <risk> -> <mitigation>
Definition of done: code reviewed; tests passing; deployed to the staging environment; acceptance confirmed; documentation updated where relevant
```

Adapt the definition of done to the project: in an environment-based plan, state the environment (local, development, production) and whether data is real or test, and make the "done" claim demonstrable on review day (`/pm:definition`'s "Done when" rule).

## Notes

- If a story cannot be demonstrated alone, split it before committing.
- Planning with a retrospective loop: plan, run the sprint, review, retrospective, then plan again; keep two or three actions from a retrospective, not ten.
- Release notes translate shipped changes into user benefits, categorized as new, improved and fixed; they belong to launch work (`/pm:quality-launch`).

## How you can tell it worked

- Committed points do not exceed capacity after the buffer.
- The sprint goal is one sentence and every selected story supports it.
- Each dependency and each single-person risk has a named owner or mitigation.
