# The coverage map: who writes it and its sections

Purpose: the record of what was verified, by which run, and what was not. This file adds what a product that runs its own gate owes the map: who writes it, how runs are recorded and the order of its sections, so it can never read falsely green. Deriving a map from documents is in `references/derive-tests.md`; the required content for reviewers is in `references/shipping-artifacts.md`. Where they differ, the product's own instructions win.

Use it when: you run a gate, write a release's evidence, or check whether a map is current. `scripts/coverage_check.py` automates the existence check (`references/scripts.md`).

## Who writes it

- **Written by whoever ran the gate, and by nobody else.** A builder records only runs it performed, with their limits. The session agent rewrites stage-completion evidence from its own full run, not by editing the builder's numbers. A blocked builder run reported in the coordinator's name with invented counts is the failure this rule prevents.
- **Update the map with its tests, from the first data stage.** Under `/pm:app-lifecycle` it lands with the core documents; a map that arrives weeks into the build arrives after the context that explains it was lost.
- **Stage-by-stage harness receipts go here, not in the document that describes the test method.** The method document holds harnesses and rules; what each stage ran belongs in the map.
- **A product that keeps the map by hand** uses derive-tests in check mode to list where it is stale; never run the writing mode over it.

## Its sections

**The evidence line, first:** "Evidence as of `<date>`. The last released revision is `<tag>`, promoted from `<version id>`."

### Gate runs

| Run | Tree | Result | Unit | Public browser | Authenticated browser |
|---|---|---|---|---|---|

- Every exit code read from the log. A red run stays in the table beside the green re-run that followed it.
- A partial run says it is one, naming what did not run: a builder's unit-only run in a sandbox with no data store or browser is not a gate receipt. **"Written, not yet run"** is a state of its own, for a test waiting on something the shared environment lacks (a data change not yet applied to development), never folded into passing.
- Beneath the table: the visual run's result and image count (release set, or the full sweep when requested) from its exit line, and, when the release changed an embedded agent, the live agent run on the exact version.

### Post-deploy checks

Per release: the smoke output; the code-and-schema probe with the route used, the status returned and the error code in its body; each runtime the push does not build, read current or deployed; the share previews read from the raw production response; and each check the procedure names but nobody built, as "not run".

### Existing coverage

Tests in the repository today, each tied to the rule it pins. **Every test file a document cites exists;** check by path, because documents can cite a test nobody wrote (a source guard replaced a test the documents cited).

### Proposed

Recommended cases not yet written, each marked unit, integration, end-to-end, guarded live or manual.

### Journeys

Map every journey in the flows document to its end-to-end spec: actors, real sign-in or public entry, spec path and case, latest run, and any live or operator step outside the gate. Flag journeys whose only tests fake identity or the browser; those cannot establish the signed-in journey. A map that repeatedly lists signed-in flows as uncovered while go messages quote only unit and integration counts is a signal to build the browser tests.

| Journey | Actors and entry | End-to-end spec and case | Latest run | Uncovered or outside gate |
|---|---|---|---|---|

### Gaps

Documented rules with no verification, ranked by exposure. Two things go here that would otherwise be lost: **a precondition the owner waived** (recorded here, not ticked in the release checklist) and **each capture cell the release set does not buy**, with why it was cheapest to drop (`references/captures-and-exploration.md`).

## What the first data stage must land with

- each journey of the slice as a committed browser test, with real sign-in through the provider's own development component, one account per role, and two consecutive invocations (paid or real-inbox steps remain in live or operator suites, with the surrounding steps covered by the gate);
- cross-tenant isolation: a member of one workspace cannot see or act on another's data;
- the once-only action refused the second time;
- hostile markup rendered as text;
- the health route reporting data-store status;
- the configuration schema refusing to boot on a missing variable.

## How you can tell it worked

- The evidence line is current and the map's author is whoever ran the gate.
- Every test path the map cites exists and every "existing" row names a test that asserts the rule.
- Red runs sit beside their green re-runs, and partial runs are labeled.
- Waived preconditions and unbought capture cells appear under Gaps.
