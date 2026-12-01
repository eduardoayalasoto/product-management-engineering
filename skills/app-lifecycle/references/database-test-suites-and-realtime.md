# Database proof: realtime exception, integration and catalog suites

Purpose: The realtime exception to the no-browser-key rule and the two test suites that prove the access model.

Use it when you write the integration or catalog tests, or consider browser-side realtime. The access model itself is in `references/database-access-model-and-proof.md`.

## The realtime exception

The database never sees the identity provider's token and writes stay server-side. The one exception worth reopening is browser-side realtime, which costs a third-party-auth configuration, a read-only policy scoped to the public resource, and a key in the browser again. Decide it when a five-second polling delay is the complaint, not before; the owner confirms the delay is the problem first. Until then live surfaces poll a public snapshot function through a typed allowlist object, every five seconds while the tab is visible, paused during the visitor's own mutation.

## The integration suite

It makes real the development database with the applied schema, deny-all, cross-tenant refusals, invariants and races, all through the real SQL functions. It fakes identity with a mock verifier behind the same seam the provider uses. It is not a migration-from-zero test unless one is added and named. It runs in the gate; if it needs a credential the unit run must not have (the development connection string), split it into its own script, still inside the gate. After applying a migration, regenerate types from that target and run it. A test needing a restricted login can run against a local database with every migration applied; without its URL it skips loudly and whoever runs the full gate runs it.

The live grant-denial tests go through the gateway with the publishable key, the only reason that key is in the environment. No application code reads it, so it is not in the app's schema; it must belong to the exact development target. Absent, the suite skips loudly; configured and rejected with a 401, it fails.

## The catalog suite

It enumerates every relation and function in the guarded schemas from the catalog and checks row security on, zero policies, the grants, invoker views, and that the only definer functions are the pinned signatures. It runs no identity and no fixtures: one read-only catalog query against the project the app's URL variable names. Reach it by a fixed metadata function through the privileged key (itself a function the catalog must clear), or by the command-line tool with development's own connection string expanded from the operator file (adds nothing to the public schema; CI reaches development the same way, and where it needs the management API it gets a token scoped to a development project of its own).

## Rules from these suites' bugs

- A gateway rejection is not proof of database denial. A missing publishable key skips loudly; a configured key rejected with 401 fails; admit the key before asserting permission denied; run the privileged-key catalog assertions independently. A stale key once let a row-security suite pass without reaching the database.
- Assert a refusal through a function call by HTTP status, SQL state and message together. The gateway answers a call matching no function signature with a not-found before the database checks any privilege, so a test expecting only a 404 passes against a schema lacking the function, and a probe sent with wrong argument names proves nothing about grants. Call with real argument names.
- The catalog suite names its target and proves it arrived: take the project ref from the app's URL variable, never from a link or config file, skip loudly when none is named, and make the first assertion that the product's own tables are present. Every other assertion expects an empty list, so against the wrong or an empty project they would all pass; an absence is assertable only once the surface is independently proved present.
- On Windows, hand the command-line tool multi-line SQL through a temporary file, never as an argument, because the shell mangles it.
- The hosted development project fails intermittently; read the whole red log before blaming a test (`references/database-gotchas-in-depth.md`).
- Never test against production data or credentials; only a write-free smoke touches production.

## How you can tell it worked

- The catalog suite's first assertion is that the product's tables exist, and it fails when pointed at an empty project.
- A gateway rejection is never accepted as proof of database denial.
- Live updates poll a public snapshot until polling's delay is the stated complaint.
