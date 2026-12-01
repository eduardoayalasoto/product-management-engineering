# Harness layout, the script contract and the authenticated path

Purpose: how the suites are arranged so each fakes something different, which commands make up the gate, how a product with two halves is tested, and what the signed-in browser suite needs. Folder and script names are a suggestion.

Use it when: you add a harness, define or audit the gate, test a client and back end together, or build the suite that signs in as real accounts. The principles are in `references/test-harness.md`. The signed-in suite is in `references/test-authenticated-suite.md`.

## Every harness

Before adding one, write down what it fakes. If every other harness fakes the same side, it re-covers ground.

| Harness | Real | Fake | Runs |
|---|---|---|---|
| Unit | Pure modules: authorization functions, schemas, hashing, limits, escaping, the configuration schema, source guards that refuse a pattern in the tree, edge-rule numbers | Data store, identity, browser | gate |
| Integration | The development data store: applied schema, denial rules, cross-customer isolation, invariants and races through real queries (not a migrate-from-zero test unless one is added and named) | Identity, behind the same seam | gate |
| Schema catalog | Every relation and function enumerated from the catalog so future objects are covered: row rules on, grants, no privileged function beyond a pinned list | No identity, no fixtures; one read-only query against the database the app's own connection names | gate |
| Browser, public | A real browser, phone profile, the development data; the anonymous journey | Member identity | gate |
| Browser, authenticated | The identity provider's real development instance and real sessions, an account per role | Mail (a test address and fixed code) | local gate |
| Visual | A bounded release set of captures (one width and one theme per row) and, on request, a full sweep; 320 is an assertion width, never a capture width | Identity where a capture does not sign in | outside the gate, on purpose |
| Live agents | The real model with each agent's instructions and request-scoped tools | Nothing | outside the gate: it costs money |
| Smoke | A deployed address, write-free: health, then each edge rule tripped with writes that write nothing | Nothing | after every deploy, last |

The schema catalog suite names its target by the connection the app uses, never by a link or config file, skips loudly when it names none, and its **first assertion is that the product's own tables exist**; every other catalog assertion expects an empty list, so against the wrong or an empty project they all pass.

## When the product has two halves

A back end with a client, or a host and the vendor tool it drives. Same question, more columns: say for each harness which of back end, client, host and driven tool is real, stubbed or absent.

- **A defect needing both halves real, or a restart, is invisible when every suite fakes the other half.** Build one harness with both real that can kill a process mid-journey (new session, send, second session, refresh, host restart, reconnect). It runs locally only, so record every repository's version and any uncommitted changes in the sibling tree with its result.
- **Two DOM suites, one on each side of a wire, cannot see the wire.** A journey that crosses it needs a browser harness that asserts the arrival.
- **An old client must keep working against a new back end.** A compatibility harness drives the real client page against a stub that speaks only the last published client's message set, from a **frozen fixture**. It asserts the page boots clean, an affordance the old side cannot feed hides itself, the new side sends nothing the old one would drop, and (the contrast case) a host that does send the new message gets the feature, so the gate cannot pass by breaking it.
- **Replay real captures:** record the driven tool's stream from the tool itself and replay it in the browser at phone and desk width.
- **A check that costs money or buys real resources is an operator check**, outside every gate and run on purpose after the change it covers.
- **Pair the unauthenticated smoke with an authenticated canary** on dedicated credentials after any deploy touching sign-in, sessions, ownership, entitlements or connection admission.
- **When hosted checks run a subset of the local gate,** write down what they leave out and why, and put the local run's commands and results in the review request, so a reviewer can tell an unrun gate from a failure.

## Browser configuration and the shared server module

- **Two configs, not two projects in one:** the public suite and the authenticated suite, so the public one needs no identity.
- **One shared server module** declares the build directory, the port and the app address, and every optional setting a suite depends on, each pinned on or off, so the developer's local environment file cannot decide what a suite asserts. It **never reuses an existing server**: a busy port fails loudly instead of testing an old bundle.
- **The browser suites build into their own directory and serve on their own port,** so they never fight a development server you have open.
- **Pin the color scheme in all configs and say why.**
- **A suite whose screens show a secret turns off trace and video,** because they keep what the page showed. Screenshots stay off unless a capture must show the screen; then mask the secret's element or revoke the secret in a final step so the image holds a dead one. Where the runner only allows trace as a whole-file or whole-config setting, give the secret screen its own file or revoke the secret when the run ends.

## The script contract

- **typecheck** covers the tests too, with no incremental cache. **test** is unit plus integration; split the integration suite out (still inside the gate) when it needs a credential the unit run must not have. **e2e** and **e2e:auth**. **visual** outside the gate. **smoke** with the address always explicit.
- **gate** runs the applicable contract at phase end and before deploying pushes, in that order, for the product's shape and stage. Compare the real script with this contract; the owner decides any smaller set, recorded in the plan with reason and revisit trigger. A unit test can fail when the gate script stops invoking a browser suite (check what the commands execute, aliases included). Names here match the real scripts; a script that does not exist is not listed.
- With no hosted checks, the local gate is the gate; if hosted checks exist they run the gate minus the authenticated suite, and that gap is covered by the local gate, never a silent skip.

## How you can tell it worked

- Each harness has a row naming what it makes real and what it fakes, and the gate script matches the contract or records the owner's narrower choice.
- The authenticated suite passes twice in a row as two separate invocations.
- A compatibility test fails when the new side sends something the frozen old client would drop.
