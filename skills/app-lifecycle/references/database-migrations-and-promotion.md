# Database migrations: files and applying against a stated target

Purpose: How schema changes are written and applied through the command-line tool against a target you state. It extends `references/data-and-database-production.md`; windows and promotion are in `references/database-diagnostic-connection-and-promotion.md` and backups in `references/database-backups-keys-and-mapping.md`.

Use it when you write or apply a migration or build an operator wrapper.

## Files only

- Every schema change is a file named `<timestamp>_<name>.sql`, ordered and idempotent; the first is the first slice's schema. An applied migration is never edited: a change is a new file and a mistake a compensating one.
- A migration you do not mean to run yet is not in the migrations directory. A push applies every pending file there and a git integration hands the provider the whole directory. Park it in a sibling directory and move it back when its precondition holds (every runtime running the build that no longer needs what it removes). A revocation once sat beside the additive migration it depended on, so the next push would have applied both while two worker boxes still needed the grants.
- An unapplied file whose timestamp sorts before one already applied takes a new timestamp after it; parallel branches produce this, and the ledger otherwise refuses it or needs an include-all flag.
- The dashboard is read-only; a change made there exists in no file. Keep the tool's config file minimal. The schema is the source, not memory: read migrations (newest first) and generated types before writing a query.

## Applied by the tool, against a target you state

Check the connection string inside the command that uses it, because a check run as its own command stops nothing. Keep operator files outside git with each value single-quoted (an unquoted ampersand in a URL's parameters ends the assignment and the variable comes out empty). Use a subshell that loads the file, checks the string names the intended project, then runs the tool:

- Development: load the development operator file, check (without printing) that the string contains the development project ref, then list the ledger and dry-run a push, all with the explicit connection-string option. If the listing is already aligned, record "no migration" and stop. Otherwise read the dry run, then apply as its own command followed by a second ledger listing.
- Production is its own run, only at a release and on the owner's go, never in the same script as development. Its percent-encoded string lives in an uncommitted operator file outside the development checkout, under a name the app never reads. Verify it belongs to the recorded production project. Load it only into the command using it, since a session environment exposes it to every process the agent starts. Chain with "and", not a semicolon: a semicolon runs the command after a file that failed to load, and an empty connection-string option goes to whatever database the shell's libpq variables name, or localhost. The expanded string is visible in the local process list, so run on the operator's own machine. A machine without IPv6 uses the session pooler.
- Read first (ledger plus dry run); apply only after reading the dry run and getting the owner's go in chat; then list again.

For either target: list first; dry-run; apply; list again. The second listing is the receipt, not the push output, which reports what was attempted. The file's timestamp must be the version the ledger records. After applying, regenerate types from that target and run the tests.

**Why every command takes its own connection string and nothing is linked.** The target must be stated, never inherited from a link or config file left pointing somewhere. A push with a link flag once wrote to the linked project instead of the typed one. A probe found a typed project-ref option's first request went to the typed ref even when linked elsewhere, but where the database connection itself went was not confirmed, and the tool's flags do not say which wins. So no command may depend on which wins: never link, and give every command, ledger reads included, its database's own string.

- After any command that took a project reference, delete the link file it may have written and check it is gone, whether or not the command succeeded. Even a management read can write it.
- A newer major tool version may move or deprecate the target flags, change a query command's safety flags and target the local database when given none. Pin a release as a development dependency so the version whose help you read is the one that runs, check the installed version first, and move every command, wrapper and doc line in one change when you upgrade. Without the dependency installed, the runner fetches the newest release, a new major included.

**Hold it in a script.** The wrapper checks the URL names development before it writes, passes no link or project-ref flag, refuses a requested ref that is not the one the URL names, refuses any option it does not read (so a mistyped dry-run flag cannot become a real run), and never prints the string, its password or the tool's raw error.

**Who applies.** The session agent applies development migrations without asking while nobody else depends on that project (no teammate, no demo, no needed data); otherwise ask first. A delegated builder names the command. Production's are applied only at a release on the owner's go. Development migrations never establish production state: re-read both ledgers.

## How you can tell it worked

- Every command names its target by connection string with nothing linked.
- No link file exists after a management command.
- The ledger read before and after the apply matches the intended files.
