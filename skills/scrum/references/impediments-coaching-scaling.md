# Impediments, coaching and scaling

Purpose: how a scrum master handles impediments, which coaching stance to take, the typical scrum master anti-patterns, and what changes when several teams share one product.
Use it when: a blocker lingers, a team needs a different kind of help, a scrum master drifts into project management, or work needs more than one team.

## Impediments

An impediment is anything that slows or stops the team from reaching the sprint goal. The scrum master helps remove it; the team owns the ones inside its reach.

Handling:
1. **Log the same day** with description, who raised it, impact (points or item at risk), owner and date opened. Register: `/pm:work-system-setup`, ladder and timers: `/pm:cadence`.
2. **Name an owner** within the day; flag the blocked item on the board.
3. **Attempt a fix** inside the team first; then ask other teams or providers.
4. **Escalate on a timer:** unresolved after one working day goes up a rung; severe ones skip rungs. Escalation note: what is blocked, since when, what is missing, who can provide it, what was tried, the impact and deadline, the exact ask.
5. **Close the loop:** the owner confirms the input arrived, the flag is cleared, the register records the resolution and what prevents repeats.
6. **Learn:** repeated causes become a retro action; larger ones become a risk (`/pm:risks`).

Categories worth tagging: external (other team, provider), technical (environment, tooling), process (approvals, unclear criteria), people (availability, skill gap), organizational (priorities, staffing). Measure resolution time (target under three days) and the number open past their timer.

Signs of trouble: blockers mentioned twice with no row; items flagged for more than a day without escalation; "waiting" used as a status; an impediment owned by "the team".

## Coaching stances

Choose by what the team needs now, not by habit.

| Stance | Use it when | Sounds like |
|---|---|---|
| Teaching | The team lacks knowledge of Scrum or a technique | "Here is why we size items, and how" |
| Mentoring | Someone needs to see how an experienced person works | "Here is how I would prepare this retro, and what I watch for" |
| Facilitating | The team has the answer but needs a structure | "Let us list options, then vote" |
| Coaching | The team can find its own answer with questions | "What would make this item smaller?" |
| Professional courage (challenging) | A pattern is harming outcomes or safety | "I noticed we skip the criteria every time; what does that cost us?" |

Match the stance to the stage in `references/team-dynamics.md`: more teaching and structure when forming, coaching when storming, supporting when norming, delegating when performing.

Useful coaching questions: What outcome are we after? What did we learn this sprint? What would we do if we could not add scope? Who else needs to be involved? What is the smallest change we could try next sprint? How will we know it worked?

## Scrum master anti-patterns

| Anti-pattern | Why it harms | Replace with |
|---|---|---|
| Acting as project manager (assigns tasks, tracks hours, reports status) | Removes self-management | Help the team plan and track itself |
| Meeting secretary | Events become rituals | Coach purpose and output for each event |
| Single point of contact for everything | The team stays dependent | Teach the team to handle stakeholders and impediments |
| Fixing every problem | Learned helplessness | Ask first, fix only what the team cannot |
| Metrics as a stick | Gaming, fear | Use numbers as questions |
| Hiding impediments upward | Organization never learns | Make them visible and escalate with owners |
| Role mixing without agreement | Conflicts of interest | Make dual roles explicit and time-limited |

Product owner anti-patterns the scrum master helps with: a requirements clerk with no decisions, an owner who is absent, a committee, a backlog used as a wish list.

## Scaling notes

Start with one team and one product. When the product needs more people than one team can coordinate, add teams around the same product goal.

- One product backlog, one product owner (possibly with area owners for parts), a shared definition of done and a shared integration cadence.
- Each team keeps its own sprint backlog and goal and holds its own events.
- Add a cross-team forum for dependencies and integration (a "scrum of scrums" style meeting, short, representatives only) and a joint review so stakeholders see one integrated increment.
- Keep teams cross-functional and aligned to the value stream; split by component only when forced.
- Treat cross-team dependencies in `/pm:dependencies` and cross-team risks in `/pm:risks`; plan combined forecasts with the multi-team notes in `references/velocity-forecasting.md`.
- Scaled frameworks built on top of Scrum add planning layers and roles; adopt one only when the coordination problem is real, and without dropping the core events.

When Scrum fits poorly: continuous flow with unpredictable arrivals (support, operations) suits a flow system with limits on work in progress and the metrics in `references/estimation-and-flow.md`; one-off projects with fixed scope suit planned delivery (`/pm:project-management`). Do not call a flow or project approach "Scrum" because it has a daily meeting.

## How you can tell it worked

- Every impediment raised at a daily has a register row with an owner on the same day, and none sits past its timer without an escalation entry.
- The scrum master can name which coaching stance they used in the last retro and why.
- No scrum master activity in the last sprint matches an anti-pattern row without a note on why.
- A multi-team setup has one backlog, one definition of done and a visible dependency list.
