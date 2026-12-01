# Changes, backups, incidents and rebuilding

Covers how schema changes meet running code, what a backup does and does not hold, what to do when something breaks or leaks, and how to rebuild everything from nothing. Use it when you write a migration, promote a release, plan backups, handle an incident or write a recovery runbook.

## Does a push apply migrations?

Find out, write the answer with the date it was read, and never assume.

- A host's deploy ships code and never touches the database, with no warning. Code calling a function production lacks fails on every affected page.
- A database provider's git integration may apply migrations on a push to the branch it tracks, racing the host's build.
- In both cases: read production's migration ledger before every promotion, and after the owner's go apply pending migrations with the CLI before the push, so the push finds nothing pending.

## The window between applying and deploying

After a migration is applied and before the new build is live, the old code calls the new schema. "Old code" is every build still serving: the app and each separately deployed runtime. Write every pending migration to survive that window.

- A replaced function keeps every parameter the deployed call passes, with defaults for new ones.
- A new refusal is keyed to a state no existing row can hold.
- A renamed or dropped column or table needs three steps: add the new beside the old and keep them in step (trigger or view); ship code using the new one to every runtime; drop the old in a later migration once all are live. A one-time copy is not enough, because writes during the window are lost. Or name the outage.
- A revoked grant is a drop too: add the new path, redeploy each consumer onto it one at a time, confirm each, then revoke.
- A contracting migration waits outside the migrations directory until every runtime has moved, because the next push applies everything inside it.
- Ask of every file: does it delete or rewrite data, and does the new code work before it is applied?

Name the window, anything that breaks inside it and any one-time data effect in the go/no-go, at every promotion with a migration once the product has users.

## Rolling back

Schema is forward-only. A previous deploy goes back only once it is known to run against the current schema. If a migration removed something the older build uses, a tested forward migration restores it first. A mistake is fixed by a compensating migration, never by editing an applied one. Build-time values need a rebuild to change.

State is read, never remembered: each environment's ledger is read for itself, and a count in a doc is a receipt for that moment.

## Data the product holds

- State the retention promised, where it is recorded on the row, and whether a job enforces it. Until the job exists, no screen and no legal page promises automatic deletion.
- Say what deleting a workspace cascades to and prove it in an integration fixture.
- Hold the minimum about people: identity provider ids for members, hashes for anonymous visitors. No stored emails, IP addresses, profile copies or message bodies in logs. List every table that holds something a person wrote, because the privacy page must name each and erasure must reach it.
- Deletion webhooks from the identity provider arrive before the first paying customer or first deletion request. Until then the doc says they are absent.

## Backups and restore

- Decide from a stated recovery point: how much data the product can afford to lose. Read the provider's actual posture rather than assuming it.
- Run a restore drill into an isolated project and record date and result. Until then write "not verified", never the provider's schedule as evidence.
- A database backup is not the system. Keep a table of what no backup holds, where each lives and how it comes back: box state and certificates, host and worker secrets (write-only, so recoverable only from operator files), the operator files themselves, irreplaceable keys, the identity provider's users and settings (the database holds only ids), DNS records and dashboard-only settings. Anything whose only copy is one machine or dashboard is a ranked risk with a backlog row.

## Incidents

- The health route reports configuration and database status and is what the uptime monitor probes. Every other runtime needs its own outside check, and a dead-man switch runs outside the system it watches (`/pm:measure-operate`).
- Say plainly when error tracking is not wired.
- Once there is more than one runtime, keep a symptom table: symptom, first look (read-only), usual causes. Write it while causes are fresh.
- List the panic buttons the code has: freeze the primary resource, rotate the database or identity secret, rotate the anonymous cookie secret (visitors become new, rows orphaned not lost), stop one worker, tighten edge limits.
- A leaked key follows the rotation order at once and is logged. If it is being used against you, revoke first and accept that every holder fails until updated. A secret that sat in a public variable during a build was served.

## The environment log

The last section of the environments doc: one row per environment event, dated, with refs, counts and the command that produced them. Events: a migration applied to production, a rotation, a hand-deployed runtime (with its commit), an incident. A release itself belongs in the plan and release history, not here.

## Rebuilding from nothing

Owed once the product runs more than its host builds. Writing it is the cheapest way to find what the repository cannot reproduce.

First section, read before anything: dashboard settings with no export, hand-made records (DNS, mail, rate rules), scripts kept elsewhere and what they did, vendor quirks found while building. Each gets a command in the repository or a backlog row.

Typical order, development first, production the same way with fresh generated values; each step is a log row:

1. Accounts, tools, branches, one operator checkout per environment.
2. Domain and DNS, with operator tokens scoped per environment.
3. Database project and schema, each reached by its own connection string, ledger read back.
4. Database logins, one per component, passwords generated locally and never printed.
5. Generated secrets, with off-machine copies of irreplaceable ones.
6. Identity provider instance, DNS, settings, billing.
7. The app on its host: sites, domains, variables marked secret, health route answering.
8. Every other runtime, in dependency order.
9. End-to-end check: health route, each runtime's status, one real path through each, inventory updated.

Each step records what it needs, the command and its success output, where its values go and how long it takes. Route to other runbooks rather than repeating them.

## How you can tell it worked

- Every promotion with a migration names its window and the ledger read before and after.
- A restore drill has a date and result, or the backup is labelled "not verified".
- A person who did not build it can rebuild a development environment from the runbook.
