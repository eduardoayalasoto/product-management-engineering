# Writing the project entry file so rules get met

Purpose: the full method for the file every session of a human or AI agent reads first: its shape, its two sections, how to make sure it loads, what goes where, budgets, and how to write a rule. Complements the short pattern in `references/project-instructions.md`.
Use it when: you create or restructure the entry file, add a rule ("remember this"), or an agent ignored a rule it had.

## Principle

**Meet each rule at the moment it applies.** A rule written down is not yet a rule an agent follows. Three habits: the entry file routes and the depth lives where the moment sends you; a rule that depends on memory at a decisive moment becomes a check, not a sentence (`references/guardrails.md`); the file is maintained at every release and every mistake is fixed in it with its receipt.

## The shape: a chain, not a manual

```
entry file (read every session)    routes; holds only what every session needs
 └ routing rows: "when you are…"   the rule easy to miss, and what to open
    └ working documents            procedure, depth, gotchas
       └ evidence                  receipts, tables, postmortems
```

- **Route, do not summarize.** A summary of a document in the entry file is a second copy that drifts. Carry the one sentence that must be met at the moment and its pointer.
- **No procedure appears in two layers;** the upper copy is wrong within a month.
- **Every file is reachable from the entry file the day it is created** (`references/agent-instructions-router.md`, orphan check).

## The entry file: two sections

A short preamble explains the sections and tells the reader to find the moment in the routing table before starting.

- **Section 1, how we build (reusable):** ownership and access, threat model, stack and its choices, testing and delivery, working rules, the routing table, file maintenance. The next product reuses it; only the owner's choices and the inventory of installed packs change.
- **Section 2, this product (replaced per product):** what it is, users, shape, who can do what, scope, data constraints and at most three lines of status.
- **Section 1 wins on mechanics, Section 2 on product.** What neither says follows skill defaults; where those are silent too, decide and say so in the summary. When a library's default conflicts with the file, the file wins.

**Record the owner's departures from defaults once, dated and in their words.** Product choices sit in a short section beside testing and working rules; choices for every product go in the owner's personal instructions. Record: model or builder and reviewer and fallback, review bar, what requires a go, design taste, voice.

**Precedence:** current owner instruction, then the product entry file, then personal instructions, then skill defaults.

**Every reviewer has a fallback, never "none".** "A model never reviews its own family's work" becomes "prefer another family; use a fresh session of the builder's family when no other can run".

**Graduate standing choices to the file immediately.** An agent's memory does not reach another vendor's builder or reviewer or the next machine.

**After installing capability packs, record choices, a documents index and their routing rows once.** For existing code, read every installed skill that touches it against the code and add the missing tests the skills name.

## Make sure it loads

**Keep one master file and verify every agent reads it.** A file that did not load fails silently.

- Keep no second instruction file, or make its first line import the master. Some tools stop reading the master when a second file exists without that import.
- Tools and frameworks may append to or generate these files; turn that off, or accept only a generated file that just imports the master. Anything else is a second, unowned instruction file.
- **Respect each tool's context budget:** some read only the first part of the file (for example 32 KiB). Put must-follow rules first, or raise the limit in the tool's configuration; name sections beyond the budget in builder briefs. A word budget alone does not hold a byte limit.
- **After changing the file, ask a fresh session to quote a rule only this file holds.**

## Where each thing goes

| What | Where it lives |
|---|---|
| Needed every session, with no trigger that would send the reader looking | The entry file, Section 1 or 2 |
| Needed only when touching one area | That area's document, opened by its routing row and re-read at the start of every task that touches it |
| Reusable method | The installed skill; product documents, checks and automation stay in the product's repository |
| Product procedures and gotchas | The document the row opens; a procedure run by hand a second time becomes a script, its command in the matching row |
| Receipts, data tables, postmortems behind a rule | An evidence file, opened only when revisiting the rule |
| Current status | The plan; at most three lines in the entry file |
| What a release shipped and what its rounds found | The release history (one dated section per release, never rewritten) |
| A decision that had options | The decision log (options, choice, who, why, date) |
| Installed packs | The entry file: each agent and its packs; never assume another agent loads the coordinator's install |
| Deferred work | The backlog, each item with its reason and reopen trigger |
| A behaviour correction from one conversation | Memory, until it graduates (`references/agent-instructions-rules.md`) |
| What is true of one product only | That product's repository, never a shared skill |
| A rule whose compliance depends on memory at the decisive moment | A test, script or required argument |

## Always-on rules: an admission test and a cap

Most rules wait for their routing row. A short always-on list holds the exceptions ("before spawning any subagent, set its model explicitly"). An entry must pass every test:

- it fires after the task is classified, so no routing row would catch it;
- missing it does material harm;
- there is evidence it was missed repeatedly;
- it fits in two lines;
- nothing mechanical can enforce it (if something can, it becomes code).

**Cap the list (ten worked); a new entry replaces one.** Entries route; they do not summarize.

## Budgets, prose versus code, writing a rule

Each instruction file has a word budget held by a check; a rule that depends on memory becomes a check; every rule has a receipt. The full discipline and the working rules are in `references/agent-instructions-rules.md`.

## How you can tell it worked

- A fresh session given only the entry file meets each rule at the moment it applies, because a routing row sent it there.
- Every rule carries a date and reason, and every rule that depends on memory is held by a check.
- The file is within its budget and its status is at most three lines.
