# Flow: sprint (plan, retrospective, release notes)

Purpose: cover the sprint lifecycle in three modes: capacity-based planning, a structured retrospective, and user-facing release notes. The modes chain: plan, sprint happens, retro, release notes.
Use it when: a sprint or iteration is about to start, has just ended, or something shipped that users must hear about.

## Mode A: plan

1. **Gather context:** duration (one or two weeks), team composition and availability (engineering, design, QA), sprint goal or focus, candidate backlog items, carry-over from the last sprint, known interruptions (holidays, on-call, meetings). (`/pm:cadence`, `/pm:capacity-changes`)
2. **Estimate capacity:** available hours or points after meetings, on-call and leave; apply a velocity adjustment from history if provided, else assume about 70% of theoretical capacity; show a breakdown per person. Protect a 20% buffer for unplanned work; teams that plan at 100% always miss.
3. **Select and sequence:** recommend the stories that fit; flag dependency chains (A before B); flag risks (underspecified stories, external dependencies, missing design input); balance quick wins with larger items; make sure every story has acceptance criteria (`/pm:definition`). Track external dependencies in `/pm:dependencies`.
4. **Output:** sprint name and dates, one-sentence sprint goal, team and availability; capacity table (member, available days, points or hours, notes), total capacity and recommended commitment with buffer; selected stories table (story, points, owner, dependencies, risk); sprint risks each with a mitigation (`/pm:risks`); definition of done (code reviewed, tests passing, deployed to staging, QA approved, documentation updated where applicable).

## Mode B: retrospective

1. **Gather feedback:** team feedback (survey, chat, shared document), sprint metrics (velocity, bugs, incidents), the user's observations. Ask for the format: **start/stop/continue** (fast), **liked, learned, lacked, longed for**, or **sailboat** (wind helps, anchor slows, rocks are risks, island is the goal).
2. **Analyze:** place feedback into the chosen format; find themes and patterns; separate symptoms from root causes; highlight wins worth celebrating.
3. **Output:** sprint, date, format, participants if known; what went well (themes with evidence); what did not (themes with root cause); two or three key insights; action items table (action, owner, deadline, priority); metrics table (this sprint, last sprint, trend). Choose two or three high-impact actions, not ten nobody will do. Carry actions into the next planning (`/pm:cadence`).

## Mode C: release notes

1. **Accept content:** tickets or changelog, requirement documents or feature specs, commit messages or change descriptions, the team's internal summary.
2. **Transform:** translate technical language into user benefit; sort into new features, improvements, bug fixes; write in the product's voice (ask about tone if unclear); lead with the most impactful change. (`/pm:quality-launch`)
3. **Output:** version or date; highlights (one or two sentences); new features (name and the benefit in plain language); improvements (what is better now); bug fixes ("Fixed [issue] that caused [user impact]"); optional "coming soon" teaser. Offer reformatting for other channels (article, in-app, email, chat announcement). Always frame changes as benefits, never as implementation. Release notes are a draft until the user approves; nothing is published for you.

## How you can tell it worked

- The plan commits less than total capacity, names a buffer, and every selected story has criteria and a risk or dependency note.
- The retrospective ends with two or three actions that each have an owner and a date, and they appear in the next planning.
- Release notes state user benefits in plain language and contain no unreleased item.
