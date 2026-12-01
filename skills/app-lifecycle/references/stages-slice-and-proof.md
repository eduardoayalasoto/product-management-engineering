# Stages 5 and 6 in detail: first real slice and browser proof

Purpose: The long middle of the lifecycle, where sample screens become a real product behind sign-in and the permission matrix is proven in a browser.

Use it when you are building the first real slice or proving the permission matrix. The first deploy (stage 7) is in `references/stage-publish.md`.

## 5. The first real slice

**Produces.** Sign-in that lands on the member home and sends a signed-out visitor to sign-in and back; workspaces; the first migration; the member's own resources; the public surface, if any, from screen to table; the signed-in browser suite with each journey as a test; the core docs. It is the long stage.

**Done when** a person can:
- sign in as two members of different workspaces and not see each other's data;
- take the public action from a phone without an account, where an anonymous public exists;
- take the product's once-only action and be refused it a second time;
- submit `<script>alert(1)</script>` and see it as text;

and each journey has a committed end-to-end spec whose signed-in steps sign in through the provider's own component on its development instance, with an account per role. The signed-in suite passes twice in a row as two separate invocations with their own setup and teardown (a suite that only passes on a clean database is not a suite), and the public suite passes with no identity variable. The architecture, flows, permissions and variables docs and the coverage map describe the slice (`/pm:records`); false doc lines are corrected; the plan's line records completion against this done-when. Nothing is deployed, so the release checklist is not owed.

**Doing it well**
- When content arrives from an integration (events, traces, imports), ship example data a workspace can load and remove, filling every screen; a product that starts empty cannot be judged.
- Stop if setup does not point only at development: the connection string names development, nothing is linked, the development database has no tables, the environment file is filled.
- Plan in one page and wait only for unresolved owner decisions. The plan names the workspace table (keyed to the organization, or in the individual shape to the user), the authorization functions and the first migration (`/pm:access-control`).
- Apply the first migration with the command-line tool, target spelled out, named after the version the ledger records.
- Screens keep their shape; what changes is where data comes from and how people authenticate. Use the provider's own components, styled to the design, never rebuilt.
- Implement each journey once, then rerun it through the gate. Include simultaneous actors where the product has them (a desktop member and anonymous phone users sharing a resource). Mocking the session does not test sign-in; paid or real-inbox steps stay in live or operator suites with surrounding steps gated. A run of many reviews and deploys with no running-app browser test proves little.
- Organization shape: the harness's global setup creates an organization per test account, lands it past the choose-organization screen, and gives each further role its membership in the first account's organization. A sign-in that succeeds while the wait for the member URL times out is the symptom of a harness that did not. Individual shape: each test account is its own workspace, with no second role.
- Check by hand without inboxes: addresses shaped like a test subaddress accept the test code, so one person can be two members. "Phone" means device mode until a deploy exists.
- End with one summary: what exists, what the tests cover, what was left out, how the owner checks by hand. Pass the agent instructions over once here; it is where they first meet real code (`/pm:delegation`).
- Then keep going. The owner uses the product and sends a flat list of what should happen (not how to build it); that is the normal working mode from here on.

## 6. Browser proof

**Produces.** The permission matrix proven in the browser by extending stage 5's suite: who may do what, what is refused, what is not built yet.

**Done when.** Every matrix row is exercised by a real member of its role; every page renders, refuses or redirects to sign-in as its row says for each role, a member of another workspace and a signed-out visitor; touched and new tests pass; the test docs and coverage map describe the proof; the permissions document holds a matrix the owner has read and a "not implemented yet" section the owner believes.

**Doing it well.** Read the permission document against intent; this is the part to slow down for. The matrix is the base for every future test and automated review; without it the agent cannot tell a bug from a feature. Ask two questions per row: is this what I wanted, and does the code do it or does the document only say so? Unresolved policy choices go to the owner as decisions; while the owner's read is pending this done-when stays open without holding the next stage. A permission that exists in the model but is held by nobody goes under "not implemented yet", not in the matrix as though it worked. A wrong row is fixed by one sentence from the owner, and the agent changes code and document together.

## How you can tell it worked

- Two sign-ins of different workspaces cannot read each other's rows, and the signed-in suite passes twice in a row.
- Every permission-matrix row maps to a passing browser test or sits under "not implemented yet".
- The owner has read the matrix and believes the not-implemented section.
