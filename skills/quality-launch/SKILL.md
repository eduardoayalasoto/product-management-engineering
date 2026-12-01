---
name: quality-launch
description: "Use before delivering anything to a client or user, before a launch, or when auditing whether what was built matches what was intended. Covers the intended-versus-implemented audit, deliverable verification levels (Declared, Seen, Tested, Accepted), the pre-delivery QA checklist, the approvals record, the launch gate (evidence, independent review, owner preview, rollback plan, communication) and user-facing release notes. Provides templates for the QA checklist and approvals."
---

# Quality, approval and launch

## Quality: intended versus implemented

The costliest defects live in the gap between what was meant and what exists. A generic checker does not know what was meant; this review does, as long as the intent is written down.

1. **Establish the intent.** Read the product documents (artifacts, specifications, access rules, data policy) as **claims to verify**, not as proof. If they are missing or stale, that is the first finding.
2. **Gather evidence of what is implemented.** Cite the file, table or screen that meets or breaks each claim. "It is probably handled elsewhere" is not evidence.
3. **Compare one boundary at a time** (who can access what, what data is stored, what is charged, what is shown).
4. **Rank by importance.** It matters if it lets someone reach data, money, infrastructure or another customer they should not; cosmetic issues do not.
5. **Every finding cites both sides:** the documented intent and the evidence of what is implemented. If one side cannot be cited, it is a question, not a finding.
6. Anything that exists but is undocumented is also flagged: the documentation is stale.

Never invent an intent to manufacture a gap. If the document is silent, say it is silent.

## Verification levels for a deliverable

| Level | Meaning |
|---|---|
| Declared | Someone said so |
| Seen | Observed working in the agreed environment |
| Tested | A test or case was run and the result kept |
| Accepted | Validated in writing by the person who will use it or approves it |

"Done" requires at least **Seen** for internal work and **Accepted** for a client deliverable.

## Pre-delivery checklist

Template: `assets/qa-delivery-checklist.md`. Minimums:

- The "Done when" criterion is demonstrated.
- Data is correct and sourced.
- No information outside the authorized boundary.
- Client standards audited (`/pm:client-governance`).
- Documentation matches what was built.
- Independent review done (someone who did not build it).

## Approvals

Template: `assets/approvals.md`. For each deliverable record: who approves, what they were shown, when, how it was recorded (email, ticket, minutes) and any contractual deadline. If an approving area does not respond, escalate the same day and document the agreed alternative route.

## Launch gate

Applies to anything that goes into real use, not only a web deployment.

1. **Stage complete:** earlier gates are demonstrated or have a recorded exception.
2. **Own evidence:** whoever launches re-runs the checks; an inherited report is only a claim. Read the real exit code, not the summary.
3. **Independent review:** someone (or something) other than the author reviews everything that ships, repeated after each fix until no serious findings remain.
4. **Owner preview:** the approver sees the product as the user will see it before launch.
5. **Rollback plan:** how to return to the previous state, who decides, and how fast.
6. **Communication:** who tells whom, when and with what message; support is ready.
7. **Skipped items are stated:** preconditions the owner waives are recorded as waived, never as met.
8. **No launches on days the profile forbids** (for example, Fridays).
9. **Verify the service:** after launch, confirm that what is being served is what was reviewed.

## Release notes

Written for the user, not the team: what changed for them, how it affects them, what they must do. No jargon or internal identifiers. The full procedure and template are in `/pm:cadence`.

## Reviews and audits

Independent review applies at every size of change: a fresh reviewer, a mechanically computed subject, triage of every finding before acting, and a stopping rule (no introduced finding above Low, no High or Critical of any age open). Static security and performance audits are proposed at each release and run only on request. The ship check chains documents, operating instructions, reviews, audits and the coverage map into one packet for sign-off.

## References

| File | Use it when |
|---|---|
| `references/release-gate.md` | Anyone says "ship it"; you need the gates per stage, phase and promotion, what counts as evidence, or the any-release checklist |
| `references/release-readiness.md` | Promoting to production: preconditions, go/no-go message, promotion order, verification, release history, rollback |
| `references/launch-checklist.md` | First launch or a launch to a new audience: resources, people, support, monitoring, launch day, first days |
| `references/independent-review.md` | Setting up or running a review round, triaging findings, deciding when to stop |
| `references/code-review.md` | Reviewing work for defects where two parts must agree; the correctness lenses |
| `references/intended-vs-implemented.md` | Comparing documented intent with what exists |
| `references/shipping-artifacts.md` | Defining the documents that make a built product reviewable |
| `references/document-app.md` | Writing system documents from the product, or checking them without writing |
| `references/derive-tests.md` | Building the coverage map and test cases from documented rules, or checking the map |
| `references/test-harness.md` | Writing or running tests, a red or flaky run, or answering "is it verified?" |
| `references/static-audit.md` | Choosing and scoping a security or performance audit |
| `references/security-audit.md` | Auditing trust boundaries, access control and data exposure |
| `references/performance-audit.md` | Auditing queries, payloads, indexes and caching for growth |
| `references/ship-check.md` | The user wants the full "is this safe to ship?" pass and a packet |
| `references/release-runbook.md` | Releasing anything beyond one deploy (package, extension, installer, listing, client plus back end): one logged checklist, who decides, back end first |
| `references/release-docs-and-backend.md` | Steps 5 to 7 of a release log: documents staleness pass, backlog sweep, the back end first |
| `references/release-channels.md` | Publishing to a registry, store, directory or plugin source: leak check, artifacts, availability, installations in the field, issues, contributors |
| `references/release-deployments.md` | Proving the new build serves, code and schema agree, every runtime the push does not build is current; data changes, previews, rollback per runtime |
| `references/release-data-and-rollback.md` | Data changes, early previews, authenticated canaries, rollback per runtime |
| `references/go-live-guards.md` | The first promotion in order, the paid-launch check (sell only what runs), the health route and monitor, new guards and hosted checks |
| `references/release-records.md` | Setting up the plan, backlog, environments record and release history; check modes without overwriting maintained records |
| `references/edge-and-hosting.md` | Edge limits, client addresses, deferred work, redirects, or a deploy that changes behavior with no diff |
| `references/test-harness-layout.md` | Adding a harness, defining the gate, testing a client with its back end, building the signed-in suite |
| `references/test-authenticated-suite.md` | Building or repairing the suite that signs in as real accounts |
| `references/test-rules-reading-runs.md` | A red, flaky or suspiciously green run; writing assertions and fixtures; testing data-layer denial |
| `references/test-rules-environment.md` | Wrong build served, per-machine differences, stopped runs, layout assertions, generated test files |
| `references/test-rules-browsers.md` | Layout assertions, viewports, waits on forms and lists, same-origin checks |
| `references/captures-and-exploration.md` | Setting up captures, reading a gallery, planning the pre-release look |
| `references/coverage-map.md` | Writing a release's evidence, deciding who may edit the map, its sections |
| `references/external-creates.md` | A change that creates objects in a system you do not control |
| `references/vendor-surfaces.md` | Third-party components or responses, API contracts, link previews, icons |
| `references/correctness-lenses.md` | The thirteen correctness lenses with probes; a clean round you doubt |
| `references/review-subcases.md` | Performance or security as a review dimension, or a product with no web surface |
| `references/review-subject-scope.md` | First-release or oversized review subjects, merges, reviewing beside the next phase |
| `references/review-triage-cases.md` | Deciding what findings are worth, repair versus removal, a mechanism that keeps drawing findings |
| `references/reviewer-setup.md` | Choosing a reviewer or fallback, isolation checks, a round that stopped short |
| `references/scripts.md` | The review-subject, release-log and coverage-check scripts |

## Related skills

`/pm:records` for evidence levels and the decision log, `/pm:capacity-changes` for scope changes found during review, `/pm:risks` for risks that review surfaces.

## How you can tell it worked

- No deliverable reaches the client without a completed checklist and a recorded approval.
- Every quality finding cites both the documented intent and the implementation evidence.
- Every launch has a written rollback plan and a list of waived preconditions (possibly empty).
- Release notes contain no internal identifiers.
