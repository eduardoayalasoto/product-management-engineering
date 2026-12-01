# Identity in production

Principles for running a hosted identity provider (sign-in, workspaces, roles, plans) from development through production. Use it when you add sign-in, organizations, roles or billing, when sign-in does nothing or lands wrong, or when you create the production instance.

Where the provider's defaults or quickstarts contradict this file, this file wins. Use the provider's own agent skills for API detail, pinned. Decide the access model first (`/pm:access-control`).

## The choices

1. **Verify, never decode, always behind one session seam.** One module is the only place the session is read for identity and entitlements. Tests substitute a mock verifier when the secret key is absent; keyless mode is for development only.
2. **Store provider ids only.** Read names and emails at render time. Only the workspace table (and one member table where authorship is recorded) holds provider ids.
3. **Authorization lives with the data, not in a path list.** Middleware only attaches the session. Every protected page and action checks for itself; a check in a layout alone is not a check.
4. **The provider's own components are the sign-in surface**, dressed through appearance settings with the design tokens, never rebuilt. Locate their controls by element-key class, never by their wording.
5. **Sign-in lands on the member home, never on the front page.** Fallback redirects name the member home, sign-out returns to the front page, and the member home sends a signed-out visitor to sign-in with a return address. When the member home moves, move every redirect, link and email with it.
6. **The front door reads no session.** Public pages never call the session seam or redirect a signed-in visitor away; the header's one button is labelled from the client cookie.
7. **In the organization model, "membership required" goes on at setup, before the first migration.** Every member then belongs to an organization, which is the workspace owning their data. Cost: a new member meets a choose-organization step first; until done the session is pending and treated as signed out. In the individual model, organizations stay off.
8. **Organization management is the provider's own modal.** Add what it lacks as a custom page inside it, whose server actions re-resolve the caller and recheck the permission.
9. **Plans and features live in a file the provider's CLI applies, and a test reads each instance back against it.** Gated features are hidden from the pricing table and travel in the session token; one plan module maps them to capacities. A caller with no session (API token, job) reads the subscription for the plan id and takes that plan's features from the plan list, never from the subscription's embedded features. No price is typed in application code.
10. **Never attach a billing feature to a provider permission.** With billing on, the provider gates permissions by feature, so a lapsed subscription silently removes a capability mid-session. Roles decide who may act, features how much. Sell team size with a seat limit, never a role as a feature. Grant "manage billing" to the admin role only, in each instance.
11. **The content security policy comes from the provider's middleware**, never a hand-written one. Admit a third-party origin only once its integration is wired, and prove the headers on raw responses (a per-request nonce, no framing, strict referrer policy).
12. **Another runtime never gets the secret key** (it can impersonate any user); it reads a plan mirror the app writes.

## Setting it up, in order (development first)

1. Create the application from the dashboard's keys page, not its scaffolding prompt.
2. Set the workspace model before the first migration and before billing. Turn off the provider's own deletion paths (admin deleting an organization, a user deleting their own account) until the product can delete what a workspace owns.
3. Configure a second role only if the product has one: rename the default member role to it, leave admin alone, define no provider permissions.
4. Enable test mode before the authenticated browser suite, change its default verification code (it is the password to every test account), and create one test-address user by hand as proof.
5. Configure billing only when the product bills, after organizations: free plus one paid plan, written in the billing file and applied in two commands, a dry run read first, then the real one.
6. Enable express legal consent at sign-up once the legal pages are live (`/pm:legal-privacy`).
7. Configure OAuth settings only for a member-authenticated MCP server (`/pm:product-mcp`): no hand-made OAuth application, published client registration on, PKCE required, JWT access tokens with the audience claim, default scopes, then a read-back per instance. Network failures while verifying are retryable server errors, never invalid-token answers, and workspace access is rechecked on every request because offline verification cannot see a revoked grant until the token expires.

## The production instance

At go-live, as part of keeping production resources separate:

- Its own keys, none shared with development. They work only on the domains the instance is configured for: a site also answering on the host's default subdomain serves pages there but refuses sign-in.
- Its own DNS records (sign-in, accounts, mail, signing), DNS-only, with the sign-in host watched by the external monitor: if they stop resolving, sign-in fails while every page and the health route still answer success.
- Its own OAuth client for each social sign-in (development borrows shared ones); rotate a secret by making a new one, pasting it in, then deleting the old.
- A real payment account, when the product bills, with the billing file applied to production (dry run first) and read back.
- Every other dashboard setting applied again and read back; a clone of development lacks settings only the API sets.

Once a production branch exists, the product branch never builds with production values (`references/environments-and-secrets.md`).

## Variables

- Publishable key: needed at build, low risk, public by design. Secret key: critical (impersonation). Schema checks each key's shape and refuses a secret-shaped value in the public variable, at build, with a unit test that the message does not contain the secret.
- The webhook signing secret stays empty, with no webhook route, until the first paying customer or deletion request; then consume user-deleted and organization-deleted events.

## What to record, with dated read-backs

Instances; workspace model; roles and their mapping; billing file, gated feature ids and each instance's read-back; who holds manage-billing; test accounts (one per role); webhooks consumed; the cookies the provider sets on signed-out visitors (the privacy page names them); organization and MCP OAuth settings; production DNS and consent, confirmed by a person. A screenshot records intent, not the live value: re-read before relying on it.

## Gotchas

- Test mode is a dashboard toggle and the authenticated suite hangs off it: rule it out first when that suite fails at sign-in while the public suite is green.
- A development instance sometimes refuses an action silently. Rule out the harness first: an action before the provider's client script loads also answers signed out, so wait after every navigation.
- After a major version, signed-in and signed-out components may be removed: branch on the server instead, and pass the provider the request nonce, never dynamic rendering.
- The server's sign-in redirect may ignore the configured sign-in address: set the variable or redirect yourself.
- A dashboard feature's identifier derives from its display name at creation, and a features-only patch can move features to the free plan: patch with the plans block.

## How you can tell it worked

- A new user signs up on a phone against production and lands in the right workspace and role; served pages carry the production publishable key.
- Every dashboard setting has a dated read-back or screenshot.
- Sign-in, not only the health route, is watched from outside.
