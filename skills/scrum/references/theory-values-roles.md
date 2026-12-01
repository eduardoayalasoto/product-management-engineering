# Scrum theory, values and roles

Purpose: the foundations every event and artifact rests on, and who is accountable for what.
Use it when: starting a team on Scrum, settling a "who decides this?" argument, or checking whether practice still matches the framework.

## What Scrum is

A lightweight framework in which a small team delivers value in short cycles and adapts through repeated inspection. It deliberately leaves the technique open: it states the roles, events, artifacts and the rules that tie them together, and nothing about how to build.

## Theory: empiricism and lean thinking

Knowledge comes from experience, and decisions rest on what is observed. Three pillars:

| Pillar | Meaning | What breaks it |
|---|---|---|
| Transparency | The work and the process are visible to those who do and those who receive it, and described in shared terms | Hidden work, private trackers, "done" meaning different things to different people |
| Inspection | Progress toward the goal and the artifacts are examined often enough to catch unwanted variance | Events skipped, metrics nobody reads, inspecting only at the end |
| Adaptation | When inspection shows drift, the process or the work is adjusted at once | Retro actions never done, plans treated as contracts |

Lean thinking adds: reduce waste, focus on the essentials, work on few things at once, finish before starting.

## Values

Commitment (to the goal and to each other), focus (on the sprint's work), openness (about work and challenges), respect (for capability and independence), courage (to do the right thing and tackle hard problems). When these are present, the pillars hold; when they are missing, the events become theatre.

## The Scrum team

One team, not three sub-groups: a small group (typically ten or fewer) that is cross-functional (has all the skills to deliver value each sprint), self-managing (decides who does what, when and how), and accountable for a valuable, useful increment every sprint. A team that grows past the point where it can coordinate splits into several teams sharing one product goal, one backlog and one product owner.

## Accountabilities

| Role | Accountable for | Does not |
|---|---|---|
| Product owner | Maximizing the value of the product: the product goal, ordering the backlog, making items clear, being the single voice on priority | Dictate how the work is done; delegate the accountability (tasks can be delegated, the accountability cannot) |
| Scrum master | The team's effectiveness and Scrum being understood and enacted: coaching, facilitating, removing impediments, helping the organization adopt Scrum | Act as project manager, assign work, or approve scope |
| Developers | Creating a usable increment each sprint: the sprint plan, the definition of done, adapting daily, holding each other accountable | Wait for instructions or hand quality to another group |

"Developers" means everyone who builds the increment, whatever the discipline (analysis, design, data, testing, writing). The product owner is one person, not a committee; the organization respects their decisions, which are visible in the backlog order and the review.

### Product owner in practice

- Owns the product goal and keeps the backlog short enough to be meaningful, ordered by value, risk, dependency and learning.
- Is reachable during the sprint to clarify items, and does not change the sprint goal; scope may be renegotiated with the developers once the goal is not at risk.
- Accepts or rejects work against the definition of done and acceptance criteria; craft details in `references/product-owner-craft.md`.
- Brings stakeholders into the review and carries their feedback back into the backlog.

### Scrum master in practice

Services to the team: coaching self-management and cross-functionality, helping them focus on high-value increments, removing impediments (or helping the team do it), ensuring events happen and stay within their timebox. Services to the product owner: backlog techniques, clear product goals, stakeholder collaboration. Services to the organization: leading adoption, planning rollouts, helping stakeholders understand empirical product work, removing barriers between stakeholders and teams. Handling of impediments and coaching stances: `references/impediments-coaching-scaling.md`.

### Developers in practice

Plan the sprint, commit to the sprint goal, own the definition of done, and re-plan daily toward the goal. No one outside the team tells them how to turn items into increments; no titles inside the team, no sub-teams by discipline.

## Scrum is a whole

Dropping a part hides problems: no retrospective means no adaptation; no definition of done means no transparency about quality; no sprint goal means no focus. Adding practices on top is fine; removing the core is not Scrum. Teams that adopt only the vocabulary (stand-ups, points, a board) while keeping command-and-control show the usual symptoms: carry-over every sprint, a status-report daily, a retro without actions, a product owner who is really a requirements clerk.

## How the roles meet the events

| Event | Product owner | Scrum master | Developers |
|---|---|---|---|
| Sprint planning | Proposes the goal, explains items | Ensures the event happens and is timeboxed | Forecast what fits, craft the plan |
| Daily scrum | Optional guest, available | Ensures it happens if asked, not the owner of it | Own it, inspect progress to the goal |
| Sprint review | Hosts, invites stakeholders, discusses the backlog | Facilitates if needed | Demonstrate the increment, answer questions |
| Retrospective | Participates as team member | Participates, ensures it is positive and productive | Participate, commit to improvements |
| Refinement | Brings items and the order | Facilitates if needed | Clarify, split and size |

Details of each event: `references/events-planning-daily-refinement.md` and `references/events-review-retrospective.md`.

## Checking that practice matches theory

Ask: is anything hidden from the people who need to see it (transparency)? When did we last look at the real state and change something because of it (inspection, adaptation)? Can the product owner say the product goal in one sentence? Can any developer explain the definition of done? If any answer is no, start there, not with another meeting.

## How you can tell it worked

- Every member can state the product goal, the current sprint goal and what "done" means, and the answers agree.
- The product owner is one named role, and backlog order changes are traceable to them.
- No decision about how to build comes from outside the developers, and no discipline sub-team exists inside the team.
- Each event in the last sprint happened inside its timebox and produced its output.
