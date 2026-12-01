# Database: projects, keys, backups and the verified mapping

Purpose: Keeping development and production projects apart, recording the verified mapping, and handling backups, key rotation and login passwords.

Use it when you set up projects and keys, plan backups, or rotate a key or a login password. Migrations are in `references/database-migrations-and-promotion.md`.

## Backups, keys and the verified mapping

- Development and production are separate projects with separate key sets (or a branch of production by the owner's choice). The tool is never linked; management commands with no database target take a project-ref option on a token reaching that project and can leave a link file to delete. On production those are the owner's, in the dashboard or on a time-boxed read-only token.
- After go-live keep the product branch's builds on development values (a per-branch deploy-context value) or run two sites each building only its own branch.
- Record the verified mapping: which ref is development and which production, the date and the command; each project's database major version (they can differ and nothing announces a move); that the tool is linked to nothing. A development branch is a child of the production project and does not appear in a project listing.
- Variable table: database URL (low), privileged key (critical), publishable key for tests only (none, not in the runtime schema), per-component URLs (what that component can do), production's admin connection string (operator only, critical, because it can create logins). None is ever public-prefixed; the schema checks the secret key's shape.
- Backups: read the posture (the backup listing and whether point-in-time recovery is on); with daily backups only the recovery point is up to a day. Decide from a stated recovery point, drill a restore into an isolated project, record the date and result, write "not verified" until then.
- Rotating the privileged key: create a new one beside the old, update every holder and deploy each, check the app reads the database, then delete the old (irreversible, so last). A leaked key is the same order at once; if used against you, delete first.
- A login's password: set it the way the login was made (generated locally, saved first, sent in a temporary SQL file, deleted in the same step, TLS-verified URL, session pooler on machines without IPv6), then redeploy that component in the same minute because it loses the database in between. If the command failed the old password stands: do not redeploy; rerun from the operator file.

## How you can tell it worked

- The mapping of ref to environment, each database's major version and that nothing is linked are recorded with a date.
- A restore drill has a date and result, or backups are labelled "not verified".
- The privileged key was rotated by making a new one first and deleting the old last.
