# The authenticated browser suite

Purpose: what the suite that signs in as real accounts needs, what it resets, and the three rules for the sign-in itself.

Use it when: you build or repair the signed-in browser suite. The harness table and the gate are in `references/test-harness-layout.md`.

## The authenticated path

The suite that signs in as real accounts on the identity provider's development instance.

- **Two settings and no way to set one alone:** a test address pattern and the verification code the development instance accepts for every such address. No mailbox, no real person's account. Every further account is derived from the first.
- **Global setup runs before any browser opens** because a worker inherits only the environment that existed when it was spawned. It fetches the provider's bot-protection testing token, creates the test users if missing, in an organization shape creates an organization for each and lands it past any screen the provider puts in front of the app (a pending session counts as signed out), gives each secondary role its membership, and deletes everything those accounts own.
- **One new-customer test covers what setup skips:** a fresh address per run through the provider's own sign-up component to the first created resource, with teardown deleting the user and organization.
- **The teardown deletes it again. A run starts from nothing and leaves nothing;** running the suite twice in a row as two invocations is the check. Repeating tests inside one invocation does not repeat setup or teardown. Never pick one test out of a serial group.
- **Individual shape** (one user per workspace): setup refuses to start unless the address, code and provider key are set, fetches the token and finds or creates the user through the provider's backend; it never creates the workspace row, which the app's session seam creates on first sight like for a real user.
- **Three sign-in rules:** sign in through the provider's own component, not programmatically; wait for the event, not the field (the code box can render before the code is sent); make a silent refusal name itself by recording any action response the provider marks as signed out and throwing in the after-each step.

## How you can tell it worked

- The suite passes twice in a row as two separate invocations and leaves nothing behind.
- A fresh-address sign-up test reaches the first created resource and tears itself down.
- A silent sign-in refusal fails the test with a message that names it.
