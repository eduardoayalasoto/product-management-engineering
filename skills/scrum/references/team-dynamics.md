# Team development stages in Scrum

Purpose: recognize which stage a team is in (forming, storming, norming, performing, adjourning), what the scrum master does differently at each, and which metrics and interventions fit.
Use it when: a team's behavior or numbers do not match its process, or you must choose between coaching, facilitating and stepping back. Safety, conflict and health checks: `references/team-safety-and-conflict.md`.

## Principles

1. Development is not linear: a new member, a new product or a reorganization can send a team back a stage.
2. Every stage has value; storming is productive when it is safe.
3. Facilitation adapts: direct, then coach, then support, then delegate.
4. Psychological safety is the foundation; without it no team reaches high performance.
5. Measure to guide interventions, not to grade the team.

## Stages at a glance

| Stage | Behavior in Scrum terms | Scrum master style | Typical numbers |
|---|---|---|---|
| Forming | Polite, individual work, reliance on the scrum master, events feel forced, low output | Directing: structure, teach, build trust | Attendance 60 to 80%; velocity CV above 40%; safety 2.0 to 3.5 of 5 |
| Storming | Open disagreement on approach and priority, pushback on process, cliques, uneven output | Coaching: facilitate conflict, guard safety, adapt events | Attendance 70 to 90%; CV 25 to 40%; safety 2.5 to 4.0 |
| Norming | Shared ownership, self-organized process fixes, more pairing, steadier delivery | Supporting: step back, remove external impediments, coach improvement | Attendance 80 to 90%; CV 15 to 25%; safety 3.5 to 4.5 |
| Performing | Self-management, anticipation, innovation, members develop others | Delegating: strategic facilitation, mentor future coaches | High and steady output, CV under 15%; safety 4.0 to 5.0 |
| Adjourning | Work or team ending; handover; mixed feelings | Closure: legacy, transition, support | Not a performance stage |

## Forming

Characteristics: individual focus, politeness, dependency on the scrum master, awkward events, low velocity.
Scrum master does: teach the framework with the why behind each practice, set clear structure, build relationships, clarify roles.
Interventions: a team charter with working agreements and values; a skill inventory to see gaps; pairing and mobbing; informal social time; intensive process education.
Success signs: attendance above 85 percent; people ask questions about the process; first working agreements exist; some cross-functional collaboration starts.

## Storming

Characteristics: disagreement about technical approach and priorities; tension over authority; questioning scrum practices; subgroups; fluctuating velocity.
Scrum master does: coach without dictating answers; stay neutral; guard safety so conflict stays about work; flex events to the team's needs.
Interventions: structured conflict sessions; retros focused on dynamics; one-to-one coaching; revisit working agreements; an outside facilitator for deep conflicts.
Success signs: conflict is raised openly instead of avoided; the team has a way to work through disagreement; events feel more authentic; velocity begins to settle.

## Norming

Characteristics: collective responsibility, self-organized process refinement, more pairing and knowledge sharing, focused events, stabilizing velocity.
Scrum master does: step back and support; deal with external blockers and organizational issues; coach continuous improvement; shield the team from disruption.
Interventions: hand over facilitation of events; skill development; help the team define its own success measures; build relationships with other teams; set a regular improvement rhythm.
Success signs: members facilitate some events; impediments are found and resolved proactively; stable, predictable velocity; retros with actions that get done.

## Performing

Characteristics: consistently exceeds expectations; quick response to change; minimal external direction; creative solutions; members teach each other.
Scrum master does: delegate; focus on long-term capability; help the team influence the wider organization; mentor members toward coaching.
Interventions: stretch goals and hard problems; leadership development; teaching other teams; link team strengths to organizational goals; protect time for experiments.
Success signs: high quality with few defects; other teams adopt its practices; members are sought as coaches; contributions to organizational improvement.

## Adjourning

Run a final retrospective on the whole journey; document effective practices; transfer knowledge to successors; celebrate achievements; keep the network alive; acknowledge feelings about ending.

## Assessing the stage

Behavior checklists (tick what you observe over several sprints):

- Forming: heavy reliance on the scrum master for decisions; polite, superficial exchanges; individual work preferences; confusion or resistance to process; low engagement in events.
- Storming: open disagreement about approach; challenges to established process; subgroups; inconsistent performance; emotional reaction to feedback.
- Norming: collaborative problem solving; process adapted by the team; shared responsibility; constructive feedback; stable performance.
- Performing: self-organization; problems anticipated; experiments; mentoring other teams; consistently strong results.

Cross-check with numbers: run `scripts/retro_analyzer.py` for a maturity estimate and the health scorer for dimensions (`references/scripts.md`). If the stage is forming or storming, deal with safety and conflict before tuning process.

## Transitions

| Move | Focus |
|---|---|
| Forming to storming | Trust activities, rules for safe conflict, deeper process education, individual coaching to prepare for disagreement |
| Storming to norming | Conflict skills, updated working agreements, celebrate progress through hard talks, begin handing over facilitation |
| Norming to performing | Stretch goals, coaching skills, time for experiments, chances to influence other teams |

## Measuring by stage

| Stage | Watch |
|---|---|
| Forming | Attendance, share of individual versus joint work, process adherence, first safety baseline |
| Storming | Conflict frequency and time to resolve, quality of event engagement, velocity volatility, satisfaction |
| Norming | Self-organization indicators, frequency of process improvement, knowledge sharing, stakeholder satisfaction |
| Performing | Experiment rate, external influence and mentoring, exceptional results, leaders developed |

Rhythm: weekly observation of event quality; per sprint velocity and quality; monthly safety pulse; quarterly full development assessment.

## How you can tell it worked

- The team's stage is named with at least three observed behaviors and one number, not a feeling.
- The scrum master's style changed when the stage changed (for example, facilitation handed to the team at norming).
- A regression after a team change was recognized as such and answered with the earlier stage's interventions.
- A quarterly reassessment exists and is compared with the previous one.
