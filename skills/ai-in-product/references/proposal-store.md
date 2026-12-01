# The proposal store and confirm flow, as a contract

Purpose: specify what stores proposals for confirm cards, so any data store and language can implement it and a contract test can hold every implementation to the same behavior.

Use it when: you implement or review proposal tools, the confirm route, or the storage behind them. The user-facing rules are in `/pm:ai-in-product` (the confirm card section).

## One definition per action

Write each action once, for preparing and for the click:

- a **name** and a description for the model;
- an **input shape** that parses to itself, because the click parses the saved arguments again (a transform belongs in prepare and run, not the shape);
- a **subject**: the thing acted on (default: a hash of the arguments; name it where reworded arguments mean the same act);
- **prepare(input, caller)**: reads only, checks the caller may act, throws a refusal when ineligible, returns the title, lines and button words for the card;
- **run(input, caller, idempotency key)**: checks again, then acts, and returns a sentence for the status tool.

Where the terms can change between card and click, show the agent a revision, take it as an argument and refuse a stale one. One list of tools per agent is read by both the route and the card test, so they cannot disagree.

## The stored record

| Field | Meaning |
|---|---|
| id | Random; what a click approves |
| owner | The person; an opaque id |
| scope | The conversation id, or the agent's name where there is one chat; the same value in the tools, the stream and the page load |
| action, subject | Which act, on what |
| args, card | The parsed arguments and the card as shown |
| state | pending, running, done, refused, failed, dismissed |
| note | Outcome sentence |
| created, expires, consumed | Timestamps from the store's own clock |

## Behavior the store must have

1. **One open card per owner, action and subject.** Open means pending or running. Proposing the same thing again keeps its id and gets fresh time; changed arguments, a changed card or another chat retire the old id and issue a new one, so a click approves exactly what was shown. No row comes back while a clicked proposal for that subject has no recorded outcome, so the person cannot propose it again until someone closes it.
2. **Consuming is atomic.** One call moves a pending, unexpired proposal of that owner to running and returns its action and arguments; a racing second click gets nothing. When it does not succeed it says why: gone (dismissed or never existed), expired, or used.
3. **Another owner and an unknown id are indistinguishable.**
4. **Finishing records the outcome** (done, refused, failed) only for a running proposal.
5. **Expired and dismissed proposals cannot be used and do not block a new card.**
6. **Recent returns only the last ten** in that owner and scope, for the status tool and the card list.
7. The browser roles get no access to the table or functions; only the server does. The proposal functions run with the caller's privileges and an empty search path.

## The confirm route

- List by scope, confirm by id, dismiss by id. The click is its own request: consume, check permission and current state again, run, finish. Raise a refusal only for a failure that certainly did nothing; any other error leaves the proposal running and shows "Check before trying again" with no button. Log the proposal id, never the arguments.
- Refuse cross-site writes using fetch-metadata first and the origin header only as a fallback (an opaque origin from a no-referrer page must pass when the metadata says same-origin); cap request bytes without relying on the length header; reject extra fields.
- Confirming a foreign proposal looks exactly like confirming an unknown one.

## The stream around the run

After the model's run, always send the cards: text, lists, links, then confirm cards, even when the model never mentions one or the run throws (the cards come first, then the error is reported). An empty run still clears the card list. Ending the stream early closes the inner run. After a click or a dismissal, refresh the open cards.

## Contract tests every store implementation must pass

The same suite runs against the production store and an in-memory or embedded one: the same proposal refreshes its id while changed arguments or a changed card retire it; owner, action and subject keep their own slots and a new chat takes the card; the same click can claim a row only once, including in a race; another owner and an unknown id are indistinguishable; expired and dismissed proposals are unusable and do not block a new card; recent returns only the last ten in its owner and scope.

Flow tests on top: propose only stores a card, and racing clicks act once with the idempotency key; a refusal at prepare stores nothing; permission lost before the click gives a refusal without acting; confirmation reparses saved arguments before it can act; input that a second parse would change is refused before a card exists; an action error may have acted, so it stays unresolved and cannot be proposed again; a throwing run still ends with the cards; the confirm route rejects cross-site writes and accepts same-origin with an opaque origin.

## How you can tell it worked

- The same contract suite passes on the real store and a lightweight one.
- Two racing clicks run the action once, and a click after the caller lost permission changes nothing.
- A crash inside run leaves the proposal running with no button, and the person cannot propose the same subject again until it is closed.
