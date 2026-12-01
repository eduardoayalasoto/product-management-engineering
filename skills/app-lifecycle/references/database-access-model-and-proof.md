# Database access model: one key holder, deny-all, a login per runtime

Purpose: One privileged-key holder, deny-all row security, and a separate login per extra runtime. It extends `references/data-and-database-production.md`; the proof suites continue in `references/database-test-suites-and-realtime.md`.

Use it when you set up or review database permissions, add a second runtime that needs the database, or write the permissions doc's database section.

## Only the app server holds the privileged key

- One server-only module creates the client with the privileged key and no session persistence. Mark it so a client-side import fails the build.
- No browser ever holds a database key: no browser-side client library, no public key in application code, no browser queries, whatever quickstarts show. The publishable key exists in the environment only for tests.
- No other runtime holds the privileged key. A worker, box or job on another host gets its own login. A separate key per backend component is half the answer, since each such key still bypasses row security and reaches every table; a component here gets a login that cannot.
- Its reads are never cached: the client sets no-store on fetch, and any page reading live data forces dynamic rendering.
- It has a per-request timeout (an abort signal in fetch, retried only for idempotent calls), or the backlog holds a row saying why not. Without one, a stalled call uses up a whole test's budget and holds a page render until the platform kills it.
- Record in the integration notes: the one client and how it connects, every other runtime's login and group role, the row-security posture and the suite that proves it (how it reaches the database, which project it targets), that migrations go through the command-line tool with each database's own connection string, any diagnostic connection, and backups.

## Row security on, zero policies, grants revoked

Row security is on with zero policies on every table: deny-all for every role that cannot bypass it, which is every key and login except the privileged one. It is therefore not the tenant isolation; the three authorization functions in server code are, tested route by route (`/pm:access-control`). Row security is the backstop for a non-privileged key that leaks. Decline a vendor tool's offer to write policies matching your access model: there is no database-layer access model to match.

- Revoke public, anonymous and authenticated object grants and the creator's default privileges so later objects start closed.
- Revoke the global default of execute-to-public on new functions with an alter-default-privileges statement that names no schema. A per-schema default can only add to the global one, so a schema-level revoke leaves new functions executable by everyone.
- Views run as the invoker; a definer view runs with its owner's rights and walks past row security.
- No function is security-definer except those a second runtime's login calls and a trigger that writes for a restricted writer (such as an email outbox), each pinned by signature. A definer function in an exposed schema is a door the gateway can open.
- Every function sets an empty search path and names every relation with its schema.
- The catalog suite enumerates every guarded schema, future objects included, rather than a fixed list.
- Legacy grants are pinned debt, not a default for new objects: record their scope in the permissions doc and put hardening in the backlog with a trigger.
- The platform's own roles hold grants your migrations never wrote (a service role may hold every table privilege; the platform admin's default grants in the public schema cannot be altered by the migrating role). Pin both in the catalog suite as known debt, not as absent.

## A second runtime

When something other than the app server must reach the database, it connects as its own login and never holds the privileged key.

- One no-login group role per component, with usage on its schema and execute on that component's functions only; no table, sequence or create privilege anywhere. A leaked login does only what its component does.
- Its functions are security-definer (the group has no table privileges to invoke them with). Each sets an empty search path and qualifies every name; is executable by its group alone, with public, anonymous, authenticated and service roles revoked; is pinned by exact signature in the catalog suite, which fails on any definer function not on the list (write the pin the way the catalog prints it, with no spaces after commas); and preferably lives in a schema the data API does not expose.
- Logins are per environment and not migration contents, because a login carries a password. Migrations create group roles and grants; each environment's logins are made by a script or by hand.
  - Each login is login, inherit, no superuser, no create-database, no create-role, no replication, no row-security bypass, a member of exactly one group, with no direct grant.
  - Generate the password locally and never print it. Save it to the operator file before creating the role so a crash cannot leave a login nobody has the password for. Send it through a temporary SQL file outside the repository over a URL that asks for TLS, and delete the file in the same step; never on a command line.
  - The script reads the login back (attributes, its one membership, function list) and refuses to reuse an existing login that holds more.
- Prove the boundary with a real login: an integration test connects as a no-grants member of the group and asserts permission denied on every table, on other components' functions and on one of the app's functions; then it creates a function inside a rolled-back transaction to show new functions grant the group nothing.
- Behind a pooling proxy that caches reads, turn caching off. Such proxies can tell reads from writes by the query text, so a select that calls a writing function can be answered from cache and never recorded. Use one proxy configuration and one login per worker.
- Tightening an existing runtime's privileges is expand and contract (`references/database-migrations-and-promotion.md`).

## What the permissions doc records

Its "row security and grants" section says: all tables have row security on with zero policies; the app server's privileged key is the only client that bypasses it; each other runtime's group role, logins and executable functions; tenant isolation is the three functions, not row security; public, anonymous and authenticated grants, creator defaults and the global function default are revoked; views are invoker views and the only definer functions are the pinned list. It names the catalog suite and any legacy or platform grant pinned as debt with its backlog row.

## How you can tell it worked

- A real login of each component is refused on every table and on other components' functions.
- Every definer function is on a pinned list and nothing in a guarded schema is outside row security.
- Only one server-only module holds the privileged key.
