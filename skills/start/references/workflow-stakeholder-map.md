# Flow: stakeholder-map (map, communication plan, meeting notes)

Purpose: identify everyone affected by an initiative, place them on a power and interest grid, plan communication per group, and capture meetings as decisions and owned actions.
Use it when: an initiative starts or changes phase, a launch or pricing change touches many groups, or a meeting needs structured minutes.

## Part 1: stakeholder map and communication plan

1. **Understand the initiative:** what it is, its phase (planning, building, launching, post-launch), the stakeholders already known, politically sensitive dynamics. (`/pm:stakeholders`)
2. **Identify stakeholders**, including ones the user may miss. Internal: engineering, design, quality, data, legal, finance, marketing, sales, support, leadership. External: customers, partners, vendors, regulators, board. Often missed: adjacent teams, on-call engineers, customer success, documentation, sales enablement.
3. **Map to the grid:** high power and high interest, manage closely; high power and low interest, keep satisfied; low power and high interest, keep informed; low power and low interest, monitor. Record stance (supportive, neutral, resistant) to prioritize relationship effort.
4. **Output:** grid table (stakeholder, role, power, interest, quadrant, stance); communication plan per quadrant (stakeholder, channel, frequency, content, owner), with monitor-only people covered by broad updates; potential conflicts with mitigation; escalation path for blocked decisions; responsibility matrix (decision area; responsible, accountable, consulted, informed). Use roles, not personal names, in shared documents.
5. **Offer:** the first update for the manage-closely group, a preparation brief for key conversations, a recurring communication checklist. Plan the weekly report in `/pm:cadence`. Update the map as the phase changes.

The manage-closely quadrant is where most political capital is spent. Do not forget downstream groups (support, documentation, sales enablement) that launches often surprise.

## Part 2: meeting notes

1. **Accept** a transcript, rough notes, a recap from a transcription tool, or several inputs together. If sparse, work with what exists and flag gaps. (`/pm:records`)
2. **Extract:** participants, topics, decisions (explicit agreements), action items with owner and deadline if stated, open questions, key quotes, context (meeting type, project).
3. **Write:** date, participants, meeting type (standup, planning, review, one-to-one, stakeholder), topic; summary (3 to 5 sentences); key decisions each with context and rationale; action table (number, action, owner, deadline, status); discussion highlights per topic; open questions with who must answer; next steps and next meeting.
4. **Rules:** decisions are the most valuable output; an action without an owner is useless, so flag it; keep the summary readable in 30 seconds by someone who was absent; for meetings over 60 minutes offer a short version first; distinguish "discussed" from "decided". Offer emailing the notes, creating tickets, or a stakeholder update, all as drafts for the user to approve. Log decisions in the decision register and actions in the work log (`/pm:records`).

## How you can tell it worked

- Every stakeholder has a quadrant, a stance, and a channel with a frequency and an owner role.
- The plan names where interests conflict and who decides when blocked.
- Each action in the notes has an owner and a deadline or an explicit pending mark, and decisions are separated from topics merely discussed.
