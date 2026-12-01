# Release gate

Purpose: define how a change ships. The owner says go; the team supplies the evidence. This file holds the principles and the order of gates; the detailed preconditions, go/no-go message, promotion order and rollback are in `references/release-readiness.md`; go-live specifics are in `references/launch-checklist.md`.

Use it when: anyone says "push it", "ship it", "release it", or calls a stage or phase done. It applies to code, data products, configurations and packaged deliverables alike; keep each rule's principle and swap the mechanism for your stack.

## The product's own rules first

Use the project's named lines of work, gates, backlog and record files; these rules are defaults where it is silent.

## Two lines, named once

Name the working line (where stage work lands) and the release line (what production serves) in the release document at the first publication, and nowhere else. Move the release line only by fast-forward, after the local gate, independent review and the owner's go. Until a release line exists, publishing to the working line counts as a deploy.

## The product's records

| Record | Holds |
|---|---|
| Plan | Phases of stages, each with a done-when, preview status and the one current status |
| Backlog | Deferred work with its reason and the trigger that reopens it |
| Coverage map | What was verified, by which run (`references/derive-tests.md`) |
| Integrations record | Each provider's configuration, with screenshots |
| Environments record | Which deployment uses which data store, identity instance and keys, with a dated event log |
| Release history | One dated section per release, never rewritten |

## Stage and phase close

- **A stage** closes with the coordinator's checks: run touched and new tests, confirm the end-to-end tests of changed journeys, read the diff, look at changed screens at phone and desktop widths and in each theme. The builder never substitutes for that look. A stage owes no full gate or fresh review. Mark it done when its done-when holds from your own evidence, or write what keeps it open.
- **A phase** closes in order: (1) the full applicable gate; (2) explore added or changed journeys and screens, with a rendered check, and for a new or materially changed journey a newcomer walkthrough and critique; fix visual defects first; (3) document check in check mode, reporting disagreements without rewriting (`references/document-app.md`); (4) independent review of the whole phase, fresh rounds until the bar holds, Lows listed for the owner, full gate rerun if a fix followed the last run (`references/independent-review.md`); (5) publish the cleared state to close the series (before hosting, keep it local); (6) offer the owner a preview and record whether each visible phase was tried.

## What each moment owes

| Moment | Owes |
|---|---|
| Publishing to a branch or target that deploys | The full applicable gate and a clean independent review covering everything the publication adds; the publication closes that round. "Just push it" is a go for the push it names, so name back any open item |
| A promotion to production | Every precondition, then go/no-go, promote, verify (`references/release-readiness.md`). Going live is the first promotion |

## What counts as evidence

- Read the exit code from the log, never the notification. The gate is the exit code, not the printed counts.
- An inherited report is a claim. Run the gate yourself; take the release subject from version history.
- The coverage map is written by whoever ran the gate and nobody else.
- Delegated work is unreviewed work: read what comes back. Product decisions, acceptance of findings, stage completion and operational changes (deploys, applied data changes, provider settings, secrets) stay with the accountable person.
- What was left out is stated: preconditions the owner waives are recorded as waived, never ticked.
- A caveat is a claim about the world; before saying something has not happened, look where the evidence would live.

## Independent review is mandatory at every release

Before every deploying publication and again before production promotion, however small the change and green the gate. Cover the whole unreleased range in round one, then only changes since the last round, and repeat until no INTRODUCED finding above Low remains and no High or Critical of any age is open. Pre-existing findings go to the backlog with reason and trigger; High and Critical are fixed now. If no qualified reviewer can run, stop the release (`references/independent-review.md`).

## Static audits: proposed, never run unasked

Propose security and performance audits on the release's changes at each release and wait for the request; a whole-product pass only for the first release, after a large refactor, or on request. Fix or backlog findings; record declined audits as declined (`references/static-audit.md`). Decline an audit's advice to rewrite records maintained with each change; use the check modes.

## Data and schema changes

Never rely on a publication to apply them, or not to. Record whether the platform's integration applies changes on publish. Unread means on. Apply pending changes by the controlled route after the owner's go and before the publication, reread the ledger, and keep files you do not intend to run out of the pickup folder. Reach production only by its explicit connection details.

## Sell only what runs

One list marks each area of the product live or not yet; every page that sells or promises reads it (plans, checkout, terms, privacy text, footer). What is not live says so and shows no sample data pretending to run. A test fails while anything sold as live is unbuilt; it runs outside the normal suite so no switch can disable it, passes on the exact version before production billing exists and at every promotion, and the flag flips the day the thing goes live.

## The owner's preview

After phase checks and any closing deploy, send a link and a short list of actions with expected results ("Upload a 6 MB photo as the logo: the page shows it sharp"), plus what is unbuilt or unverified and which phase brings it. Every preview and go message names each suite that did not run, with reason. Preview feedback goes into the phase in flight and does not block the next. "Ready to test" means installed on every surface the owner uses.

## Verify: the build serving is the one you reviewed

A failed build can leave the old version serving. Prove the new one serves by checking something the change adds and something it removes. Deploy only from a clean copy at the release line's tip. Reverify hardening controls after every deploy, since a deploy can change behavior nothing in your diff touched. Run the smoke last. Tag after the checks, never before.

## Any release, not only a web deploy

Packages, installers, listings and clients with back ends follow one ordered, logged checklist: each step with its command, pass criterion and evidence; skips written down with reason; a wrong list corrected in the same pass. Use the script where one exists. The owner decides that a release happens; an authorization is spent by the release it authorizes. The version is a patch unless the owner said otherwise. Ship the back end first when a client needs new back-end behavior, and keep every back-end release usable by the last published client. Nothing unreleased is described in the present tense.

## Never

Force-move the release line; promote with an unapproved omission, a stale document or an unrun gate; smoke-test with a real person's credentials or against production data; apply data changes through a console; deploy from a copy that is not the release tip; hand-roll a scripted step; infer a go; announce a listing before it serves the version.

## How you can tell it worked

- The reviewed version serves in production, proven by an added and a removed probe, not only a deploy log.
- The owner gave an explicit go after the preview, and every suite that did not run was named.
- Every skipped precondition is recorded as waived, with a reason.
