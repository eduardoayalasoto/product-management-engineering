# The product section and the product brief

Purpose: two short documents written at stage 0. The product section holds what every session needs to know about this product, in the file every session reads. The brief holds the depth behind it: who the product is for and what it does for them.

Use it when you write either document, update one after a decision, or judge whether a change serves anyone.

## The product section of the agent instructions

It sits beside the general section (how any app is built) in the agent instructions (`/pm:delegation`). When the two disagree, the general section wins on mechanics and the product section on product. It is written at stage 0, short, with the shape declared, and updated whenever a decision changes what it says.

Rules:
- Only what every session needs. Segments, value propositions, jobs and use cases are the brief; phases and full status are the plan; decisions and options are the decision log. The section restates none of them.
- The shape is declared here and read by every stage (`references/product-shapes.md`).
- Data constraints are stated here and nowhere else; other documents point here. Each is a sentence a migration can be checked against.
- Status is at most three lines: current stage, what is in production, what waits on whom. Never the story of how it got there; a long status section grows until it is most of the file and has to be moved out repeatedly.

Skeleton:

```markdown
# 2. This app: <product name>

Holds only what every session needs. Brief: <path>. Plan and status: <path>. Decisions and options: <path>.

## 2.1 What it is
<Product name and its complete core journey in one short paragraph: who uses it, what they do, what they get.>

## 2.2 Users
<One line per user group: who they are, how identified. Name the payer if anyone pays and the anonymous public if there is one.>

## 2.3 Product shape and reopened defaults
- Workspace model: <organization (default) | individual>
- Billing: <the provider's billing (default) | none, because the owner makes it free>
- Anonymous public: <yes | no>
- Embedded agents: <no | each agent's name, job, proposed-only actions, card location>
- Member home: <route sign-in lands on>
Reopened defaults: <choice, trigger, replacement, dated decision-log entry; or "None.">

## 2.4 Who can do what
<Table of actor x identity x can x cannot. Permission strings. When the product bills, the entitlement slugs the code gates on and what each unlocks.>

## 2.5 Not in scope
<Adjacent capabilities deliberately excluded.>

## 2.6 Constraints that shape the data
<Invariants, limits, ownership and lifecycle rules, each checkable against a migration.>

## 2.7 Status
<At most three lines.> Full status and phases: <plan path>; shipped releases: <history path>.
```

Example by kind. For a live question-and-answer product, "What it is" reads: a host opens a room and gets a join code; the audience joins on their phones with no account, asks questions and upvotes; moderators approve, hide, pin and mark answered; the room updates live; when it closes the host gets the transcript by email. Shape: organization, provider billing, anonymous public yes, embedded agents no. Users: solo educators (first customer), small teams, and the audience (never signs up, never the customer, always the reason the product works).

## The product brief

Read it before planning a phase or stage, before writing a use case or flow, and when judging whether a change serves anyone. It is written at stage 0 with the owner. What the idea does not settle becomes an open decision-log entry, not a guess here. Discovery and strategy work (`/pm:discovery`, `/pm:strategy`) can sharpen a draft; the owner confirms it.

Rules:
- Use cases are written here and only here, numbered; flows, tests and the plan point to them by number.
- The brief describes the product as it is meant to work now. Direction belongs in the strategy, and only once confirmed.

Skeleton:

```markdown
# Product brief

## Segments
<Distinct user groups, one bullet each. Name the first customer; separate the payer from any anonymous public.>

## Value propositions
<One bullet per actor: outcome, the alternative used today, why this is worth choosing.>

## Jobs to be done
<"When ..., I want ..., so ..." statements in the user's voice.>

## The method
<Only when the product implements a published method: steps in order, a source for each, which source the owner calls the authority. Use cases follow this order.>

## Use cases
<Numbered end-to-end journeys, each from an actor and action to an observable result.>
```

Example by kind: segments are solo educators (first customer), small teams, and the audience. A value proposition: every question in one ranked list instead of a chat scroll, moderation before anything reaches the screen, nothing lost at the end, against the incumbent's core for less. A job: when I am presenting I want questions collected and ranked without watching a chat, so I answer the ones that matter. A use case: a host opens a room, the audience joins by code, asks and upvotes, the projector shows the top questions ranked.

## How you can tell it worked

- The product section fits on a screen or two and contains no use case, phase list or option discussion.
- Every use case exists once, with a number, in the brief.
- Every question the idea left open appears as an open entry in the decision log.
