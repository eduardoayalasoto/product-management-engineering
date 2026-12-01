---
name: app-lifecycle
description: "Use when an AI-built product is moving toward or already in production: 'what stage are we in', 'what is next', 'set up production', adding a variable or secret, a migration that meets running code, sign-in or database setup, transactional email, backups, a leaked key, or retiring a component. Defines the stages from idea to live product with a done-when each, rules for separate environments, production-readiness references for data, identity and email, and the lifecycle after launch."
---

# App lifecycle

A product reaches production in stages, each finished by evidence, not a status line. This skill gives the stages, the rules that hold at every stage, and references for the parts that hurt when done late: environments, data, identity and email. The mechanisms are vendor-neutral; swap in your own hosting, database and identity provider.

## What binds, in order

1. **The owner decides what the product is.** The owner picks between options, approves design and legal text, and says go to a release. The agent proposes, builds and supplies evidence.
2. **Follow the product's plan.** These stages are defaults a plan may merge, split or reorder. Only the owner skips or defers one, and the plan records the decision and what brings it back. Design precedes any app screen; the front door never moves behind further feature phases.
3. **Read every stage through the product's own instructions**, above all its declared shape.
4. **Use these defaults until a recorded trigger reopens a choice.**

## Find the stage you are in

Start at the first stage whose done-when does not hold.

| # | Stage | Done when |
|---|---|---|
| 0 | Brief (optional) | The owner recognises the product in a short product section; open questions are open log entries |
| 1 | Screen options (optional) | Every decision the options cover has a pick |
| 2 | Design | The owner approves artboards; every raw value lives in design tokens |
| 3 | Screens on sample data | Sample data fills every screen behind the seams the real system will use; front-door screens exist; checks pass; the owner clicked through every state at phone and desktop width |
| 4 | Setup | The app boots on development keys: development identity instance, development database, test sign-in ready |
| 5 | First real slice | Two members of different workspaces cannot see each other's data; each journey has an end-to-end test; core docs describe the slice |
| 6 | Browser proof | Every permission-matrix row is exercised by a real member of its role, another workspace's member and a signed-out visitor; the owner read the matrix |
| 7 | Publish | First deploy with its environment; the health route reports the database; the URL is shared with nobody |
| 8 | Front door, roles and plans | A stranger could sign up and see true, owner-approved legal pages; every capacity derives from one plan module |
| 9 | Go live | See the go-live evidence below |
| 10 | Every release after | The release checklist, an independent review and the post-promotion checks pass (`/pm:quality-launch`) |
| 11 | What comes next | The agent proposes the next capability when its trigger fires; once people use the product, discovery runs again (`/pm:discovery`) |

**Go-live evidence.** The production address serves the reviewed commit; every runtime beside the app runs production's build and keys; the health route answers; served pages carry the identity provider's production key; a stranger can sign up on a phone with legal consent shown and that account is read back in production's identity instance and database; every token belongs to one environment, is scoped and recorded, and time-boxed ones are revoked; setup secret keys are deleted or rotated; nothing sold is unbuilt; legal pages match the code and are approved; no doc calls production unbuilt; the environment record holds the dated production mapping.

Skip stages 0 and 1 when an accepted proposal settled them. A part of a stage the shape lacks is skipped; skipping a whole stage is the owner's recorded call. When plan status is missing or stale, check code, deploy and gate; an inherited report is a claim.

## Order the work by what the owner will see

- Optimise the time to learn: the fewest key jobs, polished on the common path, in front of real users as soon as they work (`/pm:discovery`, `/pm:definition`).
- Visible, cheap versions come early (landing, placeholder legal pages, displayed pricing, example data); hard logic waits until the product is worth it.
- Plan for the cases people meet; state the rest as assumptions. Build for a rare case only when missing it means lost data, a leaked secret, the wrong environment or money.
- Build front-door screens with the first screens and make them true before further feature phases; until billing exists, name no price.
- Group stages into phases the owner can try; boundaries sit at deploying pushes.

## What holds at every stage

- **Prove an untested premise live** in a probe of a few minutes before building on it.
- **Tests and docs land with the change.** A fix lands with a test that failed before it, and every doc line it made false is corrected.
- **A stage closes on the coordinator's evidence**, not a builder's claim; phase checks finish before the closing push.
- **Previews never block the next phase.** Mark each visible phase owner-tried or not; only owner-exclusive decisions (design, options, legal text, release go) wait.
- **Recommend stopping to use the product once it does its key job**, naming the remaining cost and what real use would settle.
- **Review every deploying push and release before it reaches users**, with sessions that never saw the build (`/pm:quality-launch`, `/pm:delegation`). Propose security and performance audits on a release's changes; never run them unasked.
- **Keep product decisions, deploys, applied migrations, provider settings, secrets and production credentials with the coordinator.** A builder builds, tests and fixes (`/pm:delegation`).

## Declare the shape before building

Put these in the product's instructions at the brief stage (`references/product-shapes.md`):

- Workspace model: organization (a solo user is an organization of one) or individual.
- Billing: through the identity provider, or none for a free product.
- Anonymous visitors acting without an account: yes or no.
- Embedded AI agents: none, or each one's name, job and the actions it may only propose (`/pm:ai-in-product`).
- The member-home route where sign-in lands.

Record every reopened default and its trigger in the decision log (`/pm:records`). Skip only what the shape excludes: no anonymous visitors skips anonymous tokens; individual skips organizations and the second role; no billing skips plan limits and pricing; no agents skips everything about agents.

## The ongoing lifecycle

- **Changes.** Every schema change is a migration file; every new variable gets a placeholder, doc row and schema line. Name the window between applying a migration and every runtime going live.
- **Upgrades.** Pin tools; update on purpose and date what a platform required.
- **Backups.** State the recovery point, drill a restore, keep a rebuild-from-nothing runbook.
- **Secrets.** Rotate revoke-last, keep the copies map, log every event.
- **Monitoring.** After go-live propose an uptime monitor, status page and a heartbeat per scheduled job (`/pm:measure-operate`).
- **Behaviour data.** Once the privacy page can promise it, propose analytics (`/pm:analytics`).
- **Retirement.** Delete what you promised to delete, revoke tokens, close accounts, archive records, then follow `/pm:measure-operate`'s end-of-life procedure. Promise no automatic deletion until the job exists.

## References

All are in `references/`; split topics continue each other and each file says where.

| Files | Use them when |
|---|---|
| `stages-brief-to-design.md`, `stages-sample-screens-and-setup.md`, `stages-slice-and-proof.md`, `stage-publish.md`, `stage-front-door.md`, `stages-go-live-to-next.md` | Doing or reviewing a stage beyond its done-when: what it produces, how to do it well, the owner's part |
| `product-shapes.md`, `product-section-and-brief.md`, `decision-log-and-strategy.md` | Declaring the shape; writing the product section, brief, decision log or strategy |
| `product-plan.md`, `stage-brief.md` | Writing the plan with estimates and status; briefing a builder |
| `choosing-defaults.md`, `choosing-defaults-ui-primitives.md`, `choosing-defaults-sharing-and-operations.md`, `choosing-defaults-front-door.md` | Proposing starting choices or deviating from one |
| `capability-proposals.md`, `capability-proposals-operations-rows.md`, `capability-proposals-rows.md`, `capability-proposals-release-rows.md` | Answering "what is next" after the first release |
| `environments-and-secrets.md`, `variables-and-schema-in-depth.md`, `env-schema-and-host-values.md` | Setting up an environment, adding a variable, writing the schema, host values, rotating a key, leak audit |
| `provider-access-who-holds-what.md`, `domain-and-first-users.md`, `operator-commands-and-preview.md` | A provider credential for an agent, a domain, operator scripts, branches, previews for the owner |
| `changes-backups-and-recovery.md` | A migration the deployed code meets, backups, an incident, a leaked key, a rebuild runbook |
| `data-and-database-production.md`, `database-access-model-and-proof.md`, `database-test-suites-and-realtime.md` | A table, query, database login or second runtime; proving the access model |
| `database-migrations-and-promotion.md`, `database-diagnostic-connection-and-promotion.md`, `database-backups-keys-and-mapping.md` | Writing and applying migrations, promoting with schema changes, database keys and backups |
| `database-gotchas-in-depth.md`, `database-connections-and-flaky-tests.md` | A database error that makes no sense; TLS, connection or flaky tests |
| `identity-production.md`, `identity-roles-and-billing-recipe.md`, `identity-billing-in-code-and-tests.md`, `identity-billing-checks-and-gotchas.md` | Sign-in, organizations, roles, plans and entitlements; creating the production identity instance |
| `identity-signed-in-test-suite.md`, `identity-headers-and-public-keys.md`, `identity-gotchas-and-records.md` | The signed-in browser suite, security headers, key validation, sign-in that misbehaves |
| `transactional-email.md` | Alert or transactional email, "sent twice" or "never arrived" |

## Related skills

`/pm:start` (wider lifecycle), `/pm:access-control` (the access model these references enforce), `/pm:legal-privacy`, `/pm:ui-design`, `/pm:quality-launch` (release gate), `/pm:measure-operate` (monitoring, end of life), `/pm:records` (plan, decision log), `/pm:delegation` (builder boundaries).

## How you can tell it worked

- The agent can name the current stage and its missing completion evidence from code, deploy and gate rather than a status line.
- Nothing built belongs to a later stage than the one the plan names.
- Development never reaches production's data, and every variable the code reads has a recorded home in each environment.
