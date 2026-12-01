# Artifacts and commitments

Purpose: the three artifacts (product backlog, sprint backlog, increment), the commitment attached to each (product goal, sprint goal, definition of done), and how to keep them transparent.
Use it when: setting up a backlog, writing a goal, defining done, or finding out why a team cannot say what "finished" means.

## The pairing

| Artifact | Commitment | Answers |
|---|---|---|
| Product backlog | Product goal | What does the product need, in what order, and toward what future state? |
| Sprint backlog | Sprint goal | Why is this sprint valuable, what is selected, how will it get done? |
| Increment | Definition of done | What state must work reach to count as delivered? |

A commitment exists to give an artifact focus and a standard of transparency. Without it the artifact is just a list.

## Product backlog and product goal

The product backlog is an emergent, ordered list of what is needed to improve the product; the single source of work the team undertakes. The product goal describes a future state of the product, a long-term objective the team plans against; the team fulfils it or abandons it before taking on the next. Items that do not serve the current goal are candidates for removal.

Ordering uses value, risk, dependency, learning and cost; no single formula decides (prioritization methods: `/pm:strategy` and `references/product-owner-craft.md`). The owner may delegate drafting, not accountability.

Structure that works:

| Section | Content | Review rhythm |
|---|---|---|
| Sprint backlog | Committed for the current sprint | Daily |
| Ready | Refined, estimated, ordered (about two sprints) | Each planning |
| Refining | Needs detail or splitting | Weekly |
| Icebox | Possible later | Monthly |
| Archive | Done or dropped, with the reason | Quarterly |

Item types: feature, improvement, bug, enabler (technical work that unlocks user value), spike (time-boxed learning, output is a decision, not a feature). Priority levels as a shorthand: critical (blocks users, security, data loss), high (core need, this sprint), medium (next two or three sprints), low (backlog).

Backlog health signs: top items meet the definition of ready; fewer than five percent of items are larger than thirteen points; every item has an owner of the "why"; nothing older than six months without activity; the order matches what stakeholders were told.

## Sprint backlog and sprint goal

The sprint backlog is the sprint goal (why), the items selected (what) and the plan (how). It belongs to the developers, is visible in real time, and is updated during the sprint as more is learned. It should carry enough detail to inspect progress at the daily scrum.

The sprint goal is the single objective for the sprint: one sentence, an outcome that can be demonstrated, created at planning, stable during the sprint. It gives coherence and lets the team renegotiate scope without losing purpose. Good: "A user can sign in with an external account on every platform." Poor: "Finish items 4, 7 and 9."

Burndown and burn-up (progress toward the goal; the board and the daily remain the real signals):

| Pattern | Reading | Action |
|---|---|---|
| Flat start, late cliff | Work finishes in one batch at the end | Limit work in progress, finish items one at a time |
| Line moves up | Scope added mid-sprint | Apply the scope rule, push new items to the backlog |
| Ahead of the ideal line | Items smaller than planned | Pull a stretch item that serves the goal |
| Stays above the line | Over-commitment or blockage | Re-plan with the product owner, escalate impediments |

## Increment and definition of done

An increment is a concrete step toward the product goal: usable, verified, and added to all earlier increments. Several can be created in one sprint; the sum is shown at the review. Work that is not done is not part of the increment and cannot be shown, and unfinished items return to the backlog.

The definition of done is a formal description of the state of the increment when it meets the quality bar. The organization may supply a minimum; otherwise the team writes it. Sample checklist to adapt:

- Code (or content) complete and peer reviewed
- Automated tests written and passing, including integration where relevant
- Acceptance criteria verified
- Documentation updated where users or maintainers need it
- Deployed to a staging or production-like environment
- Product owner accepted
- No critical defects open
- Security, accessibility and performance checks passed where they apply

Rules: it is applied to every item and to the whole increment; it only tightens over time (never loosened to make a sprint look good); items that fail it are not shown at the review and are not counted in velocity. A story-level and a release-level definition can coexist when releasing is separate from finishing.

Definition of done versus acceptance criteria: criteria are specific to one item ("shows an error when the file is empty"); the definition of done is general to all items. Both must hold.

## Making artifacts transparent

- One visible place for each artifact; no private copies.
- Shared words: the same meaning of "done", "ready", "blocked", "carry-over".
- Frequent inspection: backlog at refinement and review, sprint backlog daily, increment at review.
- Report progress using what is done, not what is started.

## Common failures

| Failure | Effect | Fix |
|---|---|---|
| Product goal missing or stale | Backlog grows without direction | Write one sentence; remove items that do not serve it |
| Sprint goal is a list | Scope cannot be traded | Rewrite as an outcome demonstrable at the review |
| Definition of done unclear or skipped | "Done" items bounce back or break in production | Agree it as a team, post it, apply it at every acceptance |
| Backlog is a dumping ground | Order is meaningless | Prune, archive, keep the ready area short |
| Partial credit | Velocity inflated | Split before the sprint ends and count only the finished part |

## How you can tell it worked

- The product goal and sprint goal each fit in one sentence and every top item traces to them.
- The definition of done is written, posted, and no item was shown at the last review without meeting it.
- The ready area holds about two sprints of items, each with testable criteria and an estimate.
- Carried-over items are re-estimated for what remains and counted only once they are done.
