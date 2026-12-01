# Tests for an embedded agent

Purpose: the tests that run in the normal gate, with no model call, and what each pins. They make a card's promises checkable and keep the wrapper honest.

Use it when: you add or change an agent, its wrapper, its tools or its card. Tests that call the real model are in `references/agent-live-tests.md`; the proposal contract is in `references/proposal-store.md`.

## The card test

Reads the cards in the automation document by their headings and compares them with the tools the route passes for each agent. It fails on:

- a missing, extra or misnamed tool;
- a wrapper tool (file, skill, hosted, external-server) with no row;
- a tool input that names a person, account, customer, email or workspace;
- an `asks` row and an `ask_` tool that disagree, a target without a directory or a card, or a specialist listing an `ask_` tool;
- a rule marked "enforced in code" with no test that fails without it (checked by review, backed by the next section).

## One test per enforced rule

For each line in the "enforced in code" column write a test that fails when the code is removed. For a refund: prepare it, take the permission away, click, and assert the payment is unchanged. Remove the code and watch it fail before trusting it (mutation check).

## Wrapper tests (no model call)

Script the model's side (a fake transport returning scripted responses) and drive the library's real loop against it.

| Area | Pin |
|---|---|
| Resolution | Directory resolution and name validation |
| The request | System prompt, caching markers, model, effort, fallbacks per model, the tool list, duplicate names refused, the price list (an unpriced model refused) |
| History | Sent as turns; empty turns and a leading assistant turn dropped |
| File and skill tools | Confinement: parent references, absolute paths, links pointing out, environment-file names, hidden files |
| External servers | Configuration parsing, secret expansion, a missing variable failing by name, only allowlisted tools exposed |
| The run | Tools run; events; cost arithmetic; closing tools end the run only when the response has text and calls nothing else; both ceilings stop before tools run; refusal and cut-off are errors; a planned tool error and the fixed sentence for any other exception; retries exhausted throws |
| Consultations | The two tool lists, an unoffered tool refused, the specialist's fresh prompt and run settings, a shared cap under parallel calls, stop and empty-answer errors, run metadata |

## Mutation checks

Remove each of these in turn and confirm at least one unit test goes red: the turn ceiling, the exception guard, the real-path resolution, the environment-file rule, the hidden-file filter, the closing branch, its text condition, the "every" in its condition (replace with "some"), and the call that runs closing tools.

## Hosted-service additions

Both sessions' tool offers, an unoffered tool refused, ownership (another person's conversation answers like a missing one), the run ignoring events from before its message and stopping when another message starts, the limits ending the run, session deletion on every exit, and the cap under parallel consultations.

## What the normal gate cannot show

Anything about the real model: that the instructions are followed, that refusals hold, that the card's wording is understood. That is the live suite's job, outside the gate because it costs money.

## How you can tell it worked

- The card test fails when a tool is added to the route and not to the card.
- Each mutation above turns at least one unit test red.
- No test in the gate calls the real model.
