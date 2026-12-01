# Choosing and operating an agent runtime

Purpose: choose how an agent runs after its card is agreed, and know what the wrapper around any runtime must own. The card is the same whichever runtime executes it; this file covers what changes.

Use it when: you pick a runtime for a new agent, move an agent between runtimes, or explain to the owner why a runtime was chosen. Details per runtime are in `references/runtime-direct-loop.md` and `references/runtime-packaged-toolkit.md` and `references/runtime-hosted-service.md`.

## The three shapes

| Shape | Loop | Tools | Host | Choose it when |
|---|---|---|---|---|
| **Direct loop** | Your service calls the model, runs the tools it asks for and repeats, in your own process | Exactly the wrapper's own list; nothing else exists | Any process that lives as long as a run, serverless included if its time limit covers the slowest run | Default, including for a new product |
| **Packaged toolkit** | A coding-agent engine runs as a subprocess per run | Its built-ins (restricted) plus yours | A long-lived host (container or machine), never a serverless function | The owner asks for it, the agent needs the engine's own tools (a shell, file tools over a working directory), or the product already runs it |
| **Hosted agent service** | The vendor runs the loop and keeps the conversation in a sandboxed session | Your tools answered by your app, plus optional hosted tools | Your app holds the stream open for the run | The owner asks for it or the agent needs a hosted sandbox to run code |

Speed is no reason to move: measured on the same one-tool question, the direct loop and the hosted service were within half a second of each other, and a packaged toolkit cost several times more per conversation because every request carried the engine's own prompt and tool definitions. Re-measure after any library upgrade; loop helpers in client libraries are often still beta.

## What the wrapper owns on every runtime

**The app owns the request lifecycle, the caller and storage. The agent owns reasoning and tool choice.** Whatever runtime executes the loop, the wrapper:

- builds the tool list on every request around the caller from the session (identity is never a parameter);
- validates each tool's input before it runs, and returns any non-planned exception to the model as one fixed sentence, because the library's default raw message can carry a host name, query or credential the model may repeat;
- checks turn and budget ceilings between responses, before running the tools the response asks for, so the tools of the response that crosses a limit never run (a library's own iteration cap that runs the last response's tools and then stops runs them for nothing);
- refuses a model missing from the price list before any call, since its cost and budget would be unknown;
- records run metadata (cost, duration, tokens, files read) for the card's limits and the live tests;
- reports a stop as an error with a reason (turn limit, budget, refusal, cut off), never as a clean answer.

## Request fields worth pinning (direct loop)

| Field | Why |
|---|---|
| Model | Pinned per product; changed only after the live tests pass on the new one |
| Maximum output | Room for reasoning plus the answer, but under the limit at which a non-streaming request is refused |
| Reasoning effort | Stated, not left to each model's default; tune per agent on the live tests (lower is cheaper and terser, higher reads more before answering) |
| Sampling, forced prefix, reasoning budget | Often refused or ignored on current models; steer from the instructions file and get a fixed shape from structured output or a tool |
| Server-side fallback | Where offered, a refusal that is a false positive re-runs on a fallback model inside the same call; a response served by an unpriced model is priced at the most expensive rates |
| System prompt | The instructions file is the whole prompt when no engine preset sits beneath it, so it carries role, rules and refusals itself; the skills list follows it, and the per-run caller context goes after the cache breakpoint so it never splits the cache |
| Caching | Cache the tools and the identical-for-every-caller system block; cache the conversation so far so each request in a run reads the previous one |
| Tools | The whole boundary; duplicate names refused |

**One model call is not an agent.** A feature that asks the model once and acts on a structured answer needs no wrapper and no loop. It keeps the rules that fit one call: the model pinned; a live run outside the gate before the model, prompt or schema changes, with its time and tokens recorded; a per-actor cost ceiling; code that checks every answer before anyone sees it. Caching does not carry over: calls minutes apart pay the write premium for an entry nobody reads.

## Directory layout

Each agent is a directory: its instructions file (its whole system prompt, the only instruction file), optionally its external-server configuration, knowledge files and agent-local skills. A directory runs under any wrapper unchanged. Keep instruction and knowledge files free of frontmatter so a developer's own tools do not register them as something else.

## Moving an agent between runtimes

The directory moves unchanged; the wrapper and its callers change. Re-read the instructions for anything an engine preset supplied (tone, refusals) and confirm on the live tests: without a preset, a model may write text before a tool call and repeat it after. Give the tools that only attach something to the reply (a link, a list the app draws) as closing tools (see the direct-loop file). Replace the engine's own cost figure with your price-list arithmetic, history-as-preamble with history-as-turns, and the engine's permission and path hooks with the wrapper's own confinement. Remove engine dependencies and long-lived-host requirements that no longer apply.

## Hosting rules

- Never the edge runtime: file tools read the disk, and a local external server is a child process.
- Include the agents' directories in the deployment's traced files, or they are missing at runtime.
- Authenticate with the product's own key; a developer's personal login also works locally and is never for a product other people use.
- Each run is a handful of network requests, not a process of its own; the limit is the vendor's rate limits and the host's request concurrency.

## How you can tell it worked

- The runtime choice is recorded with its reason, and the owner agreed to it after the card.
- A test shows the wrapper refuses an unpriced model, runs no tool from the response that crosses a ceiling, and hides raw exception text from the model.
- A moved agent passes the same live suite on the new runtime before the old wrapper is removed.
