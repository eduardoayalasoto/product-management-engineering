# Database: diagnostic connection, push behaviour and promotion

Purpose: How to use a read-only diagnostic connection safely, find out whether a push applies migrations, and handle the window, promotion and rollback.

Use it when you set up a diagnostic connection or promote a release that carries schema changes. Applying migrations is in `references/database-migrations-and-promotion.md`.

## A diagnostic connection is for looking

Install a read-only diagnostic server only when you need development logs or advisors, on a separate development project with its own token. For an owner-chosen development branch of production, use its connection string through the tool and leave the diagnostic server unconfigured.

- Never apply a migration through it: it timestamps the migration when it runs, so the ledger and directory drift apart. Its reads have the same edge: its migration listing answers about whatever its config names and can give a confident all-clear about the wrong database. Check its URL before believing any schema answer; the config is gitignored and per machine.
- The owner issues a scoped, read-only, development-only token set in an environment variable outside chat, in the environment the agent starts in (a token pasted into chat is revoked; set after the agent started, restart the session to inherit it). Register the server with the token referenced by variable name in a single-quoted header so the shell writes the name, not the value. Check without printing: the project config file must contain the literal variable reference; anything else means a value was written in, so remove the server and have the owner revoke and reissue the token. The browser sign-in grants the whole organization; sign out and revoke any token it issued. Keep its config file out of git; restart, have the owner approve the server, check its configured URL and confirm it answers about the same development project.

## Does a push apply migrations?

Say which case, with the date read. By default a host's deploy builds code and never touches the database and nothing warns you; shipping code that calls a function production lacks is a server error on every page that calls it. A provider's git integration applies new migrations on a push to the branch production tracks when its deploy-to-production option is on (an option, off unless configured), with no ordering against the host's build. To tell which: the owner reads the production project's branches (is branching on and which git branch it tracks); each push to that branch then carries a preview check; the deploy option itself is visible only in the dashboard, so if nobody has read it, treat it as on. Either way apply by tool before the push, so the push finds nothing pending and a build and a migration run cannot race.

## The window, before a promotion, after a deploy

The window rules (every build still serving survives the new schema; expand and contract; park contracting migrations; name the window in the go/no-go) are in `references/changes-backups-and-recovery.md`. Add these checks.

- **Before a promotion:** confirm each change is a file; read the production ledger (an empty remote column names a pending migration); review the dry run and the window for each pending row and runtime; apply immediately before promoting and after the owner's go; re-read the ledger and verify alignment. At first go-live a new production project takes every file in one push; read the ledger again before promoting. A development branch chosen by the owner keeps its distinct connection string.
- **After the deploy:** the ledger check predates the promotion, so it cannot prove the deployed code met the deployed schema. The proof is one read that reaches the database through an unguessable id that cannot exist: a public route answering 404 with the product's own not-found went to the database and back. Anything else is recorded as failed and its cause found from the error code in the body before any production write. One request, no account, no write. Name that route in the coverage map and check every entry point that reads through the same function. Choose the probe with the status-code traps in mind: a product's own not-found raises a custom not-found code, and a missing-function answer is also a 404, so read the product's own not-found in what the route returns, never the status alone; a missing-function answer is not by itself a missing migration.
- **Rollback:** schema is forward-only; redeploy a previous build only once it is known to run against the current schema, restoring removed objects with a tested forward migration first; then fix forward.

## How you can tell it worked

- A deployed 404 probe for an unguessable id returns the product's own not-found.
- The push behaviour (does it apply migrations) is written down with the date it was read.
- Every pending migration names its window and survives every build still serving.
