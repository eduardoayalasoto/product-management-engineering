---
name: stakeholders
description: "Use when you need to map stakeholders (power and interest grid), choose a strategy per quadrant, prepare an interview with a stakeholder, build a communication plan, write the weekly executive report, ask another team for something, or draft an escalation. Covers the two writing voices (documentation voice and communication voice, whose concrete tone comes from the project profile), default rules on figures and names, and the fixed structure of the executive report. Produces the stakeholder map, communication plan and interview prep from templates."
---

# Stakeholders and communication

## Stakeholder map

1. **Identify** who influences or is affected: leadership, team, users by area, internal suppliers, client, third parties.
2. **Classify** power (high or low) and interest (high or low) using evidence, not job title.
3. **Strategy per quadrant:**

| | High interest | Low interest |
|---|---|---|
| **High power** | Manage closely: frequent sessions, involve them in decisions | Keep satisfied: periodic updates, escalate only what is critical |
| **Low power** | Keep informed: regular status, invite them to demos | Monitor: minimal contact, available if they ask |

4. **Conflicts:** point out people with opposing interests and propose how to align them.
5. **Update** the map when someone new appears or a position changes.

Template: `assets/stakeholder-map.md`. The Markdown file is the source; any rendered view is derived and not edited by hand.

## Prepare an interview with a stakeholder

State the goal of the conversation, which decision it will inform, what is already known (so you do not repeat it), five open questions about past behavior, what not to ask, and how the answers will be recorded. Template: `assets/interview-prep.md`.

## Communication plan

For each stakeholder or group: what they are told, for what purpose, through which channel, how often and who sends it. Template: `assets/communication-plan.md`. At each review, check whether every committed communication was sent (`/pm:cadence`).

## Executive report (weekly)

Fixed structure: greeting · headline of the week · status per area with traffic light · risks with the cause first · focus of next week · courteous close. It is fed by the review and the registers (`/pm:risks`, `/pm:dependencies`, `/pm:records`) and is always left as a draft.

**Figures and names:** the profile's voice rules rule. Defaults: dates yes, figures only if requested, roles instead of names, acronyms explained on first use. A budget update follows the same rule: figures if the voice guide allows them, budget status in words if not (`/pm:budget`).

## Two voices

| Voice | Used for | Traits |
|---|---|---|
| **Documentation** | Plans, artifacts, specifications, boards | Technical-manual style: clear, precise, useful. Second person in guides, impersonal in artifacts. Descriptive titles. What the reader needs first; tables before paragraphs. No punchy slogans, no personal names |
| **Communication** | Weeklies, emails, team messages | The user's own voice as defined in the profile: warm, courteous, professional. First person plural for team work; greeting and close; no bureaucratic tone |

The concrete voice (language, formality, greeting, sign-off, how many emojis if any) is declared in the voice guide `.pm/voice.md`, section "Stakeholders" (path in the profile key `paths.voice`). If it does not exist, run the interview in `/pm:writing` (the voice and tone interview of `/pm:writing`) and save the result there.

## Ask another team for something

Courteous and clear: thank them, ask with a date and explain what it is needed for. If it is a formal request, keep it in the official channel (for example your ticketing system) and keep the date of the original request. Track it as a dependency (`/pm:dependencies`).

## Escalate

Short message: cause, effect, the decision requested, who can make it, and the deadline. Send it only with the user's approval.

Decision rights (who decides what) are covered by `/pm:strategy`; weekly rituals by `/pm:cadence`.

## References

| File | Use it when |
|---|---|
| `references/stakeholder-identification.md` | Building the list of who matters, including downstream and control functions |
| `references/stakeholder-map.md` | Classifying power, interest and stance, and writing the communication plan, conflicts and escalation path |
| `references/stakeholder-engagement.md` | Deciding how to engage each group, handling resistant or silent stakeholders, tracking stance changes |
| `references/executive-communication.md` | Writing an executive brief, an escalation note or a steering update |
| `references/raci-matrix.md` | assigning who does, answers for, is consulted on and is told about each deliverable or decision |
| `references/executive-report.md` | writing the one-page status report with traffic lights, budget, risk and decisions needed |
| `references/team-communications.md` | Writing any internal message: choosing the format, gathering facts, shared style rules |
| `references/three-p-updates.md` | Writing a short progress, plans and problems update for a team or group |
| `references/internal-newsletter.md` | Writing a periodic organization-wide roundup |
| `references/faq-answers.md` | Collecting the questions many people are asking and answering them from official sources |
| `references/general-communications.md` | Writing an announcement, policy change or incident note that fits no other format |

## How you can tell it worked

- Every high-power stakeholder has a defined channel and frequency.
- Every committed communication has a send date and a status.
- The weekly report follows the fixed structure and stays a draft until the user approves it.
- No personal names or unrequested figures appear in executive messages.
