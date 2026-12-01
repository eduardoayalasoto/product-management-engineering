---
name: client-governance
description: "Use when the product is built on the infrastructure, rules or approval of another organization (a client or host organization) and you must manage that governance layer as a permanent dependency: technical standards, code and security review, client budget or hours, infrastructure and access, identity and permissions, official request channel, project boundaries, approvals and contractual deadlines. Defines what the project profile must declare, the weekly routine (fixed questions, activity notice, open requests, standards audit, rule changes), contractual clocks, and security and data rules."
---

# Client governance

When the product is built on another organization's infrastructure, rules or approval, there is a governance layer that you manage as a permanent dependency. This skill makes it explicit. **The concrete rules live in the project profile** (`.pm/profile.json` and its notes); this skill gives the structure every profile with a client or host organization must fill in.

## What the profile declares

| Topic | Question the profile answers |
|---|---|
| **Technical standards** | Which document rules naming, schemas, branches, deployment? Who maintains it? Rule: every technical definition is first scoped against that document |
| **Code and security review** | Who reviews, how far in advance, in which cases? What happens if there is no answer? |
| **Client hours or budget** | Which activities consume the pool and which are outside it? Who approves each cut-off? With what notice? |
| **Infrastructure and access** | Which services does the client provision, through which request, with what lead time? What is asked at each ceremony? |
| **Identity and permissions** | Who administers users and roles? How is an addition, removal or change requested? Who keeps administrator access at close? |
| **Official request channel** | Ticket, email, chat? What format? One ticket per area? |
| **Project boundaries** | Which folders, branches, tools or services are never touched without permission |
| **Approvals** | Who validates each deliverable, how it is recorded, and which contractual deadline applies |

If a topic is missing from the profile, ask the user once and save the answer there.

## How it is managed each week

1. **Fixed questions to the client** at planning (the profile lists them). Always ask them, even if the answer is "no".
2. **Activity plan for the client:** a short document, in the communication voice (`/pm:stakeholders`), announcing what will be done on their infrastructure that week. It is a notice, not a request; requests go through the official channel.
3. **Open requests:** each one is a dependency (`/pm:dependencies`) with its ticket or email as evidence.
4. **Standards compliance:** when each technical deliverable closes, audit it against the client's standard; list deviations with their correction plan.
5. **Changes in the client's rules** (new guideline, new policy) are recorded as a dated decision (`/pm:records`) and propagated to the plan.

## Contractual deadlines and approvals

Record the contract deadlines that start a clock (for example, business days to approve a deliverable) and the date each approval was requested. A tacit approval by expiry of the deadline is a decision you document, not something you assume.

## Security and data

- Client data lives where the client determines. If a tool, service or team falls outside that boundary, log it as a risk in the category "Security and compliance" (`/pm:risks`).
- Nothing is published outside the environment the profile authorizes.
- Access credentials and secrets are not stored in management documents.

## How you can tell it worked

- The fixed questions were asked every week.
- Every request to the client has evidence and the date of the original request.
- No deviation from the client's standards is left without a correction plan.
- Every pending approval has a requested-on date and, where it applies, the contractual deadline.
