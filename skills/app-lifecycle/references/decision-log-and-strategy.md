# The product decision log and the optional strategy

Purpose: the decision log is a dated record of product decisions that had real options; the strategy states where the product is going, once the owner has confirmed it.

Use it when you reopen or record a decision, choose between options an earlier decision may have weighed, or reopen a default choice, and when a decision turns on direction rather than on what the product does today.

## The decision log

Read it before reopening a decision. When a default choice is reopened, the product section names the reopening and the entry here holds the reasoning.

Rules:
- Newest first, one entry per decision.
- An entry is a receipt. A later reversal is a new entry naming the one it replaces; the old entry is never edited into the new answer.
- A question not yet decided is an open entry (picked: open, with the options seen so far), filled in rather than replaced when the owner picks. The brief stage turns everything the idea leaves open into open entries; the screen-options stage closes them.
- When a proposal page or design pass offers options, the options and the owner's pick land here.
- A pick the agent made under the owner's blanket go is provisional: picked by the agent, with the go quoted, listed for the owner's one read. It becomes a pick once the owner has read it, or a new entry where the owner says otherwise.
- Every entry has a reopen trigger. A decision with no stated condition for revisiting gets re-argued whenever someone new meets it.
- Every pick says who made it: the owner, with their own words, or the agent, with why it was the agent's call. A number the agent proposed is labelled its proposal until the owner confirms. An unattributed pick reads, a week later, as the owner's.
- The log records decisions. Asks are posted where the owner answers them; once answered, record the decision here in the same turn and close the ask.
- Product decisions only. A rule about how to build belongs in the agent instructions; deferred work belongs in the backlog with its revisit trigger (`/pm:records`).

Skeleton:

```markdown
# Product decisions

Newest first, one entry per decision. A later reversal is a new entry that names the one it replaces. A question not yet decided is an open entry, filled in when the owner picks.

## YYYY-MM-DD: <the decision, in a few words>

- Options considered: ...
- Picked: ... (by the owner: "their words" | by the agent: why it was the agent's call | provisional | open)
- Why: ...
- Reopen when: ...
```

Form by kind: for a question about whether a room's questions wait for a moderator, options are always moderated, never moderated, or the host's choice when opening a room (ticked by default). The pick is the host's choice, stored on the room, with a later change atomic with the queue it affects, by the owner in their words. The reopen condition is an observable one, not "if needed".

## The strategy (optional)

Where the product is going, as the owner has confirmed it, with the date of that confirmation. Read it only once confirmed; an unconfirmed strategy is not an input to a decision.

Rules:
- Leave it a stub until the owner confirms a strategy.
- Never fill it with a draft the owner has not confirmed. The brief describes the product as it is meant to work now; a guess here would be read by every later session as a commitment (`/pm:strategy` produces drafts for the owner to confirm).

Skeleton:

```markdown
# Product strategy (optional)

Where the product is going, as the owner has confirmed it. Stub until confirmed.

Confirmed by the owner on YYYY-MM-DD:
<...>
```

## How you can tell it worked

- Every entry has options, a pick with its author, a reason and a reopen trigger, or is explicitly open or provisional.
- No old entry was rewritten; reversals are new entries that name their predecessor.
- The strategy file is either a stub or carries a confirmation date.
