# The project entry file for people and agents

Purpose: a pattern for the single file every collaborator, human or AI agent, reads first: what the owner chose, where the documents are, and what to open for each kind of task.
Use it when: you start a product, hand it to a new person or agent, restructure scattered instructions, or an agent ignored a rule it had.

## Principle

A rule is only met if the reader meets it at the moment it applies. The entry file **routes**: it carries what every session needs and points to depth elsewhere. A summary of a document inside the entry file is a second copy that goes stale; carry one sentence and a pointer instead.

```
entry file (read every time)      routes; holds only what every session needs
 └ routing rows: "when you are…"  the rule easy to miss, and what to open
    └ working documents           procedure, depth, templates
       └ evidence                 logs, decisions, receipts
```

## What the entry file holds

1. **Owner choices, once, dated, in their words:** language and voice, who approves what, what needs a go, review bar, who reviews, what is out of scope. Precedence when sources differ: current owner instruction, then this file, then personal defaults, then skill defaults.
2. **A documents index:** each living document (single source of truth, registers, plan, decision log), its owner role and its path. One living document per topic.
3. **Routing rows** (below).
4. **Allowed paths and limits:** where edits are allowed, what is read-only, what tools or channels are off limits.
5. **Status in at most three lines:** current stage, what is delivered, what waits on whom. Narrative goes to the log.

## Routing rows

| When you are... | The rule that applies | Open |
|---|---|---|
| writing a message to the sponsor or client | Draft only; no figures in executive messages; cause before impact | communication plan, voice rules |
| recording a risk | Cause, event, effect; owner and review date | risk register |
| changing the plan | Update every derived piece | records skill, propagation list |
| reading a document that disagrees with another | Report both; the owner chooses | decision log |
| saying a milestone is done | Evidence you saw, not a status | acceptance criteria, approvals record |

- Key rows by the moment, in the words a person would use, not by topic label.
- Put in the rule column only the part easy to miss, one or two lines.
- Several rows can hold at once: open every one that matches, and reopen at the start of each task.
- Every file must be reachable from the entry file the day it is created; check for orphans at each release of the document set.

## Maintenance

- **Cite the failure before adding a rule:** date and what happened. A rule without a receipt is an opinion.
- **One in, one out:** tighten or replace before adding. Only the owner removes a rule's text; propose it instead.
- **Read it top to bottom at each milestone:** is anything obsolete, duplicated, or needed only in one area (move it to that row)?
- **Prose or check:** if compliance depends on memory at the decisive moment, make it a check (`references/guardrails.md`).
- **Verify it loads:** after changing it, ask a fresh session to quote a rule only this file holds.
- Keep one master file. If a tool also reads a second instruction file, make the second one point to the first rather than diverge.

## How you can tell it worked

- A fresh collaborator given only this file finds the right document for each task through a routing row.
- Every rule carries a date and a reason, and every document is reachable from the index.
- Status occupies at most three lines and no narrative.
