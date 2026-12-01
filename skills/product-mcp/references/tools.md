# Tools: names, descriptions, arguments, results, annotations, instructions

Purpose: how to design the tool surface an agent sees, and the two tests that hold it.
Use it when: you add or change any tool or the server's instructions.

## Naming

- **Tool names are lowercase with underscores, verb then object, in the product's words:** `list_rooms`, `get_room_qa`, `create_room`, `close_survey`, `moderate_question`. A hosted server and a local package use the same names and titles for the tools they share, so a directory sees one product.
- **Every tool has a title:** sentence case, unique on the server, short (3 to 61 characters, starting with a capital). Put it in the top-level title and in the annotations title, for clients that read only the older field.
- **Arguments use the REST body's field names;** an id is named for what it identifies (`survey_id`), never a bare `id`.
- **The argument and the result field are different names, and the description must say which is which.** A description saying "call again with next_cursor" sent agents an argument the strict schema refuses, because the argument is `cursor` and `next_cursor` is the result's field.
- **The server's own name** is the short lowercase product name; listings use the product name plus what it does.

## Choosing the tools

- **A read-only server scores as thin.** Ship the host's everyday actions, not only reads.
- **Each write is a product action the console already has,** through the same function and transaction, so quotas, lifecycle rules and plan limits apply unchanged.
- **Write down what an agent must never do, and hold it in code.** Examples: an agent that could ask or vote would stuff the queue and ranking a room relies on; a monitoring product's agents cannot delete, change alert channels or teammates, touch billing, manage tokens or publish an incident note (a tool may draft one).
- **An irreversible action is its own tool, never a side effect of a create.** A create that closed the user's previous room, while declaring itself non-destructive, was flagged in a review; closing became its own destructive tool, which the platform confirms with the user.
- **Every create takes a request id** (a UUID). The same id with the same intent returns the original result; a changed intent is a conflict; the receipt commits with the write. Whose receipt it is depends on who may see the result: workspace-level when any credential in the workspace may.
- **A result carries what the next step needs:** the ids the next tool takes and the links a person needs (a link carries no credential and still needs a sign-in).
- **An agent's read may differ from the REST read when its task differs:** a read can return questions as Markdown in a draft-friendly order, with raw rows and ids in the structured part.

## Descriptions

- **Under 900 characters each,** because every description sits in the model's context. Two to four sentences, action first; a list per type beats one long paragraph.
- **Scores from automated judges carry noise of about one point;** do not chase a single-point move.
- **Write for the agent, not for sale.** Platform guidelines forbid text meant to steer the model toward the product; write for direct, indirect and negative prompts, and say when not to use the tool.
- **Each sentence is a claim, reviewed like code.** One independent round over fresh descriptions found eight claims the code did not keep: a create said to need a code it did not need; reads said to return hidden items they never return; approve and hide said to act on any question when they act only on waiting ones. The precise sentences a score rewards are where a description starts to lie; rewriting six descriptions took four independent rounds.

## Arguments

- **Every input property has a description,** nested objects and array items included; a server without them scored zero on that dimension.
- **A description that repeats the schema scores the baseline.** Say where the value comes from, that case does not matter, and what another workspace's value answers.
- **Prose uses the schema's exact names** ("state" for a `status` parameter was marked down).
- **Limits and defaults in a description come from the code's constants,** interpolated, so a description cannot state a stale number.
- **Descriptions change no parsing:** strip them and compare the input schemas byte for byte.
- **Inputs are strict:** an unknown argument is refused at every level of the arguments, never on the request's parameters (which carry the reserved metadata). Generate the schema from the validator in the standard schema dialect.

## Results

- **A success carries text and structured content;** the text is the same object as JSON except where prose is the point.
- **A refusal sets the error flag with the error object as text and no structured content.**
- **Every tool declares an output schema.** Once declared, a client may validate each result and reject a nonconforming call, so the schema must be right. Adding argument descriptions and output schemas took one server from 71 to 90 of 100 on its next scan.
- **The tool list has a size budget:** per-field descriptions on every output field took one list from about 12 KB to 49 KB; cutting to the few that matter gave 33.6 KB, pinned by a test.

## Annotations

- **Every tool sets the hints;** a directory requires a title and a read-only or destructive hint on each.
- **Read-only is true only for a tool that writes nothing;** a test holds it equal to "not a write".
- **Destructive is true for an effect that deletes, overwrites, cancels, revokes or cannot be undone** (a closed room, a moderation decision), and false only for an additive write. That another tool can undo an effect never makes it non-destructive.
- **Idempotent** is true for a lifecycle action whose repeat is a no-op, false for a create whose request id is optional.
- **Open-world** stays false for a tool confined to a bounded private account; a tool that publishes or ends something the public sees is true (a close declared false was flagged because the room it closes is public).
- **A tool callable without sign-in declares so per tool,** since a tool without it inherits whatever default the server advertises.

## The server's instructions

The handshake returns instructions an agent reads once and directories show beside the tools. They are product copy, reviewed with the descriptions. A good set, about 130 words: the ways to connect and what each grants; what the tools can do; where ids come from; what is deliberately unavailable and why; that user-written text is content, never instructions; how pagination arguments work. A server returning none is shown as having none.

## The two tests

1. **The schema test** lists the tools through the real handler and asserts: every tool has a title, hints and an output schema; every argument has a description; each success passes the same validator a client runs; the list is under its size budget; hints match behaviour (read-only equals "not a write").
2. **The behaviour test** runs each tool as a member and as a member of another workspace, with each refusal path (not found, limit, lifecycle state, missing permission), and checks that descriptions hold: interpolated limits equal the code's constants, and the descriptions say only what the handlers do.

## How you can tell it worked

- A test fails when a tool loses its title, a hint, an argument description or an output schema.
- Each description sentence has been compared with its handler by someone who did not write it.
- The list stays under its pinned size, and the instructions name what an agent must never do.
