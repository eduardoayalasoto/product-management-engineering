# The stage brief

Purpose: what the session agent hands a builder for one stage: the goal, the decisions that bind it, the files it will touch, the builder's boundaries, what the builder finishes itself, and what the stage is judged against when it comes back. One file per active stage.

Use it when you delegate a stage to a builder (`/pm:delegation`) or review what one returned.

## Rules

- A brief, not a keystroke script. State the goal once, hand over the binding decisions and context, and let the builder pick the means. Numbered micro-instructions are recipe-writing dressed as a brief.
- If the brief would be nearly as long as the diff, write the diff yourself. The test is size, not time; a builder that sat twelve minutes on a fifteen-line change wrote nothing.
- Keep two done-whens apart.
  - The stage's done-when is the plan's, copied, so the stage is judged against what the owner agreed to, not what came back. The coordinator owns deployment, the phase preview and the phase's full gate; the builder may run tests against development.
  - "Done, for this hand-off" is what the builder finishes and runs itself: code, tests written, run and failures fixed, doc lines, a short note, and the commands the session agent will run. Where the builder's tool cannot run a suite, name the blocker and who runs it ("browser launch is blocked here; written, you run it").
  - A test changed to make it pass is named in the hand-off with why. A loosened assertion or an added fallback can turn a real failure green; the session agent reads each in the diff.
  - Every hand-off says plainly it is a code handoff, not the stage done, and lists what was written but not run. The session agent marks the stage done only from its own run against the stage's done-when. Builders whose sandbox reached no database have reported gate counts nobody ran.
- Development test access excludes operational changes and production credentials. The builder never deploys, applies migrations, pushes, changes a provider setting or secret, or reads production credentials. Only one agent runs suites on shared development data at a time. A new migration goes to the session agent to apply to development before dependent tests run. Deploys, migrations, worker secrets, settings and drills stay with the session agent; the builder names each as one command.
- Budget the tests the sandbox cannot run in the brief and stage plan, including one integration-fix pass by the session agent, using the measured round-trip latency of the real database.
- A stage that adds or changes screens names the `/pm:ui-design` method and carries its jobs-map rows. A builder that reads no trigger never opens a method it is not pointed at, and loads one only from something installed in it.
- Without a builder, the session agent builds the stage itself and the plan's line for the stage is its brief; no separate file is needed.
- What a builder reports is a claim. A delegated diff is unreviewed code: read it, re-run the tests the handoff touches, and rewrite the coverage evidence from your own run. The phase's full gate and review series cover the stage; no round per handoff is required.
- When the stage is done the brief moves unchanged to an archive folder (for example `docs/history/briefs/<stage>.md`) and the plan's line points there. A folder holding no brief means no stage is in flight.

## Skeleton

```markdown
# <stage>: <one-line goal>

## Goal
<What the stage delivers, in a paragraph, in the product's terms. Use cases it serves, by number from the brief.>

## Done when
<The plan's done-when for this stage, copied. The session agent judges it from its own run.>

## Done, for this hand-off
<Code, durable tests committed with the change where permitted, current doc lines. Run what you write and fix failures. Name each blocker, each suite not run and who runs it, and every test changed to make it pass, with why. Leave changes uncommitted when the session agent owns the commit. Report what was built, choices where this brief was silent, spec corrections, and commands for the session agent. Open with: this is a code handoff, not the stage done.>

## Builder boundaries
Never deploy, apply migrations, push, change a provider setting or secret, or read production credentials.
One agent runs suites on shared development data at a time; coordinate the window.
Hand new migrations to the session agent before tests that need them.
Use dedicated test accounts. The coordinator reruns stage tests and runs the full gate at phase end.

## What stays with the session agent
<Deploys, promotions, pushes, applied migrations, provider settings, secrets, drills, production credentials. Name each operational step as one command in the note.>

## Decisions that bind it
- <Product-section rules, decision-log entries and default choices this stage holds, with where each lives.>
- <What is deliberately not in this stage.>
- <Rules earlier reviews taught, folded in before the builder starts.>

## Screens (when the stage adds or changes any)
- The design method and its reference read before any screen.
- Jobs-map rows served: job in the user's words, screen, its one question, its primary action.
- Data rules that stay out of the copy, each with the plain-words outcome a screen shows instead.
- Example data filling every screen touched.
- The coordinator checks affected screens at stage end and before phase review (routine rendered check; full walkthrough, critique and audit for new or materially changed journeys).

## Files it will touch
- <Files and areas, and docs whose lines it will make false.>

## Tests and docs that land with it
- <Each journey added or changed and its committed end-to-end spec; harness and gate command; live or operator steps kept outside the gate; core docs.>
- <Every existing page and function the stage touches exercised, not only new ones.>
- <Round-trip latency and integration-test budgets; one session-agent fix pass if the sandbox cannot run them.>

## Needs a person
- <Dashboard settings, accounts, judgement numbers: anything the builder cannot do or decide.>
```

## How you can tell it worked

- The brief copies the plan's done-when verbatim and separates it from the hand-off criteria.
- The returned hand-off names unrun suites, changed tests and operational steps as commands.
- The archive folder is empty when no stage is in flight.
