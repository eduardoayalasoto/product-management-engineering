# The tool boundary, limits and release checks

Purpose: how an agent's powers are bounded in practice, how agents consult each other, and what to verify before an agent reaches real users.
Use it when: you wire an agent, explain its boundary to a stakeholder, or prepare it to leave a developer's machine.

## The request path

Screen, then a route that validates the body and requires the agent name to be on the list of agents people may talk to (specialists only other agents talk to are excluded), then the wrapper that reads only that agent's own directory, then the tool loop (the runtime sends the request, runs the tools the model asks for and repeats), then events streamed back. An agent is a directory with its instructions file as the whole system prompt, optionally knowledge files, agent-local skills and external-server configuration.

## Pin every layer with a test

1. **The tool list is the boundary.** The model can call only what the wrapper put in the list: the caller's own tools, file and skill tools when the directory has them, and the external-server tools its configuration allows. Nothing is built in: no shell, no web, no file system beyond these.
2. **Resolve every file path, links included, before permitting access.** File tools refuse anything outside the knowledge directory or the skill's own directory, and any file holding environment secrets.
3. **Keep unlisted external-server tools and app secrets outside.** A server's unlisted tools never reach the model; a local server process starts with a safe allowlist of environment variables plus its own, never the app's secrets.
4. **Refuse bad input and hide exception messages from the model.** A schema refuses bad input before the tool runs; any other exception reaches the model as one fixed sentence, because a raw message can carry a host name, query or credential the model may repeat.
5. **Check turn and budget limits between responses before running tools.** The tools of the response that crosses a limit never run.

## Consultations between agents

- A lead agent gets an `ask_<specialist>` tool built for each request. A consultation is a fresh run inside the lead's tool call: the specialist's instructions, an optional app-written context line, and one user message holding the lead's question; it runs with its own model, limits and tools for the same caller.
- A counter shared by all consultation tools for the message reserves a run before starting it, and each finished run records its cost.
- Only a non-empty finished answer reaches the lead as success; a cap refusal, an error or an empty answer reaches it as an error result.
- A specialist's card cannot list a consultation tool.
- Where a hosted agent service bills per conversation or per hour, one budget covers the whole conversation; say so in the card's limits.

## Knowledge and skills

- Knowledge gets three read-only tools: list files (regular files only, hidden files and links left out), search (lines containing any query word, best first, capped), read one file (size-capped). Record which files each answer drew on.
- A small, stable knowledge set can be pasted into the prompt instead (one fewer round trip); tools are the default because they scale and show what an answer used.
- Skills are progressive disclosure: descriptions listed in the prompt, a load tool returning the instructions, a read tool confined to the skill's directory. A skill here is text; nothing in it runs.

## External-server tools

Only tools a server's allowlist names reach the model. A hosted code tool and a hosted search tool are never on at the same time for one agent: code that can reach the network is a way out for data.

## History is a claim

If the client sends the conversation, it can forge earlier turns, the agent's own included. That is acceptable for a read-only agent, which can only be talked into saying something to the person forging it. Before any tool acts for the caller, keep the transcript on the server and stop reading it from the request, and keep your own copy of each conversation as the person saw it.

## Before it leaves a developer's machine

- **Host:** choose one whose time limit covers the slowest run; a local external-server process rules out edge-only runtimes.
- **Resolve the caller and cap cost before anyone but a developer can reach the route:** who they are, which workspace, which permission (`/pm:access-control`), a per-actor limit and a budget per run.
- **Run the live suite before releasing any agent, prompt or model change;** record the run in the coverage map; check each card against its code. A feature that calls the model once and acts on a structured answer is not an agent but keeps the same live run and cost ceiling.
- **Treat model output as untrusted text:** plain text or sanitized markdown on screen.
- **A running tool cannot be stopped by the app's limits:** a started local tool finishes after a timeout, and a hosted call can start before the app sees it; say so in the card.
- **Read the product's own instruction file before changing an agent** (`/pm:delegation`, project instructions): its rules on secrets, tests and release apply.

## How you can tell it worked

- Each of the five layers has a test that fails when its code is removed.
- A forged history or a foreign resource id in a request changes nothing the caller could not already do.
- The live suite ran against the real model before the last agent, prompt or model change and its date is in the coverage map.
