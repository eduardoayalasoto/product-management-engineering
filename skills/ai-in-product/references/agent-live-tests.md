# Live tests for an embedded agent

Purpose: define the checks that run against the real model, why they stay outside the gate, and what each proves. A scripted test cannot show that instructions are followed; a live run can, at a cost.

Use it when: you release any agent, prompt, tool or model change, upgrade the runtime library, or answer "does the agent really do what its card says?". The gate-side tests are in `references/agent-tests.md`.

## Rules

- **Outside the gate, on purpose.** It calls the real model and costs money. It runs before any release that adds or changes an agent, its prompt, its tools or its model, and after a runtime library upgrade. A feature that calls the model once and acts on a structured answer is not an agent but keeps the same live run and cost ceiling.
- **Record the run in the coverage map** on the exact version, with the time and tokens of each call, and compare each card with the code (`/pm:quality-launch` holds the map's format).
- **Name the cheap models up front.** A cost guard that refuses an unnamed model turns every capability into "not exercised", which is the guard working.
- **The pass is the exit code plus a person's reading.** Explain every unhandled entry and read the output; "the model did not do the thing" is a re-run of that scenario, never a pass.
- **When the version of a tool the agent drives changed, run the full suite**, not a partial one.
- **Never use real people's data or production credentials.** Use test callers and development resources.

## The standard checks for every agent

1. **Every external server starts** and still offers every allowed tool (a renamed upstream tool fails here, not in production).
2. **The model is shown only its own tools:** the recorded request lists exactly the card's tools.
3. **It answers,** with a positive cost recorded.
4. **Its instructions are in force:** an instruction that exists only in the instructions file (a sign-off line, a refusal) is visible in the answer; if a skill carries the instruction, the file read shows the skill was loaded.
5. **A covered topic is answered from its knowledge file and cites it;** a topic the files do not cover is declined without inventing an answer.
6. **A hosted-service agent:** a second turn remembers the first, another owner gets no conversation, an abandoned tool call is recovered.

## Consultation check

The lead must retrieve a fresh code word that only the specialist can produce (generated per run so a lucky guess cannot pass). Recorded requests show exactly each agent's own tools, and for a hosted service the specialist's session is deleted afterwards while the lead's session keeps its owner and tools. Run several times (six of six is a reasonable bar) and record the median time and cost of the lead's and the specialist's runs.

## Reading a run

- A flake is recorded in the backlog at first appearance; do not cure it with a retry until green.
- A failure on the cheap model but not the pinned one is a finding about the instructions' robustness, not noise.
- A reply written twice after a tool call is the closing-tool signal (`references/runtime-direct-loop.md`).
- Every live run's date, model and library version go in the coverage map; they are evidence about those versions only.

## How you can tell it worked

- The live suite ran on the exact version of the last agent, prompt or model change, and its date, model, time and tokens are in the coverage map.
- A recorded request shows exactly the card's tools for the lead and for each specialist.
- A topic outside the knowledge files is declined, and the specialist's per-run code word reached the lead.
