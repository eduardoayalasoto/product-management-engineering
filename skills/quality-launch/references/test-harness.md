# Test harness: making a green result mean something

Purpose: arrange tests so that a passing run proves something real, define what the gate is, and keep results honest. A suite can pass against the wrong environment, wrong data or a stale build and prove nothing.

Use it when: you write or run tests, prove a fix, face a red or flaky run, or must answer "is it verified?". The map of what was verified is in `references/derive-tests.md`.

## The one question: what does each harness fake?

A bug survives exactly where every harness fakes the same side. Before adding a suite, write down what it makes real; if everything else fakes the same side, it re-covers old ground.

| Harness | Makes real | Fakes | Runs |
|---|---|---|---|
| Unit | Pure logic: authorization functions, schemas, limits, escaping, config validation | Data store, identity, browser | In the gate |
| Integration | The development data store: the applied schema, denial rules, cross-customer isolation, invariants and races through real queries | Identity (a stand-in behind the same seam) | In the gate |
| Schema catalog | Every relation and function, enumerated so future objects are covered | Identity, fixtures | In the gate |
| Browser, public | A real browser on a phone profile against the development data; the anonymous journey | Member identity | In the gate |
| Browser, authenticated | Real development identity and real sessions, one account per role | Mail | Local gate |
| Visual | A bounded release set of captures, plus a full sweep on request | Identity where a capture does not sign in | Outside the gate, on purpose |
| Live automations | The real model with each automation's tools | Nothing | Outside the gate: it costs money |
| Smoke | A deployed address, write-free | Nothing | After every deploy, last |

For a product with two halves (a back end and a client, or a host and the vendor tool it drives), defects needing both halves real, or a restart mid-journey, are invisible when each suite fakes the other side. Build one harness with both real that can kill a process mid-journey, plus a compatibility suite proving an old client works against the new back end.

## The gate

- Run the full local gate at phase end and before every deploy-like step: type checks, unit and integration tests, public browser tests, then authenticated browser tests, as applicable. Compare the actual script with this contract: a green script can omit a suite. The owner decides any narrower gate; record the choice, reason and revisit trigger in the plan.
- Visual, live and smoke runs sit outside the gate on purpose. Never skip a gap silently: name every suite that did not run in every preview and go message, with the reason and what brings it back ("Unit and integration passed; the authenticated suite did not run because the test environment is not configured").
- At stage end run the new and touched tests and the end-to-end tests of changed journeys; reserve the full gate for phases. A gate of a couple of minutes can run on every piece.

## Tests and documents are part of the change

- **A bug fix lands with a regression test run against the broken behavior.** It must fail before the fix and pass after; run the failing half. If it passes without the fix, the bug was not what the finding said: revert the fix and keep the assertion.
- Other behavior changes land with the tests they owe, placed in the harness whose "runs" column fits; say which in the summary.
- When a rule must hold for every input, test it as a property with a bounded run count and keep each counterexample as a regression test. When a rewrite must not change behavior, run old and new on the same generated inputs and list the approved differences; never use production data.
- Each stage lands end-to-end tests of the journeys it adds or changes; a scratch script leaves no durable check, and a mocked session tests data rules, not the signed-in journey.
- The builder runs its tests before handoff. A test changed to make it pass is named with the reason. The coordinator reruns touched tests at stage end and the full gate at phase end.
- Every change updates the document lines it made false; if a document disagrees with code you did not change, say so and let the owner decide which side moves.

## When a fix does not land

After two fixes that pass their checks and leave the reported symptom unchanged, stop. The model of the problem is wrong. Write down the explanations still standing, get one observation that tells them apart (a screenshot, a log line from the person's run, a one-minute question), and first confirm the person is running your build. Reproduce the original symptom before the next fix and keep that reproduction as the regression test.

## Boundary tests for features that touch data

Every data route refuses cross-customer access; once-only actions refuse repeats and quotas hold under a race; untrusted content renders hostile markup as text; replayable work runs twice and acts once; scoped tokens do only what their scope permits; every page renders once per role, with a foreign customer's identifier and signed out, as its permission row says; every new data function runs end to end once against the applied schema; deleting a fully populated customer account is tested as one test.

## Reporting a run

- Read every exit code from the log, never the notification: a wrapper can report success while the command inside failed. The gate is the exit code, not the printed counts.
- An inherited report is a claim; rerun the gate before repeating a count.
- Copy a red run's failure artifacts before rerunning, since the runner can erase them.
- A green run that flakes is not a pass. Record both the red run and the green one after it. A flake goes in the backlog at first appearance and is due for a fix at its second. Never cure one with a sleep, a retry until green or a skip. A failure whose duration equals its time budget is a hang until shown otherwise.
- The coverage map is written by whoever ran the gate and nobody else.

## Rules most often missed

- A fallback in a test is a bug in disguise: assert the one true path.
- A pin must not pass against a dead branch: assert the whole condition and watch it fail under mutation.
- A new precondition (something a person must do before the product starts) breaks harnesses the hosted pipeline does not run: seed it everywhere and run those suites before release.
- Test sign-in as a new user meets it, with no saved credential on the machine.
- A reused server can be a build from before your change; when an assertion disagrees with source you just edited, check what answers.
- The developer's local configuration is a harness default: pin every optional setting a suite's meaning depends on.
- A document-structure assertion cannot see a layout; layout claims need geometry and a person looking.
- A check that covers a class names who can reach the state.
- Nothing else touches the gate's data while it runs: run browser suites one at a time, and keep background workers and parallel sessions away from test accounts.
- Never test against production data or credentials; only the write-free smoke touches production.
- A suite outside the gate rots silently; update visual specs in the same stage as the screen.
- Generated files can arrive rewritten by the tool that wrote them (shell substitution inside commit messages); generate through the fewest layers and read the bytes produced.

## How you can tell it worked

- Your own run covered the touched tests, or the full gate at phase end, and you read its exit code.
- Each new test sits in the harness whose "runs" column says where it runs, and the go message names every suite that did not run.
- Each bug fix has a regression test shown to fail before the fix.
- The coverage map was updated from the full gate run, including red runs beside their green re-runs.
