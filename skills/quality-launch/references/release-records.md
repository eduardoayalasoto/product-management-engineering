# Release records and the documentation checks

Purpose: define the records a product keeps around releases, the format of the release history, and how to use the check modes without overwriting records that are maintained with each change.

Use it when: you set up the records for a product, write a release history entry, or an audit recommends rewriting a document or the coverage map.

## The records

Use these meanings even when the product names the records differently.

| Record | Holds |
|---|---|
| Plan | Phases of stages, each stage with a done-when, phase preview status and the one current status |
| Backlog | Deferred work, each with its reason and the trigger that reopens it |
| Coverage map | What was verified, by which run (`references/coverage-map.md`) |
| Integrations record | Each provider's dashboard configuration, with screenshots |
| Environments record | Which deployment uses which data store, identity instance and keys, plus a dated event log |
| Release history | One dated section per release, never rewritten |

Suggested script names, shared with the test harness: `gate`, `smoke -- <address>`, `visual` and `agents:live`. Use the product's own names.

## The plan carries status; the history carries the story

- **Status is written in one place: the plan.** At each release the previous release's narrative moves out of it into the release history, and finished stage briefs move into the history too, so the status never grows.
- **The environments record's log** holds only the environment events a release caused (a data change applied to production, a rotation, each runtime deployed outside the push, with its source version), never the release itself.

## The release history entry

One section per release, newest first, headed with the release tag so other documents can link to it.

- **Shipped:** what users received, in a sentence or two.
- **Data:** changes applied to production, how, with the target, and any window where deployed code met the new schema.
- **Rounds and gates:** what the independent review and the gate found, what was fixed and what was accepted, with its backlog entry.
- **Rules it taught:** each already moved into the assistant instructions or the documents; name it with a pointer rather than restating it.
- **Evidence:** the coverage-map section that records the runs.

**A receipt, not a summary:** dated, with references, never rewritten. A correction goes in as a dated correction beside the sentence it corrects. The history exists so a session that needs the story goes looking for it, and a session that does not never pays for it.

## Checks for records maintained during the change

When documents are written with each change and the coverage evidence belongs to whoever ran the gate, use the documentation tooling only for three things:

- the document definitions in `references/shipping-artifacts.md`;
- the security and performance audits (`references/static-audit.md`);
- the **check modes** of `references/document-app.md` and `references/derive-tests.md`, which write nothing and list every disagreement among documents, coverage and code.

**For records maintained with changes, decline an audit's recommendation to rewrite them.** The writing modes of document-app and derive-tests rewrite documents and coverage from code, and the ship check also rewrites assistant instructions and runs its own review. If the owner explicitly names one, explain what it would overwrite and offer the release path above before running it.

- Fix each mismatch a check lists before the go, on the side the owner picks. Record a check the owner declined as declined; if both are declined, the box rests on the change's documents, the coverage evidence and the phrase search, and the go message says "checks declined: no mismatch list".
- **A stale document is never deferred.** When a release changes a state every document describes, search every document for the old-state phrases and fix them in one pass.
- Audit reports are written to a git-ignored reports folder: a security report does not belong in the repository's history.
- `scripts/coverage_check.py` is a mechanical first pass of the coverage-map check (`references/scripts.md`).

## How you can tell it worked

- The plan holds one current status and no old narrative; the history holds one section per release in the format above.
- Every check the release ran or declined is recorded as such, and no writing mode ran over a maintained record unasked.
- A correction in the history is dated and sits beside the sentence it corrects.
