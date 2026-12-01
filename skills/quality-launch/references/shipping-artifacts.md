# Shipping artifacts

Purpose: define the small set of documents that make a built product reviewable by someone who has never seen it, so that audits and tests have a recorded intent to compare against.

Use it when: you hand a product off, prepare it for review or audit, or find that nobody can say who may do what, where secrets live, or what is tested. Reverse-engineer them with `references/document-app.md`; check them with `references/intended-vs-implemented.md`.

## Locations and names: the project's setup wins

The names below are defaults. Before writing, look for the project's own conventions: its agent or contributor instructions, an existing docs folder, existing documents covering the same subject under any name, an existing test coverage map, and a reports folder. Follow what you find, update the existing equivalent instead of creating a parallel file, and keep its naming and date conventions. Use the defaults only where nothing exists: documents in a documentation folder, reports in a reports folder. Say which you did.

Never create a file whose name differs from an existing one only by letter case; on some systems it overwrites the existing file. Do not add an "updated" date line if the file history is the source of truth.

## Organization

A small core plus conditional documents. A capability that does not exist gets one line in the architecture document ("No scheduled work, so no scheduled-work document"), not an empty file. Keep each document short, table-heavy and specific to this system: an accurate map, not a clean bill of health. Documents describe what is built now; change history belongs in a log or release history.

## Core documents

| Document | Purpose | Required contents |
|---|---|---|
| Architecture | Root document: what the system is and how it hangs together | Product overview and assumptions; stack; how identity, sessions and claims flow; trust boundaries; short list of known risks each tied to where it appears; index of every other document |
| Flows | Journeys where permissions and side effects are exercised | Per flow: actor, precondition, success outcome; step sequence across screen, server, data, jobs, providers, automations; the access check at each protected step and the expected denial; trust-boundary crossings; state changes and side effects (writes, queued messages, outbound calls). Only flows touching permissions, data integrity, external effects, money, privacy or operations |
| Permissions | Who may do what and where it is enforced | Roles and claims; where scope is derived; a matrix of resource by operation by role; which data stores rely on built-in row-level rules and which rely on code checks |
| Variables | Configuration and secrets mapped to risk | Table: name, used by, scope (server or client), source, rotation, risk; confirmation that no secret ships to the client; pre-launch checklist |
| Coverage map | What is verified today, what is proposed, what is not covered | Three separate sections (existing, proposed, gaps) so it cannot read falsely green; each row: rule, expected behavior including the denial, evidence, status (existing, proposed, none); the gate the project requires. Produced with `references/derive-tests.md` |

## Conditional documents (only when the capability exists)

| Document | When | Contents |
|---|---|---|
| Messaging | The product sends automated or transactional messages | Queue to processor to provider path; templates and their variables; retry and backoff; where to look when a send fails |
| Scheduled work | Jobs or background tasks exist | Inventory: job, schedule, function, secrets, limits, retry; how each stays idempotent; how internal calls authenticate; where to see last runs |
| Previews and discoverability | Public, indexable or bot-facing pages exist | Approach; table of route, needs discoverability, public data only; how dynamic metadata is sanitized; bot versus human routing |
| Automation | The product embeds automated agents, workflows, tool calls or webhooks | Per automation, a card: trigger, owner, automatic or approved; inputs it may read; exact tools it may call (the tool surface is itself a hard guardrail); what is steered by instructions versus enforced elsewhere; output contract and failure handling; what the app owns versus what the automation only suggests; controls (approval gates, audit trail, rate limits, retries, kill switch). Written before the automation is built and updated with every change to a tool, instruction or limit. The highest-risk surface |

## Rules

- Index every produced document in the architecture document.
- Keep examples and finished templates out of system documents; they describe this system, not the method.
- Keep operating instructions for people or assistants working on the system separate from the system documentation; those are derived from these documents.
- Every change updates the lines it made false; if a document disagrees with code you did not change, say so and let the owner decide which side moves.

## How you can tell it worked

- A reviewer who has never seen the product can answer from the documents alone who may do what, where each secret lives and what is tested.
- Each document agrees with the system as built; conditional documents exist only where the capability exists, with the absence of others recorded in one line.
- The architecture document indexes every other document.
- No file was created in a location or under a name that conflicts with the project's own conventions.
