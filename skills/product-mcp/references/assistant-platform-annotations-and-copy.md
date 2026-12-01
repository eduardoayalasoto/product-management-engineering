# Assistant platform listing: annotations, copy and the tests

Purpose: how to set tool hints, write names, descriptions and listing copy a review accepts, and which tests hold the listing's data rules.

Use it when: you annotate tools, write listing copy, or add the review's tests. Restricted data, replies and the privacy page are in `references/assistant-platform-data.md`.

## Annotations

Every tool sets read-only, destructive and open-world hints to explicit booleans. The values come from the server; a justification never changes them. An automated finding can be appealed in the portal.

| Hint | True | False |
|---|---|---|
| Read-only | It strictly fetches, looks up, lists, retrieves, computes or previews | It creates, updates or deletes, sends, posts, uploads, queues work, starts a job or writes logs |
| Destructive | Deletion, overwriting, cancellation, revoking access, a send or transaction that cannot be undone, even in only some modes, through default parameters or indirect side effects | Read-only tools, and only additive writes with no destructive or irreversible effect. Being able to undo an action does not by itself justify false |
| Open-world | Public or open-ended entities: posting publicly, publishing, messaging outside recipients, submitting forms, web search | A bounded private account, workspace or catalog, even hosted elsewhere. Connectivity alone does not decide it |

- **An irreversible effect is a tool of its own.** An automated check flagged a create that closed the user's previous room while declared non-destructive; it became a create that closes nothing and a separate destructive close.
- **Anything the public sees makes the tool open-world:** a close of a public room, or a pause a public status page reports.
- **A reopen is additive; a close is not:** the reopen can be non-destructive, the close stays destructive.
- **Annotations are not consent:** they do not grant permission or replace authorization, input validation or human confirmation; the host's own confirmation prompt is the one to use for irreversible operations.
- Keep one sentence per hint per tool ready (what is irreversible or public, and when): a platform page may still ask for it at submission.

## Names, descriptions and copy

- **Tool names:** unique plain verbs for what the tool does; no promotional or comparative words, jargon or opaque ids.
- **Descriptions** say what the tool does, when to use it, limits and side effects, and match schema and behavior; "do not use for" clauses keep negative cases silent. **No steering** anywhere the model reads (titles, annotations, instructions): nothing telling the model to prefer the plugin, trigger more broadly than the user's intent or disparage alternatives.
- **The listing:** a name that is not a generic dictionary word unless it is the brand; no "MCP", "server" or "plugin" after it; nothing implying the platform made or endorses it; no comparisons or unverifiable claims; trial or demo plugins are not accepted.
- **Money:** commerce is for physical goods only; a paid product's users sign in to the account they already pay for; the plugin may say a feature is not on the user's plan and link to an informational plans page, never show plans, start a subscription, promote an upgrade or link to checkout; no platform-only fees, no worse version of the website, no ads.
- **What may be listed at all:** something the platform cannot already do natively; suitable for general audiences, never aimed at young children; nothing on the platform's prohibited list (for example executing money transfers or trades); a plugin that mainly relays another company's service as a pass-through layer is not approved; a plugin with interface components needs its own domain, a content security policy allowing exactly the domains it fetches from, and an explanation per frame domain; every review case passes on each surface where it is offered.

## The tests that hold it

1. **The tool list as reviewed:** a snapshot of names, titles, descriptions, schemas, annotations, security declarations and instructions, so every change is a deliberate diff.
2. **No secret in the list:** no input whose name or description asks for a key, secret, password, token or code, and no reply leaf shaped like one.
3. **Replies allowlisted:** real-shaped fixtures through every tool, refusals included, every leaf in the disclosed set.
4. **The privacy page equals the disclosed set,** both ways.
5. **Annotations equal the decision table** in the product's docs, one row per tool with its reason.
6. **The metadata field accepted** on initialize and tool calls; for a surface without sign-in, discovery open and calls gated.
7. **The package pins:** the archive equals the folder, the review cases equal the evals' cases, the skill names exactly the served tools.

## How you can tell it worked

- Tests 1 to 7 exist and fail when a field, annotation, case or tool name changes without a deliberate diff.
- Annotations equal the decision table in the product's docs, one row per tool with its reason.
- No steering language appears in titles, annotations, instructions or listing copy.
