# Data and database in production

Principles for running a hosted relational database behind an AI-built product: who holds which credential, how isolation is enforced and proved, how schema changes ship, and the query and connection traps. Use it when you add a table, query, migration or database login, or when a database error makes no sense.

Where a vendor's defaults or quickstarts contradict this file, this file wins. Use the vendor's own agent skills for API detail, pinned in a lockfile and updated deliberately.

## Principles on any hosted database

- Each runtime holds its own credential; only the app server holds the one that bypasses row-level security.
- Isolation lives in code you can test, not in policies you hope are right.
- Schema is files, applied to a target you state, never one a config file remembers.
- A deploy and a migration are two separate acts unless an integration joins them. Know which you have.

## The choices

1. **One server-only module holds the privileged key**, with no session persistence. No browser ever holds a database key: no browser-side queries, no public key in app code. Every other runtime (worker, job, box) gets its own login, never that key.
2. **Row-level security is on with zero policies on every table**: deny-all for every role that cannot bypass it. It is therefore not the tenant isolation; the authorization functions and their tests are (`/pm:access-control`).
   - Revoke public, anonymous and authenticated grants and the creator's default privileges, including the global default of execute-to-public on new functions (a per-schema revoke leaves it).
   - Views run as the invoker.
   - No privileged-definer function except those a second runtime's login calls and a trigger writing for a restricted writer, each with an empty search path and pinned by exact signature.
   - A catalog test enumerates every guarded schema, future objects included. Legacy grants are pinned debt, never a default.
3. **The database never sees the identity provider's token.** Writes stay server-side. Reopen only if browser-side realtime arrives.
4. **Schema changes are migration files only**: ordered, idempotent, never edited once applied. The dashboard is read-only. Read the migrations (newest first) and generated types before writing a query.
5. **A migration is applied by the CLI against a target you state**, never through an MCP server and never via a linked project. Pin the CLI version; each command names its own database by connection string. Never depend on which flag wins when a link and a typed target disagree.
6. **MCP is for looking**, read-only, for logs or advisors on a separate development project. Verify its URL before believing any answer.
7. **Know whether a push applies migrations**, and read the ledger before each promotion (`references/changes-backups-and-recovery.md`).
8. **Keep new schema compatible with every build still serving**, and keep contracting migrations parked outside the migrations directory.
9. **Separate development and production projects, each with its own key set.** Record the verified mapping with its date.

## Applying a migration

1. List the ledger first. If aligned, record "no migration" and run no write.
2. Dry-run to see exactly which files would run.
3. Apply. Production only after the owner's go.
4. List again. The second listing is the receipt, not the apply output.
5. Regenerate types from that target and run the tests.

- Load the connection string from the operator file into that command alone and check, without printing it, that it names the intended project, inside the same command.
- Development is applied without asking only while nobody else depends on it. A delegated builder names the command; the coordinator runs it.
- After any command that took a project reference, delete the link file it may have written and check it is gone.
- A migration you do not mean to run yet is not in the migrations directory. An unapplied file that sorts before an applied one takes a new timestamp after it.

## A second runtime

- One no-login group role per component, holding usage on its schema and execute on that component's functions only; no table, sequence or create privilege anywhere. One login per environment, never bypassing row-level security.
- Its functions are privileged-definer, each with an empty search path.
- Logins are per environment and not migration contents, because they carry a password: generate locally, save to the operator file first, set through a SQL file written outside the repository, delete it in the same step, never type the password into a command. Redeploy that component in the same minute.
- Prove the boundary with a real login: it must be refused on every table, on other components' functions and on the app's functions, and a new function must grant it nothing.
- Behind a pooling proxy that caches reads, turn caching off, or a function call that writes may be answered from cache and never recorded.
- Tightening an existing runtime's privileges is expand and contract.

## Scheduled SQL

A scheduled job reaches every database its migration reaches, including development branches, and runs as its scheduler role. If that role bypasses security, the job's SQL is its only authorization. Assert each job's name, schedule and command in the catalog test, record the newest successful run's time in the transaction doing the work, report its age in the health route, and give it an outside witness (a heartbeat ping on success, secret URL kept in the secret store, never in a committed migration).

## Projects, keys and backups

- Variables: the database URL (low), the privileged key (critical: the full database), a test-only public key (never in the runtime schema), per-component URLs, and production's admin connection string (operator only, critical). None is ever public-prefixed.
- Rotate the privileged key by creating a new one beside the old, updating every holder, checking, then deleting the old (deletion is irreversible).
- Read the backup posture and whether point-in-time recovery is on; with daily backups only, the recovery point is up to a day. Drill the restore (`references/changes-backups-and-recovery.md`).
- Record every dashboard setting with its verification date: branch bindings, integration and its deploy option, backup settings, SSL enforcement, network restrictions. A screenshot records intent, not the live value.

## Gotchas

- Server reads must never be cached: set no-store on the client's fetch and force dynamic rendering on pages reading live data.
- A function's return type cannot be widened by create-or-replace.
- A refused delete on a restrict key changed its SQLSTATE in Postgres 18 (foreign-key violation became restrict violation). Record each project's major version; they can differ and nothing announces the move.
- An RPC's HTTP status derives from its SQLSTATE: no-data-found surfaces as a server error, a missing function signature looks like not-found, and a serialization-failure code can arrive with no code at all. Raise your own not-found and conflict with custom codes that map to the statuses you want.
- A procedural-loop variable named like a table alias fails only at runtime. A driver sends a JavaScript array as a database array, so bind a JSON column with stringified JSON and a cast.
- Parenthesize JSON extraction beside other operators.
- The direct database host may be IPv6-only; from a machine without IPv6 use the session pooler, whose failure otherwise reads like a wrong password. Transaction poolers do not support prepared statements.
- TLS is whatever each URL asks for, and drivers differ in what "require" means. Verify the certificate where possible, then turn enforcement on only after every URL asks for TLS.
- A hosted development project fails intermittently: search the whole red log for HTML error bodies before blaming a test.

## How you can tell it worked

- Every schema change reached each database through a repository migration, with a ledger read before and after.
- A catalog test proves no client key can read a table directly.
- Every dashboard setting is recorded with a date.
