# Data changes, previews and rollback

Purpose: how data changes reach production, how to preview early for the owner, what an authenticated canary adds, and how each kind of change goes back.

Use it when: a release changes a data schema, the owner wants an early look, or you plan a rollback. Proving what serves is in `references/release-deployments.md`.

## Data and schema changes

- **Never rely on a publication to apply them, or not to.** Read the integration settings and record whether the platform applies changes on publish, with the read date. Unread means on.
- If the push also applies changes, the build and the data change start together with nothing ordering them. Apply pending changes by the controlled route after the owner's go and before the publication, reread the ledger so nothing is pending to race the build, and keep files you do not intend to run out of the pickup folder.
- **Reach production through its explicit connection details only.** Keep the command-line tool unlinked for both environments; a flag pair of "link" and "target" has no reliable precedence across versions. Name the target on every command.
- A change that drops and recreates something the old code calls breaks that code between apply and build finishing: name that window in the go message once the product has users.

## Previews, authenticated canaries and installed surfaces

- **Early owner preview only when the owner asks.** Use a development tunnel or the named push; every deploying push still needs review first. Say which phase review has not run. A tunnel address is public: development only, link shared only with the owner, tunnel and server stopped when done.
- **An unauthenticated smoke cannot see the authenticated path.** Run a canary with dedicated credentials after deploys touching sign-in, sessions, ownership or entitlements, and state that a different development identity instance proves nothing about production sign-in.
- **"Ready to test" means installed on every surface the owner uses, with nothing for the owner to do first.** Sites serve the latest push, installed apps their last installed build, phones their last pushed bundle; these diverge silently. Say which surface carries which build and which needs a reload or restart.
- **For an installed client, read the installation** with the same removal probe, not the rollout summary.

## Rollback, per runtime

Plan it before it is needed; a rollback never rehearsed is named in the go message of a release that might need it. Fixing forward through the checklist is the default.

- **Code:** redeploy the previous deployment once it is known to run against the current schema; changes to data structure are forward-only, so restore a removed column or signature with a tested forward change first.
- **A runtime the push does not build:** often only a revert, released through the checklist and deployed; a guard that accepts only the tip refuses an older version by design, so lift it deliberately for one deploy. A worker platform's own rollback returns the previous version without a build.
- **Schema:** never edit an applied change; write a compensating one.
- **Configuration:** restore the last known-good value and rebuild when it is a build-time value, since it was compiled in. A screenshot records the intended value, not the live one.
- **A suspected leaked key:** rotate at once; if it is being used against you, revoke first and accept that every holder fails until updated. Update every copy a deploy reads, redeploy every runtime holding it, and log it.

## How you can tell it worked

- The release record states whether a push applies data changes, with the read date, and nothing pending raced the build.
- The go message names any rollback not yet rehearsed.
- Every surface the owner uses is stated with the build it carries.
