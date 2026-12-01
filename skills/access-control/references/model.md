# The access model

Purpose: the full rules behind the one-page model in `SKILL.md`, each with its reason.
Use it when: you add sign-in, a workspace, a role, a permission, a plan limit or any route that touches data.

## Workspaces and the two shapes

Everything belongs to a workspace, and the product declares what a workspace is before the first migration. Every domain table hangs off a workspace or off something that does.

- **Organization shape (the default).** A workspace is one organization, and a solo user is an organization of one. Roles live inside it. Reason: one workspace kind, one role set, one billing place. Cost: an onboarding step before the app; automated sign-in for tests must get past it.
- **Individual shape.** A workspace is one user. No organizations, no second role, no organization management. The matrix has one member actor, and actions are still gated by permission strings.
- **Nothing references the identity provider's ids except the workspace table**, plus one member table when the product records authorship (who wrote a note, who labelled a row). That table holds only the workspace, the provider's user id and the product's own member id, created on the member's first write, never read for authorization, never a copy of a name, email or role. Author columns reference it. A provider change is then a migration of one or two tables, and an individual-shape product keeps a path to organizations.
- **Create the individual workspace idempotently** on first sight, from the one session seam, and test that concurrent first calls leave exactly one row.

## Two credentials, never mixed

- **A member session proves membership of a workspace.** Verified on the server on every request, never decoded and trusted. Tests replace the verifier behind one seam.
- **An anonymous token proves "the same visitor as before", nothing more.** Random, unguessable, one row per token, hash stored. Issued on the first action by a route handler.
  - Inside another product's embedded frame a default cookie is not sent: give the embedded surface its own cookie with its own name, cross-site attributes and framing policy, and confirm with a second request that it came back.
  - Signing the cookie with a server secret is a build-time decision; rotating that secret turns every visitor into a new visitor (old rows are orphaned, not lost).
- **Member routes never trust the anonymous token; public routes never read session claims; no route carries both.** Any other first-party cookie is listed in the permissions document with its attributes and the statement that it carries no identifier.

## Deterministic code decides what is risky or hard to undo

A screen, client, prompt or model may propose an action. When it crosses a trust boundary or cannot be taken back (authorization, money, sending, deleting, changing someone's records), deterministic server code decides.

- Enforcement scales with risk: drafting an email the person reviews can rest on judgement; sending it cannot.
- The three functions and the database constraints are this rule applied; it is stated generally to cover what neither names.
- Embedded agents are the case it was written for: a tool takes its identity from the session's caller, never from an id the model supplies; what a tool must refuse, it refuses in code; a conversation history sent by the client is a claim too (`/pm:ai-in-product`).

## The three functions

No route reads raw claims. Every route reaches identity and ownership through three functions, named by their real names in the architecture document:

1. **Resolve the thing** from the address: returns it and its owning workspace. Public routes start here.
2. **Require the visitor** (only with an anonymous public): returns the visitor row after a valid token returns in a cookie. The bootstrap only issues the cookie; it admits no one, creates no row and completes no action.
3. **Require workspace access** for a permission: throws unless the caller holds that permission in that workspace. In the individual shape the caller holds every permission by being the workspace's user, and the permission is still checked, so a second actor later meets a gate.

Order on every protected request: resolve the thing, find its workspace, check the permission there, then act.

## The active organization is not the owner

The active-organization claim says where the caller is acting, never who owns the thing they asked for. Resolve from the address, find the workspace, check membership, and answer a stranger with the same not-found as a missing id.

## Permissions, roles and what a screen says

- **Permissions are strings; roles map to them; check permissions, not roles.** The map lives in one module. Roles of the identity provider hold nothing beyond that map.
- **Screens read permission-derived booleans, one per permission, never role names.**
- **A control is gated on the same permission its action checks**, not a neighbour the same roles hold today; today's coincidence becomes tomorrow's hole when one role gains the neighbour only.
- **What a screen says is gated too.** A control the viewer cannot see is a gap; a sentence promising it is a lie they will act on. Assert it as a capability ("no state offers this caller anything their permissions withhold"), not state by state: the defect lives in the state nobody listed.
- **A permission that exists but nobody holds** goes in the "not implemented yet" section, not in the matrix.
- **Organization management uses the identity provider's own screens**; what they lack goes in as a custom page whose actions re-resolve the caller and recheck the permission.

## Invariants are database constraints

Application checks are a race; the database is where a guarantee holds under concurrency.

- A once-per-visitor action is a primary key.
- A quota is checked inside the creating transaction: the server passes the allowance as a required parameter to a function that locks the owning workspace row, counts and raises a named error at the limit.
- A missing quota is an error, never an entitlement (default the parameter to null and reject null).
- A limit of one can be a unique index; a limit of N needs a counting check with the owner row locked, and then every write must go through the function (a direct update would bypass it; say so in the architecture document).
- State the lock order wherever more than one lock exists.
- Prove it under concurrency: ten simultaneous creates against a limit of one leave one winner.
- Row-level security is a backstop, never the isolation; isolation is the three functions.

## Ids, not-found answers and public reads

- Ids in addresses are unguessable; not-found and not-owned return the same answer.
- Pages reached by an unguessable id are excluded from search indexing, carry a neutral preview, and stay out of sitemaps.
- A public read returns an allowlist, never a row; nothing a member wrote for members reaches a public surface.
- The health route returns a count, never a row.
- Every protected page and action checks for itself; middleware attaches the session and protects nothing by path, and a layout check alone is not a check.
- The front door reads no session: it is the same for everyone and never redirects a signed-in visitor; the member home is its own route.

## How you can tell it worked

- Each rule above maps to a sentence in the permissions document and a test or constraint that holds it.
- A search for raw claim reads in route code finds none outside the three functions.
- A race test against a quota of one leaves exactly one winner.
