# Operating a hosted agent service

Purpose: sessions, one turn, unanswered calls, deletion, spend, hosted tools, the chat screen and limits for a runtime where the vendor keeps the conversation.

Use it when: the owner asked for a hosted service or the agent needs a hosted sandbox to run code. The default and the shared contract are in `references/runtime-choice.md`.

## Hosted service: the session and one turn

One base agent and one environment per workspace, made by a setup script that edits no file and deletes nothing (a new base agent starts over, so old conversations answer not found; archiving is permanent and never scripted). Each conversation overrides the agent with its model, system prompt, tools, empty server and skill lists, an environment id (required even with no hosted tool), a spend limit and metadata naming owner, agent and app (an opaque id, never an email).

- The system prompt is the instructions, the skills list, then caller context. An open session's system prompt cannot change; facts about the caller sent later as system messages were disowned by the model, so they go in the prompt at creation.
- Ownership is checked from the listed sessions' metadata, so no ownership table is needed. A client cannot write the agent's side. Unknown ids answer not found and malformed ones answer bad request, so the route checks the shape first.
- **One turn:** open the event stream (asking for message deltas), then send the user message, in that order or the first events are missed. Ignore the stream until the accepted event's id appears, since it also carries earlier turns and other listeners' turns; another user message following yours ends your turn. Previews open on a start event and fill from deltas matched by event id; deltas can stop early, so yield the part of the final message not yet shown. Each message after the first starts a new paragraph. Custom tool-use events carry id, name and input; the platform does not check input against the schema, so your validation does. Answer with a tool-result event (a duplicate or one for an interrupted call is harmless, so a retry is safe; a message is never retried by the library, since one already accepted would run twice). An idle status requiring action waits for results; any other stop ends the turn. Close the stream on every way out and interrupt on a timeout, the turn limit, an abandoned request or an unpostable result.
- Validate, dispatch and check ownership in the app rather than through the library's own session loop, which passed raw exception text to the model, left an unknown tool unanswered and ended silently on a missing session. Posting each result as soon as its tool finishes also halved the time of parallel tools.
- **A call nobody answered:** a crash between a tool call and its result leaves the session waiting, and the next message is refused. Send an interrupt alone, then the message every few hundred milliseconds up to a limit; an interrupt and message in one send are refused. The tool may therefore run twice (two listeners on one session also ran a call twice), so tools must be safe to repeat.
- **Deleting:** a running session cannot be deleted; interrupt and retry on the same cadence. A session waiting for a local tool deletes at once. A cleanup helper lists every session of the base agent, archived ones included, and keeps the owner's.
- **Usage and spend:** the cap counts the whole conversation in whole currency cents, is checked between model requests (one long answer can overshoot it), and when spent the next message is refused; report both as the budget error and start a new conversation. The session's usage object carries tokens and list cost, so no price table is needed. No money cap covers one message in an open conversation; an agent whose card needs one belongs on another runtime. Sessions also bill by running hour, and searches by count.

## Hosted tools, off by default

Enable code or search for one agent, never both: code that can reach the network is a way out for data, so the wrapper refuses the pair. List the tool on the card as a wrapper row.

- Code runs in a sandbox with no network, hosts, servers or package managers; put no credential or app file in it.
- Search reaches only hosts you name (bare names), through its own environment; with none named it refuses. Keep search off for an agent that sees a person's private data, because the query leaves.
- After removing a hosted tool, start new conversations: an open one keeps what it started with.

## The chat screen and limits

- **Keep your own copy of each conversation as the person saw it, with its session id;** the vendor's copy is the agent's working state. Keep the id beside the conversation and send only the new message so the client cannot forge an earlier turn.
- Calls: list agents for the picker; stream one turn (no id starts a conversation); read the transcript; delete (interrupt first, and delete the app's copy too).
- Read the session id, then text chunks, then one last event (done or error); where the agent proposes, also cards, so read until the stream closes. Reload the transcript after a disconnect and on page load; it holds no links or cards the app drew. Send one message at a time per conversation. Render output as text or sanitized markdown.
- **A conversation keeps the instructions, tools and budget it started with.** What the runtime leaves out stays out: reconnecting, polling, webhooks, remote servers, vaults, uploaded skills, memory, native multi-agent rosters and schedules.
- **The app's limits cannot stop what is already running:** a started local tool finishes after a timeout and a hosted call can start before the app sees it.
- **Before it leaves a developer's machine:** a per-person limit on new conversations and messages; deletion on request and when the account closes (both copies, stopping new messages first); say on the privacy page where each copy lives (`/pm:legal-privacy`); log ids, never content; prove a full run streams on the real host with a slow tool and a closed tab, including the agents' files in the deployment.

## How you can tell it worked

- An abandoned tool call is recovered by the next message and a second turn remembers the first; another owner gets not found.
- A spent budget ends the conversation with the budget error, and deletion removes both copies.
- Code and search tools are never enabled together for one agent.
