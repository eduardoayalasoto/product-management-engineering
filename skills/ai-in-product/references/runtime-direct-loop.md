# Operating a direct model-call loop

Purpose: the details of the default runtime: the tool boundary the wrapper builds, knowledge and skill tools, external-server tools, how a run ends, how cost is counted and what to measure.

Use it when: you write or change the wrapper, explain how a run stops or what it costs, or add knowledge, skills or external servers to an agent. The choice of runtime is in `references/runtime-choice.md`; consultations are in `references/agent-consultations.md`.

## The tool boundary

There is nothing to switch off: the model can call only what is in the list, and the loop answers any other name with an error result. The list is the caller's tools (built per request, identity never a parameter), knowledge tools (only when a knowledge folder exists), skill tools (only when the agent has skills) and external-server tools (only those an allowlist names).

Every tool is wrapped the same way: input validated against its schema before it runs (a bad input never reaches the tool and the model can read why and retry); a planned failure returns as an error result the model reads; any other exception returns as one fixed sentence, because left alone the library sends the raw message.

## Knowledge files and skills

- **Knowledge** gets three read-only tools: list (every regular file, hidden files and links left out), search (lines containing any query word, case-insensitive, best first, capped near forty), read (one file, size-capped near a quarter megabyte, by path). Every path is resolved through the real path and compared with the resolved knowledge folder before anything is read, so parent references, absolute paths and links pointing out all fail; any path segment beginning with an environment-file name fails first. Record each file read, relative to the agent, because that list may reach the browser.
- **A small, stable knowledge set** can be pasted into the cached system prompt, one fewer round trip. Tools are the default because they scale and show what an answer drew on.
- **Skills are progressive disclosure done by the wrapper:** each skill's description is listed in the cached system prompt, a load tool returns its instructions and names its other files, a read tool is confined to that skill's folder. A skill here is text; nothing in it runs. Running code needs a vendor sandbox, which this wrapper does not use.

## External-server tools

The configuration file keeps one shape across runtimes so a directory moves unchanged: servers with a transport (local process or remote address), command or address, an environment block and an `allowedTools` list.

- The wrapper opens each server with a standard client, lists its tools, keeps only the allowlisted names and hands them to the loop. The model never talks to a server.
- **Secrets stay in the app.** Placeholders are expanded from the app's environment, and a missing variable fails by name before any server starts. A local server starts with a short allowlist of environment variables plus its own block, never the app's secrets; verify by having a test server print its environment.
- A server's own error output is discarded at runtime (it can carry what it was asked; logs hold ids, never bodies) and shown by a discovery script, which is the clue to a server that will not start.
- **Lifetime: one run.** Servers open before the run and close in a final step however it ends. A server started through a package runner costs a cold start every run (several seconds of a short run); an agent that answers often should get a pooled connection instead.
- Vendor-side remote server support needs a public address and sends the server's token to the vendor with every request; the in-app client keeps both in the app.
- A hosted code tool and a hosted search tool are never on at once for one agent.

## The run

Events: one text event per model response that has text, then done (with metadata: cost, duration, tokens, files read) or error with a subtype (turn limit, budget, refusal, cut off, and so on). Keep one set of subtype names across wrappers so a caller reads all.

| Step | Behavior |
|---|---|
| Ceilings | Checked after each response. When a response asks for tools and the run already used its maximum responses or its cost reached the budget, leave the loop: the tools never run. A response that crosses a ceiling but answers is kept as the answer |
| Cost | Price each response by the model that served it: cache writes at a premium over input, cache reads at a small fraction of it, reasoning billed as output and already inside the output count. Some models have a second rate above a large prompt size |
| Tokens | Every token read (cached or not) and written |
| Closing tools | Names the tools that only attach something to the reply (a link, a list the app draws). When a response that has text calls nothing but those, run them and end the run, with no further request. Without it the model is asked again after the call and sometimes writes its whole reply a second time; an instruction or a tool-result line asking it not to only partly helped in measurement. A closing tool called before any text, or beside another tool, does not end the run; ceilings do not apply to a closing call |
| Ends | Normal stop is done; refusal, cut off and anything else are errors with the stop reason. A request that still fails after the library's retries throws, and the caller reports it |
| Leaving early | A caller that stops reading ends the generator at its next event and the servers close; a request in flight finishes first |

**Wire format:** server-sent events carrying text, then done with agent and metadata, or error with agent. A client reads the stream in chunks, splits on blank lines and dispatches each event. Token streaming is one option away (stream each iteration and forward text deltas) but changes what a caller that joins chunks expects; keep per-response events unless a screen needs the tokens.

## What to measure when you build or upgrade

Record, per runtime version and model: parallel tool calls in one response; cache write on the first request and reads after; that leaving the loop after a tool request leaves the tools unrun; that a thrown exception reaches the model as raw text without the guard; that history as turns answers a question about an earlier turn; a knowledge answer's time and cost on the pinned model and a cheaper one; a skill whose instruction exists only in its file being followed; external-server tools exposing only the allowlisted names and its cold-start share of the time; and the closing-tool effect on a reply written twice. Re-measure after any library or model change; the numbers are evidence about a version, not about the technique.

## How you can tell it worked

- A test fails when the exception guard, a ceiling, path resolution, the environment-file rule, the hidden-file filter or the closing branch is removed.
- A live run shows an external server exposing only its allowlisted tools and a started local server showing no app secret.
- Cost in the run metadata equals the wrapper's arithmetic for a scripted response with known usage.
