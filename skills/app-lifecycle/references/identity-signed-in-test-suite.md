# Identity: the real-session browser suite

Purpose: The identity provider's half of a real-session browser suite: global setup per shape, signing in, locators and rules from bugs. It extends `references/identity-production.md`.

Use it when you build or debug the signed-in suite. Headers and keys are in `references/identity-headers-and-public-keys.md`; traps are in `references/identity-gotchas-and-records.md`.

## The authenticated suite

It runs a real development instance and a real session: sign-in through the provider's own component, the member's own screens, one account per role in one organization (organization shape), and the anonymous public beside them. It fakes only mail, using test-subaddress emails with a fixed code. Two variables, one value to set: a test email carrying the test subaddress, and the verification code a development instance accepts while test mode is on. Every other account is derived from the first, so there is no mailbox and no real person. Neither is in the app's schema; the suite checks them. Use development instances and test accounts only, never a real user's credentials, never production.

**Global setup, organization shape.** Before any browser opens: fetch the provider's testing token (bot protection refuses a headless browser without it); create the test users if missing; create an organization for each and land it past the choose-organization task (required membership makes a session without an organization pending, treated as signed out); give each secondary role its membership in the first admin's organization so real members with different powers exercise the matrix; delete everything those accounts own. Teardown deletes it again. A run starts from nothing and leaves nothing, and running it twice in a row is the check.

**Global setup, individual shape.** Refuse to start unless the test email carries the subaddress and the code and secret key are set; fetch the testing token; find the user through the backend API and create it when missing, skipping password and legal checks. No organization, no task, no second role. It never creates the workspace row: the session seam does on first sight, the path a real user takes. The reset is not yet proven in this shape; a suite whose assertions depend on rows an earlier run left deletes what the test workspace owns in setup and teardown.

**Signing in.**
- Sign in through the provider's own sign-in component, not a helper that bypasses it: this suite has to notice when the component stops working.
- Wait for the "prepare first factor" event before filling the code, never for the input to appear: the box renders while the code is still being sent.
- After every navigation wait for the provider's client to load before the first click. Wrap the fixture's goto so no test can forget. The stored session token is long expired by then and the script replaces it once loaded; a server action sent earlier answers signed out.
- Record any server-action response carrying a signed-out auth status header and throw in afterEach. That names a development instance's silent refusal; it does not prevent it.
- Assert the front door: sign-in lands on the member home directly; a signed-in visit to the landing stays; a signed-out request to the member home lands on sign-in with a redirect parameter.

**Screen captures.** A sign-in token (backend API, per test user) opened as a ticket parameter on the sign-in URL lets a capture crawl into a development test account. Run it after global setup, with the testing token, as a user already landed past the choose-organization task (a headless crawl cannot finish it, so a pending session means setup did not run and the crawl stops). The token is a credential: keep it out of chat, hand-offs and commits.

**Locators.** The provider's wording loads from its CDN at runtime and is not in your tree, so it is not contract: a release rewords a button and every text locator fails against a working product with nothing in version control to explain it. Locate controls by element-key class, the same keys the appearance setting targets, and measure a vendor's keys, state classes and painted surfaces from the rendered DOM, never from types, docs or names. Below its breakpoint the organization profile hides navigation instead of unmounting it; open the menu first and scope the lookup to visible elements.

**Rules from bugs.**
- A browser worker inherits the environment of the process that spawned it and nothing after, so fetch the testing token in global setup, not a setup project.
- A sign-in that succeeds while the wait for the member URL times out is the symptom of accounts not landed past the choose-organization task.
- Rule out test mode first when the signed-in suite goes red at sign-in while the public suite is green: with it off the provider mails a real code and every sign-in stalls at the code step with "incorrect code", while the user and keys look fine. The testing token is bot protection, not test mode.
- Run the signed-in and visual suites one at a time: they share test accounts and each resets what they own.
- Never create a real charge; check a paid tier by hand once with the test card.

Done when the signed-in suite passes twice in a row, the public suite still passes without any test variable, the test docs and coverage map describe what exists, and the permissions doc holds a matrix the owner can read plus a "not implemented yet" section they believe. Shape the journey for real use: one sequence with more than one actor in it at the same time (a member on a desktop and the anonymous public on phones in one room).

## How you can tell it worked

- The signed-in suite passes twice in a row and fails loudly when test mode is off or a server action is refused.
- The public suite passes with no test variable set.
- Locators use element-key classes, never provider wording.
