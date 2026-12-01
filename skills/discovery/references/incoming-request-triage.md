# Incoming request triage

Purpose: a repeatable intake and decision procedure for a single request that arrives from a customer, stakeholder or teammate, so every request gets an answer, an owner and a recorded reason.
Use it when: one request lands and someone must decide quickly. For many requests at once use `references/feature-requests.md`.

## 1. Intake (capture, do not decide)

Record: requester and their role; date; the request in their words; the situation behind it; the deadline they claim and why; how often the need occurs; what they do today. Ask once: "What are you trying to get done, and what happens if it does not get done?" Acknowledge within the response time agreed in the profile.

## 2. Classify

| Type | Signal | Route |
|---|---|---|
| Defect | Something that worked or was specified is wrong | Fix queue; prioritize by severity and users affected |
| Question or misuse | Capability exists | Answer; consider whether the product should be clearer |
| Small change | Fits in the current scope, low effort, low risk | Decide now against the definition of ready |
| New need | Not covered by scope | Run step 3 |
| Scope change | Alters committed scope, date or cost | Change control (`/pm:capacity-changes`) |
| Duplicate | Same need already logged | Link to the existing item and add the evidence |

## 3. Decide (new needs)

Answer in order and stop at the first decisive answer:

1. **Is the problem real?** Is there first-hand evidence of the situation, or only the requester's assertion? If only assertion, mark as hypothesis and plan a cheap check (`references/interviews.md`).
2. **Does it serve the current goal or strategy?** If no, decline or park with the reason.
3. **How big is the need?** People affected x frequency x severity. Use the opportunity score if data exists.
4. **What is the smallest answer?** A workaround, a configuration, a manual service or a data fix before a feature.
5. **Cost and risk:** effort (S, M, L, XL), dependencies, assumptions to test (`references/assumptions.md`).
6. **Compare** against current commitments: what moves if this goes in? Decide with the person who owns capacity.

## 4. Outcome and answer

| Decision | What happens |
|---|---|
| Do now | Create the item with acceptance criteria and owner; state what it displaces |
| Plan next | Add to the backlog with the problem statement, not the proposed solution |
| Test first | Name the experiment, owner, date |
| Park | Revisit trigger written down (a number, a date or an event) |
| Decline | Say no with the reason and, when possible, an alternative |

Reply to the requester with the decision, the reason, what happens next and when they will hear again. Never reply with a silent backlog entry.

## 5. Record

One log line per request: id, date, requester, problem statement, type, decision, reason, owner, revisit trigger. Decisions with scope or cost effects go to the decision register (`/pm:records`). Review parked items on the cadence's planning day (`/pm:cadence`) and look for patterns that point to a theme.

## How you can tell it worked

- Every request has a logged type, decision and reason within the agreed response time.
- The requester received an answer that states what happens next.
- Parked and declined items carry a revisit trigger or an alternative.
