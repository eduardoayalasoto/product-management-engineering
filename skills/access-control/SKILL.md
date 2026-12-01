---
name: access-control
description: "Use when a product has sign-in, roles, an organization or tenant, API tokens, webhooks, scheduled jobs or any screen or route that touches someone's data, or when someone asks 'is this secure?' or 'who can see and do what?'. Helps a product manager specify who may act on what, record it as a capability-by-actor matrix, keep tenants isolated, separate roles from plan limits, name the threat classes every multi-tenant product has, and verify all of it with denial tests."
---

# Access control: who may do what, and what must never leak

**Decide who may act on what, across every tenant boundary, before the first screen reads data.** This skill covers authorization and the threat classes every multi-tenant product has. Keep the principle and substitute your stack's mechanism; the mechanism changes, the rule does not.

## What binds, in order

1. **Declare the product's shape first.** What a workspace is (an organization, or one user), whether it bills, whether an anonymous public acts without an account, whether the product embeds AI agents (`/pm:ai-in-product`). Write it in the product's entry file (see `/pm:delegation`, project instructions), where every session reads it.
2. **Specify intent as a matrix.** Capability by actor, each cell naming the permission string that gates it. It is what a later audit compares the code against (`references/permission-docs-and-tests.md`).
3. **Apply the model below** for ownership and credentials, and the threat table for everything else.
4. **Treat a vendor's default as a suggestion.** Where a sign-in or database vendor's default contradicts this model, the model wins.

## The model on one page

Full rules and reasons: `references/model.md`.

1. **Everything belongs to a workspace, and the product keys on its own row.** Only the workspace table (and one authorship table, if needed) holds the identity provider's ids, so changing provider is a small migration.
2. **Two credentials, never mixed.** A member session, verified on the server on every request. An anonymous token, only when there is an anonymous public. Member routes never trust the token; public routes never read session claims.
3. **Deterministic code decides what crosses a trust boundary or cannot be undone.** A screen, client, prompt or model may propose; a tool, constraint or orchestration code decides. A two-way door can rest on judgement; a one-way door cannot.
4. **Three functions carry the model; no route reads raw claims.** Resolve the thing and its workspace from the address; resolve the anonymous visitor; require a permission in that workspace.
5. **Check permissions, not roles.** Permissions are strings; roles map to them. A screen gates a control on the same permission its action checks.
6. **What a screen says is gated too.** No state offers this caller anything their permissions withhold.
7. **The active-organization claim says where the caller acts, not who owns what they asked for.** Resolve the resource, find its workspace, then check membership.
8. **Entitlements come from billing, read on the server.** No permission or quota decision reads them from your own tables or a client claim. Gate on features, not plan names; fail towards the free tier.
9. **Roles and entitlements never touch.** A role says who may act; a feature says how much. Sell scale, not permission.
10. **Invariants are database constraints, not application code.** Once-only is a key; a quota is checked inside the creating transaction; a missing quota is an error.
11. **Ids in addresses are unguessable, and not-found and not-owned return the same answer.**

## The threat classes

| Class | The rule |
|---|---|
| Untrusted text | Plain text unless rich text is needed, then a server-side allowlist sanitizer. Validate shape on both sides, escape on render. Check the origin of every mutation. Read bodies through one helper with a byte ceiling |
| Abuse and floods | Per-address limits at the edge, one rule per surface; per-actor budgets in the app, answered with a retry delay. One client wrapper for refused calls |
| Cross-tenant access | Every query scoped by workspace through the three functions; a cross-tenant test on every data route |
| Leaked tokens | Prefix, identifier and keyed hash of the secret; shown once, compared in constant time, revoked by tombstone, scoped and workspace-owned |
| Leaked database | Store ids and hashes, not identities; logs hold ids, never bodies |
| Anonymous identity | The token is the visitor; a surface needing enforceable identity refuses to work without it and says why |
| Webhooks | Verify signatures, handle replays idempotently, process only events you own |
| Scheduled work | No public trigger endpoint; each run idempotent |
| Secrets | Never in the repository, an address, a log or a client bundle; a leaked key is rotated first |
| Customer-supplied addresses | Secure scheme only, resolved once and refused unless public, redirects rechecked, time and size capped |
| Customer secrets | Encrypted before storage, bound to their row, never shown back |
| Embedded agents | Bounded by tools, never by prompt; irreversible actions only proposed; cost ceilings |

Depth for each: `references/threat-classes.md`; secrets, outbound calls and customer credentials: `references/outbound-and-secrets.md`.

## Order of work

- **The plan that introduces the database names the workspace table, the three functions and the first migration.** Screens built earlier read fixtures behind the same seams.
- **The first real slice proves isolation.** Two members of different workspaces cannot see each other's data; run the applicable tests and land them with the permissions document in the same change.
- **Recheck after every identity, workspace, route or permission change.** The permissions document changes in the same change.
- **Decide first whether a rule answers "who" or "how much".** A role goes in the permission map; a feature goes in the plan module.
- **Audit before release.** Compare the code against the matrix (`/pm:quality-launch`).

## References

| File | Holds | Use it when |
|---|---|---|
| `references/model.md` | Workspace shapes, credentials, deterministic enforcement, the three functions, permissions and screens, invariants, ids | Adding sign-in, a role, a permission, a plan limit or any data route |
| `references/entitlements.md` | How plan features are read and enforced, and why roles and entitlements never touch | Adding a plan limit, paid feature or quota |
| `references/threat-classes.md` | Each threat class in depth with the mechanism to look for | Adding a public surface, mutation, token, webhook, job or agent; a security review |
| `references/outbound-and-secrets.md` | Own secrets, fetching customer-supplied addresses, storing customers' credentials | Adding a secret, a customer-typed address or a stored customer key |
| `references/permission-docs-and-tests.md` | What the permissions, architecture and flows documents must say; the test matrix; rules that came from bugs; reading the matrix against intent | Writing or checking those documents or a denial test |

Related: `/pm:ai-in-product`, `/pm:product-mcp`, `/pm:legal-privacy` (what the privacy page must name), `/pm:app-lifecycle`, `/pm:quality-launch`, `/pm:risks`.

## How you can tell it worked

- A member of one workspace, holding another workspace's ids, can neither see nor change its data, and a test in the release gate proves it.
- The matrix has a column for every actor, including a member of another workspace, and every cell names a permission string.
- No control or sentence on a screen offers a capability the viewer's permissions withhold.
