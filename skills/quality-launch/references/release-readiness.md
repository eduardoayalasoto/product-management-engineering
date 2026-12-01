# Release readiness

Purpose: the ordered procedure for a promotion to production: preconditions, go/no-go message, promotion, verification, record and rollback. Principles are in `references/release-gate.md`; first-time go-live additions are in `references/launch-checklist.md`.

Use it when: you are about to promote a reviewed version to production or to the people who will use it, or you must prove a release was ready.

## 1. Preconditions (no-go if any is false)

Post every item with its evidence. An item the owner waives is recorded as waived, never ticked.

- [ ] The full applicable gate passed locally on the exact version, with every exit code read from the log. A failure that was red before this release is still a failure: carried, not caused, and still owed a fix before promotion.
- [ ] No suite flakes. A red run followed by a green one is recorded as both.
- [ ] The independent review ran on the whole unreleased range against a still copy, and the last round has no INTRODUCED finding above Low and no High or Critical of any age (`references/independent-review.md`).
- [ ] The documents describe the product as it is, coverage map included. Run the document check and the coverage check in check mode; fix each mismatch on the side the owner picks; a stale document is never deferred. When the release changes a state every document describes (production now exists, a capability went live), search all documents for the old phrasing and fix them in one pass.
- [ ] If the product sells or promises anything, everything sold as live is built (the sell-only-what-runs test passed on the exact version).
- [ ] Every backlog item whose revisit trigger this release fires is acted on or given a new trigger with the reason.
- [ ] Security and performance audits on the release's changes were proposed to the owner; findings fixed or backlogged; declined audits recorded as declined.
- [ ] Operating instructions reviewed for this release: obsolete parts proposed for removal, content that belongs in documents moved with a pointer, this phase's lessons added, status current.
- [ ] If a model-backed automation was added or changed, its live check passed on the exact version against realistic inputs, with time and cost recorded, and its card matches its behavior.
- [ ] The configuration example and variables document list every setting the product reads, and the deployment has values for them.
- [ ] Every schema or data-structure change is a versioned migration; none applied was edited; no console edits. Production's migration ledger shows nothing pending, or a dry run names what is pending.
- [ ] Changed provider configuration has a current screenshot linked from the integrations record.
- [ ] The done-whens this release closes were performed by a person, on a real phone where it says phone.
- [ ] A person explored changed journeys, screens and shared surfaces, in each theme and width and as each affected role; at go-live or after a broad change, every screen and state. A green capture run proves the captures completed, not that the screens look right.
- [ ] What was left out is stated, not hidden.

## 2. Go or no-go

Post the checklist with its evidence and one paragraph: what ships, what changed in the data store, what changed in provider dashboards, what to watch, and any rollback that might be needed and has never been rehearsed. Once the product has users, also name the migration window: anything that breaks between the data change and the new build going live, and any one-time data effect.

Name every suite that did not run, with reason, any owner decision and the trigger for its next run. Name every visible phase the owner has not tried. The owner answers go or no-go in the chat. Silence is not a go, and a go given elsewhere (a decisions page, a ticket) does not clear an irreversible step.

## 3. Promote

Promote the version the last clean round reviewed, never the tip of the working line, which may hold work added while the round ran. From a clean copy at that version: first apply pending data changes after the go and reread the ledger; then move the release line by fast-forward only (`merge --ff-only`, or push the exact version to the release line). A refused fast-forward means the line diverged: fix it, never force. A failed build never goes live, which is why verification starts with proving which build serves.

## 4. Verify, in this order

1. **The new build is the one serving.** Read from production's response something this release adds and something it removes, chosen from the change (an untouched page can serve identical bytes). An addition alone can come from a cache holding two builds; a removal cannot. Count occurrences rather than lines. If no served byte changes, record "unprobeable by content" and read the build identifier. Behind a cache or CDN, probe a path it never caches.
2. **Code and data agree.** One read through a route that cannot exist (an unguessable identifier) must return the product's own not-found, proving a round trip to the data store. Anything else is a failed probe; find the cause before any production write.
3. **Every runtime the push does not build is current.** Keep a table of each runtime, what it bundles from shared code, how it is deployed and how to read whether it is behind. Compare each build identity with the release; redeploy those behind one host at a time, each confirmed ready before the next; record each with the version it was built from. Local scheduled jobs run the released copy only.
4. **Hardening controls re-verified.** A deploy can change behavior nothing in your change touched; an unpinned dependency is an untracked release input. A transient control is worse than an absent one.
5. **Share cards and listings:** read the preview metadata from the raw response of every public page; render vendor-supplied components in a real browser before release.
6. **Smoke, last:** health route and edge limits. It runs last because it can lock out your own address for a minute.
7. **Update published listings** after any change to an exposed tool surface.

## Tag and record

Tag after the checks, never before. The coverage map records the gate run, review rounds and these checks. The plan gets the new status; the previous release's narrative moves to the release history. The environments log records only environment events this release caused.

Release history section (dated, with references, never rewritten): shipped (what users received); data (changes applied, any exposure window); rounds and gates (findings, fixes, accepted items with backlog entries); rules it taught (moved into instructions or documents, named with a pointer); evidence (where the runs are recorded).

## Rollback, per runtime, planned in advance

Fixing forward through the checklist is the default. A rollback never rehearsed is named in the go/no-go of any release that might need it.

- **Code:** redeploy the previous version once it is known to run against the current schema; fix forward afterward.
- **A runtime the push does not build:** often a revert released through the checklist; an older version may be refused by design, so lift that guard deliberately for one deploy or release the revert.
- **Schema:** forward only. Never edit an applied migration; write a compensating one.
- **Configuration:** restore the last known-good value, and rebuild if it was compiled in. A screenshot records intent, not the live value.
- **A suspected leaked key:** rotate at once, update every copy a deploy reads, redeploy every runtime holding it, and log it. If the key is being used against you, revoke first.

## How you can tell it worked

- Every precondition has evidence or a recorded waiver, and the go message names every suite that did not run.
- Verification proved the reviewed build is serving, with an added and a removed probe, and code and data agree.
- A rollback path exists for each runtime, and unrehearsed ones were named in the go message.
- The release history and coverage map record the checks.
