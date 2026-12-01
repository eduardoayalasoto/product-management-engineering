# Consultations between agents

Purpose: how a lead agent asks a specialist without widening the specialist's powers or losing the cap on cost and runs. A consultation is a fresh run inside the lead's tool call, with its own card.

Use it when: an agent card has an `asks` row, a specialist is added, or a message's total cost or run count must be capped. The boundary the specialist keeps is in `references/tool-boundary.md`.

## How a consultation works

| What | Rule |
|---|---|
| The tool | The lead gets one `ask_<specialist>` tool per specialist, built for each request, named with the directory name's hyphens as underscores |
| The specialist's request | Its own instructions file, an optional app-written context line, and one user message holding the lead's question; it runs with its own model, limits and closing tools |
| The specialist's tools | The app builds the specialist's own tools for the same caller; the wrapper adds only tools from the specialist's own directory. The specialist's card cannot list an `ask_` tool, so consultations never nest |
| The counter | All consultation tools share one counter for the message. They reserve a run synchronously before starting it, so parallel calls cannot overshoot, and each finished run records its agent and metadata for cost logging |
| The result | Only a non-empty finished answer reaches the lead as success. A cap refusal, an error stop or an empty answer reaches it as an error result |
| Cards | Proposal tools close over the same caller, store and app-issued scope as the lead's card stream; that scope exists before either run opens |

## Per runtime

- **Direct loop and packaged toolkit:** the specialist run is a fresh loop inside the tool call, with the same cancellation signal as the lead's turn.
- **Hosted service:** give each consultation its own session so the app controls each run. The vendor's native multi-agent feature places the roster on the stored agent, session overrides do not reach roster agents, one session budget covers every thread, and the coordinator starts delegates through platform tools with no app step to check the cap first. Instead the app opens a fresh session on the same base agent with the specialist's instructions, own tools, context, model and limits, sends the lead's question, gives it the same owner and the lead turn's cancellation signal, bounds it with its own timeout, turn limit and whole-cent budget, and attempts deletion on every exit. An owner-wide cleanup finds any specialist session left over. Each such session reports a list cost in whole cents, so small runs can read zero.
- Where a hosted service bills per conversation or per hour, one budget covers the whole conversation; say so in the card's limits.

## What to put in the card

An `asks` row names the specialist; the specialist has its own card; the lead's limits include a specialist-runs-per-message cap; the cap is checked before each run starts; each run keeps its own limits as well. A consultation tool whose target has no card, or a specialist listing an `ask_` tool, fails the card test.

## What to test

- The two tool lists (lead and specialist) are exactly as the cards say, and an unoffered tool is refused.
- The specialist gets a fresh prompt (its instructions, context, question) and its own run settings.
- A shared cap holds under parallel calls; a stop or empty answer comes back as an error result; run metadata is recorded.
- On a hosted service: the specialist session is deleted afterwards and the lead's session keeps its owner and tools.
- Live: the lead retrieves a code word only the specialist can produce (so a passing run proves the consultation happened), and recorded requests show each agent offered exactly its own tools.

## How you can tell it worked

- No specialist card lists an `ask_` tool and every `asks` target has a card and a directory, by test.
- Ten parallel consult calls against a cap of three start three runs.
- A live run returns the specialist's fresh word and the recorded tool offers match the two cards.
