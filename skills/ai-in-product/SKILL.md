---
name: ai-in-product
description: "Use when a product will include an AI assistant or agent inside it ('add an agent', 'an AI helper in the app', 'what may it do', agents that call other agents). Helps a product manager agree an agent card with the owner before anything is built: the exact tools, what code enforces versus what the instructions only ask, who confirms irreversible actions, cost and step limits, and how to check that what the card says is what the code does."
---

# AI in the product: design an embedded agent

**Agree on an agent card with the owner before building the agent.** The card says what one agent is for, every tool it has, what code enforces and what waits for a person's click. Each agent gets its own card, specialists included. Two cards appear below: the *agent card* describes an agent; the *confirm card* is what a person clicks.

## When to write it

- **Put a draft card in the proposal or discussion itself.** "The assistant handles billing" hides the decision. List the exact tools. For an action that waits for a click, say who clicks, how long the confirm card lives, that it works once, and that only the same person can use it.
- **Agree the card before planning the work.** Keep it in the product's automation document, the record of what each agent may do (`/pm:records`).
- **Choose the runtime after the card.** The card is the same whichever way the agent is run (a direct model call loop in your own service is the default; a packaged agent toolkit or a hosted agent service only when the owner asks or the agent needs their special capability).
- **Change the card first when a tool, prompt or limit changes.** A new power is agreed before it is coded. A wording fix that changes no rule needs no card change.

## The agent card

Write the exact tool list and every limit the owner agreed. Give each number its source, or mark it as an assumption. Each tool has one kind:

- `reads` returns data the caller may see.
- `shows` has the app draw something, such as a checked row or a link.
- `writes` changes something the person can undo; its row says how.
- `proposes` stores a request that only a click runs.
- `asks` runs another agent, which has its own card.
- `wrapper` is a tool the runtime adds (file, hosted or external-server tools).

Template and a filled example: `references/agent-card.md`.

**Sort each rule by what somebody loses if the model ignores it.** Ask the owner: "if the model ignored this sentence, what would someone lose?" Money, another person's data, something sent or deleted, or spend without a limit goes in code. An annoyance goes in the instructions. Where nobody loses anything, leave it to the agent. Only the first column is a safeguard; a sentence in a prompt is a request.

**Cap the whole message when agents can call agents.** Count every specialist run a message starts and check the cap before starting one; each run keeps its own limits too.

## Actions and identity

- **Give the agent a proposal tool for every action that cannot be undone:** moving money, sending outside, deleting, changing access or another person's record, publishing. A `writes` tool is only for what the person can undo, with the owner's agreement.
- **Name who may click each proposal in the card.** The confirm card is for the person in the chat. When someone else approves, the tool files a request and that person decides on their own screen (`/pm:access-control`).
- **Build the tools on every request around the caller from the session.** No input names a person, account, customer, email or workspace. A resource id the model passes is checked against the caller's access. The agent may see the caller's email in context and cannot pass it to a tool.

## The confirm card

- **Draw it from what code stored, never from the model's text.** A prepare step reads the record, checks the caller may act on it and returns the title, lines and button words. A model's argument shows only where prepare puts it, on purpose. Escape every value as text; show a URL the model wrote as plain text.
- **Show open confirm cards after every turn and on page load**, in the order text, lists, links, confirm cards, even when the run fails. The last cards event replaces the list, even when empty; after a broken stream, fetch the list again.
- **Require a separate click by the same person before expiry.** A typed "yes" runs nothing. The click is its own request: it uses the proposal up, rechecks permission and current state, then acts. A status tool tells the agent what happened.
- **A used proposal is used even when the outcome is unknown.** At most once. A crash or timeout leaves it "running", shown as "Check before trying again" with no button; someone checks and closes it. Raise a refusal only for a failure that certainly did nothing. Pass the proposal id as the outside call's idempotency key.
- **One scope per chat, reused everywhere**: the conversation id (or the agent name where there is one chat). One subject has one open confirm card; the same proposal again keeps its id and gets fresh time; changed arguments, a changed card or another chat retire the old one, so a click approves exactly what was shown.
- **Write each action once for preparing and for the click.** Where terms can change between card and click, show a revision and refuse a stale one.

## The boundary and the limits

The tool list is the boundary; each layer is pinned by a test. Details: `references/tool-boundary.md`.

## Tests and the intended-versus-implemented check

- **Test each card against the tools the route passes.** The check reads the cards in the automation document and fails on missing, extra or misnamed tools, wrapper tools without a row, inputs that name a person, and consultation tools whose target has no card or that nest.
- **Give each rule marked "enforced in code" a test that fails without it.** For a refund: remove the permission after preparing and assert the click leaves the payment unchanged.
- **Before releasing any agent, prompt or model change, run the live suite** against the real model, record the run in the coverage map, and compare each card with the code (`/pm:quality-launch`).

## References

| File | Holds | Use it when |
|---|---|---|
| `references/agent-card.md` | The card template, tool kinds, a filled example, the code-versus-instructions table | Drafting or reviewing any agent's card |
| `references/tool-boundary.md` | The five boundary layers, specialists, knowledge and external-server tools, history, hosting, cost ceilings, the release checks | Wiring an agent, explaining its boundary, or before it leaves a developer's machine |
| `references/runtime-choice.md` | The three runtime shapes, what every wrapper owns, request fields, moving between runtimes, hosting rules | Choosing or changing how an agent runs, or explaining the choice |
| `references/runtime-direct-loop.md` | Tool boundary, knowledge and skill tools, external servers, how a run ends, cost counting, what to measure | Writing or changing the default wrapper |
| `references/runtime-packaged-toolkit.md` | Leaks to close in an engine-subprocess runtime: skills, servers, instructions, permissions, environment, hosting | The owner asked for a packaged toolkit, or an agent needs a shell |
| `references/runtime-hosted-service.md` | Sessions, one turn, unanswered calls, deletion, spend, hosted tools, the chat screen on a hosted agent service | The owner asked for a hosted runtime, or an agent needs a hosted sandbox |
| `references/agent-consultations.md` | The `ask_` tool rules, the shared run counter, per-runtime handling, what to test | An agent card has an `asks` row, or a message's runs must be capped |
| `references/proposal-store.md` | The confirm flow as a contract: action definition, stored record, store behavior, route, contract tests | Implementing or reviewing proposal tools and their storage |
| `references/agent-tests.md` | The card test, per-rule tests, wrapper tests, mutation checks | Adding or changing an agent, its wrapper or its card |
| `references/agent-live-tests.md` | The real-model checks, when they run, what each proves | Before releasing an agent, prompt, tool or model change |

Related: `/pm:access-control` (caller, permissions, threat class for agents), `/pm:product-mcp` (exposing the product to outside agents), `/pm:delegation` (briefing agents that build), `/pm:risks`.

## How you can tell it worked

- The owner agreed to a card whose tools match the route's, by test.
- A confirm card survives a failed turn, and two racing clicks run the action once.
- Every "enforced in code" row has a test that fails when the code is removed.
