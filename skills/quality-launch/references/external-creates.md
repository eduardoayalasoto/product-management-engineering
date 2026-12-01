# Recovery for non-idempotent external creates

Purpose: make every write to an outside system safe to rerun after a crash or a lost reply, when the outside system gives no idempotency guarantee. This class was the largest source of serious findings in review series for tools that write to external services.

Use it when: a change creates objects in a system you do not control, before it goes to its first review. It assumes one worker runs a given operation at a time; several workers need a claim first.

## Map every external write first

For each external write, put the durable state before and after it in a step table, and record what a rerun does after a crash at each point.

| External write | Durable state before | Durable state after | What a rerun does |
|---|---|---|---|
| Create an object | Intent record with a unique lookup tag that the create writes into the object | The outside identifier, saved once known | After the intent is saved and before the identifier is saved, look up the tag. After the identifier is saved, continue from that record. |

## Rules

- **Treat a create as refused only when the interface documents that nothing was created.** A timeout, a server error, or a conflict answer that can mean the object exists leaves the result unknown.
- **When the result is unknown, look up the tag the create wrote.** If found, record the identifier and resume. If absent, hold the operation for a person and keep it from creating again while the result is unknown.
- **Commit one fault-injection test per crash point with the code.** Example: let the server create the object, lose the reply, and prove a rerun finds the tagged object with one create call in total.
- **Fix the class, not the path.** Patching individual paths kept exposing failures on adjacent paths; the table above is the class fix.
- **Take an irreversible identifier only after every fallible step has passed once** (`references/test-rules-reading-runs.md`).

## Reviewer prompt

When reviewing such a change, ask: for each external write, what exists outside after a crash between the write and the saved identifier, and which line of the table says what the rerun does?

## How you can tell it worked

- Every external write has a row in the step table, reviewed before the first review round.
- Each crash point has a committed fault-injection test, including the lost-reply case with a single create call.
- A rerun after a simulated crash produces no duplicate object and no stuck intent.
