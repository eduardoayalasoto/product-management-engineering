# The routing table, working rules and keeping the file healthy

Purpose: how to write and keep the routing table of the entry file, the working rules every product file carries, and the passes that stop the file from rotting.
Use it when: you write or change routing rows, a rule was missed at its moment, you hold a release or mistake pass, or you add a document.

## Anatomy of a routing row

A three-column table: "When you are…" · "The rule that applies" · "Open".

| When you are… | The rule that applies | Open |
|---|---|---|
| **pushing a change that deploys** ("just push it" is this row) | A clean review round covering everything the push adds; the push closes it. Name back any open precondition rather than pushing past it | the review skill, the release procedure |

- **"When you are…"** is a moment in the words a user would use, or the action the agent is about to take. The aside names casual phrasing that would otherwise slip past.
- **"The rule that applies"** is the part easy to miss, one or two lines: the sentence that must be met now, not a summary of the file in the next column. It may be empty when the file is the whole point.
- **"Open"** names the file (and section) or skill to read before acting; several are fine, and a condition is fine.

Introduce the table with two sentences: at the start of every new task, find the moment you are in (several can hold) and open what its rows name before you act, even a file read earlier in the session; the rule column is the easy-to-miss part, the file holds the depth.

## Keying rows

- **One row per moment, not per document.** "Writing a query or a migration" and "touching environments or an incident" may open the same document; they are different moments with different traps.
- **Use the user's words and the agent's verbs** ("fixing a bug", "saying a stage is done", "adding a variable", "reading a document that disagrees with the code"), never a topic label.
- **Name the moment, not the area, when the trap is in the moment** (removing a git worktree that links to another checkout deserves its own row).
- **Name a code row's moment as a diff shows it** ("touching sign-in, roles or a permission" can be read off a diff; "being careful with data" cannot).
- **Bold the rows where a mistake is public or irreversible.**
- **Every rule placed in a document gets a row,** unless it lives in the file the agent is already editing when it applies.
- **File a rule at the fire point, not its topic home.** Put it in the chain of the task where it must change a decision; the topical file keeps the durable record and a pointer. A rule reachable only from the wrong task is unreachable (a rule governing a drafting decision, filed in a strategy file only strategy sessions load).
- **A new file rarely needs its own row;** it needs a reference from the right file in an existing chain.
- **Material with no moment** (worked examples, release history) is indexed in the documents' own catalog, never the router. The catalog says what each file holds and which wins when two disagree; it is not a second router.
- **Two ways to point:** rows naming several small operative files, or rows naming one entry file per task class that owns its own load sequence. Either way the root routes and never summarizes.

## Reading the table

The entry file tells the agent: classify the request before substantive work; read every matching row's files top to bottom as hard constraints; several rows matching means read all; no match but the task touches the knowledge means start at the documents index; reload at the start of each new task, after compaction and at session start; self-test: can I quote the rule that applies to what I am about to do?

## When a row failed

- **No row matched the moment:** add the row in the words the agent would have used.
- **A row matched but the agent acted before opening the file:** the rule column lacked the easy-to-miss sentence; put it there.
- **The row fired, the file was read, and the rule was still missed:** prose has lost; make it a check (`references/guardrails.md`).

Write the fix with its receipt.

## The two passes

**Manage the file without asking, except for removing a rule's text,** which is proposed.

- **Release pass:** read the file top to bottom at every release. Is it obsolete now that code exists (name the test or document line that holds it, then propose removal)? Does it belong in a document with a pointer? Is it needed every session or only in one area? What did this phase teach the next session? Then move the status out (at most three lines remain), move the release narrative to the history, run the orphan check and the budget check.
- **Mistake pass:** when a mistake's cause was something the file should have said, fix it in the moment with the receipt, then ask which row should have fired and whether it could be code.

## Progressive disclosure and filing without accretion

1. Every file in the knowledge layer is reachable through a chain from the router or the catalog; every tool is referenced from an index or the document that uses it; new files are routed when created.
2. Memory is not structure: a route or owner choice living only in memory is invisible to other builders and machines.
3. **Separate evidence from rules.** A file over about 200 lines mixing rules and data splits: rules stay where the router points; tables and postmortems move to an evidence file opened only when revisiting a rule.
4. **Accretion, not neglect, is the failure mode.** Default filing is evidence under an existing rule; a genuinely new rule is rare and usually replaces or generalizes one. Keep two lanes: judgement in principles that fit working memory, and mechanical checks as a short end pass that never grows judgement. A rule that has never caught anything is sediment unless it guards an irreversible or outward-facing step; put it to the owner. When a session starts to feel rule-bound, say so: that signals a consolidation pass.

## Orphan check

A script (or a by-hand sweep) starts at the entry files, follows every link, backticked path and import, and lists documents no chain reaches. Run it after adding documents, after any restructure, when you suspect a file is not discovered, and at every release. Route each orphan:

| Orphan | Route it from |
|---|---|
| A document holding a rule | A routing row keyed by its moment, or a link from the file that row opens |
| An evidence file | The rule file it supports |
| A case study or worked example | The documents' catalog |
| A tool or script | The tools index, or the document that tells the agent to run it |
| None of these | Propose retiring it to the owner (deleted, or moved to the history) |

A file nothing reaches is a rule nobody follows; routing it is the fix, noting it is not.

## How you can tell it worked

- After a mistake, the fix names the row that should have fired, or the check that now holds the rule.
- The orphan check lists nothing, and the budget check passes.
- A fresh session can quote, before acting, the rule that applies to what it is about to do.
