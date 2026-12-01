# Derive tests and the coverage map

Purpose: turn documented intent into concrete test cases and a coverage map that says what is verified, what is only proposed and what is not covered, so audited gaps do not reopen. In check mode, report where the map is stale without rewriting it.

Use it when: someone asks "what should we test?", you need a coverage map, or you must know whether the existing map is current. Needs documented intent first (`references/document-app.md`, `references/shipping-artifacts.md`).

## Mode 1: Derive

1. **Read the intent and the tests that exist.** Read the system documents as unverified claims, then inventory what the existing tests assert and what runs in the project's gate today. Distinguish existing coverage from proposed coverage; if there are no tests, say so plainly. Where intent is absent, say so; never invent rules to test.
2. **Extract rules worth testing:** access allow and deny cases, especially boundary crossings; input validation and output encoding; idempotency of jobs and deduplication keys; fail-closed defaults (errors, timeouts, empty caches and flag paths must deny); exactly when a message sends, a write commits or a paid action fires; public-data-only constraints; output contracts and tool limits of automations, with a test for every limit the automation card marks as enforced. Skip cosmetic behavior; test rules whose failure harms someone other than the actor.
3. **Build the coverage map.** A row is "existing" only if a test asserts the rule today. One row per use case: rule, expected behavior including the negative case, evidence (document and location), test type, status (existing, proposed, none). Test types: unit; deterministic integration against a dependency the product owns for testing; end-to-end (the running product used as its user meets it, with a real session for signed-in steps); guarded live (a real external service, behind an explicit switch); manual (visual or judgment). Map each documented journey to the end-to-end test that exercises it, reading what it asserts and how it signs in; flag journeys covered only with faked identity or a faked browser, and record paid or real-inbox steps left to live or operator suites.
4. **Propose tests.** For every rule a deterministic test can pin, give name, arrange-act-assert intent and the negative case it must reject, grouped by document or flow. Prefer the smallest test with one clear assertion per boundary. A pure helper complements testing the real enforcement point; it never replaces it.
5. **Recommend the gate.** Follow the project's stated gate policy and record its source; if the deterministic set is not inside it, report that as a finding. Where no policy exists, recommend deterministic suites gate every change, guarded-live tests stay opt-in and never block, and merges require green. Draft pipeline or branch-protection changes only when asked, and get approval before applying.
6. **Report in four separate sections:** existing coverage, proposed tests, gaps ranked by what crossing them exposes, and journeys.

## Mode 2: Check only

Compares the map with the documents and the tests; writes nothing and runs no tests. A row is stale where: a documented rule has no row or the row cites a rule no longer stated; a row marked existing names a test that is gone or does not assert the rule; a test pins a rule the map marks proposed or none; a cited path, test name or gate command no longer matches; a documented journey has no end-to-end test or only faked coverage. If no map exists, list that and still list journeys without end-to-end coverage. Leave the choice of which side is wrong to the owner.

```
Coverage check: [scope] - check-only, nothing written
### Stale entries
1. [rule or row] - Map says: [entry] - Documents or tests say: [what] - Owner decides: fix map, document or test
### Not checked
### Journeys without end-to-end coverage
### Summary
[date], version [id], scope; [N] rows read, [N] stale, [N] not checked. Tests read, not run.
```

## The map: who writes it and its sections

- **Written by whoever ran the gate, and nobody else.** A builder records only runs it performed, with their limits. Whoever clears the work rewrites completion evidence from their own full run.
- Start with the evidence line (date and last released version), then: **gate runs** (every exit code read from the log; a red run stays beside the green re-run; a partial run says it is partial; "written, not yet run" is its own state), **post-release checks**, **existing coverage** (every cited test file exists), **proposed**, **journeys** (journey, actors and entry, test and case, latest run, what is outside the gate) and **gaps** (including preconditions the owner waived and capture cases not bought).
- The first stage that introduces data lands at least: each journey of the slice as a committed end-to-end test with real sign-in per role; cross-customer isolation; once-only actions refused the second time; hostile markup rendered as text; the health check reporting data-store status; startup refusing to boot on a missing required setting.

## Notes

- A flaky test of any type leaves the gate until fixed; otherwise people ignore the gate.
- Derived tests keep an audited gap closed: audits find today's gap, tests stop tomorrow's edit from reopening it.

## How you can tell it worked

- Every documented rule has a row; every row marked existing names a test that asserts it today.
- Gaps are ranked and journeys name their end-to-end test or their gap.
- In check mode nothing on disk changed and both sides of each stale entry are cited.
- No rule was invented where the documents are silent.
