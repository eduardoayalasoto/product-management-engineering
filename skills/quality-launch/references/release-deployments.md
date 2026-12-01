# Deployment targets, data changes and proving what serves

Purpose: the mechanics behind the verify step of a release: how to prove the new build is the one serving, that code and schema agree, that every runtime the push does not build is current, how data changes reach production, and how each kind of change goes back.

Use it when: you deploy by upload, run workers or scheduled jobs beside the main service, change a data schema, preview work early for the owner, or plan a rollback. The ordered promotion is in `references/release-readiness.md`. Data changes, previews and rollback are in `references/release-data-and-rollback.md`.

## Uploads and scheduled jobs

- **A host that deploys by upload deploys the working tree, not a recorded version.** Treat the upload as the push: close the review round first and upload a clean copy of the reviewed version. Name the target (project, environment, service) every time; an unnamed upload in an unlinked folder may offer to create a new project.
- **Stamp every upload with its version id** in the deployment's message field, so web and worker trees can be compared. Without a stamp the deployment holds only a snapshot id.
- **State-reading scripts account for host quirks.** Exclude stopped deployments when checking what is running (a stopped one can still be listed as successful); ignore empty patches when checking for staged changes (reading the staging area can create an empty record).
- **Local scheduled jobs run a released copy that changes only at release.** A job pointed at the working tree runs each edit on its next tick. The released copy includes local code the job imports. Read the job's configured command during promotion.

## Proving the build identity

- **Choose probes from the change, not from the landing page.** Assets named by content hash stay identical for an untouched page, so it can never show the change. Read off the production response something the release both **adds** and **removes**; an addition alone can come from a cache holding two builds, a removal cannot.
- **Count occurrences with a match count, not a line count**: a production document is often one line.
- **A release that changes no served byte is unprobeable by content.** Write that down instead of quoting a generic success code, and read the build identifier the framework embeds (it changes every build, so the old one leaving is the removal).
- **Behind a CDN, probe a path it never caches.** When moving an origin, deploy the new target and read it ready before repointing the name.
- **A failed build can leave the old version serving.** That is why proving which build serves comes first.

## Code and schema agree

- A ledger read before promotion cannot show that deployed code met the deployed schema. Request an unguessable identifier that cannot exist, through a public route that reads through the data layer: **a 404 carrying the product's own not-found** proves a round trip to the data store. Any other answer is a failed probe: record the status and the error code in the body and find the cause before any production write.
- One request, no account, no write; repeat for every entry point that reads through the same function. A change to the route or function that follows goes through the normal path (a reviewed change, a new migration, the owner's go), never as part of this check.

## Runtimes the push does not build

- A push deploys one runtime; every other keeps its last bundle (workers, edge hosts, worker boxes). Keep a table in the architecture document: each runtime, what it bundles from shared code, how it is deployed and how to read whether it is behind. Walk it after every push and promotion.
- **Move the operator checkout to the release tip first**; deploy and status commands should refuse a tree that is not the tip or has local changes.
- **Read each runtime's build identity** against the build this tree makes. Where it reports none, list the inputs of its bundle that changed since the version it was last deployed from (the bundler's input list against the change list). Write the bundler output outside the checkout, or the tree is dirty and the deploy refuses it. Compare paths relative to the repository root, since bundlers name inputs relative to where they ran. When nothing matches at all, treat the runtime as behind. A dependency moves the bundle without changing a tracked input, so a changed lock file counts as behind. The check exits non-zero when behind, so its exit code is the evidence.
- **Deploy the ones behind, a fleet one host at a time**, each read ready (current build, health check, peers) before the next, then read the identity again. A dry run is its own command.
- **Record each such deploy, with the version it was built from,** in the environments record; nothing else records what a runtime runs.
- **Reverify hardening controls after every deploy.** A deploy can change behavior nothing in your diff touched (an unpinned adapter is an untracked release input). A transient control is worse than an absent one, because the passing run is the one you quote.

## How you can tell it worked

- The go message shows an added probe and a removed probe read from production, or states "unprobeable by content" with the build identifier read.
- A nonexistent-identifier request returned the product's own 404 on every entry point reading through the data layer.
- Every runtime in the table is read current or deployed, with its source version logged.
- The go message names any rollback not yet rehearsed.
