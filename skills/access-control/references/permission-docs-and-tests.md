# The documents and tests that hold the access model

Purpose: what the permissions, architecture and flows documents must say about access, the tests that prove it, and how an owner reads the matrix against intent.
Use it when: you write or check those documents, write a denial test, or review a permission matrix.

Documents are written in the same change as the code they describe, and each opens with "Current implementation, <date>".

## The permissions document

Updated in the same change as any route, role or permission; read before adding one. Five sections:

1. **Identity and ownership.** Member sessions prove workspace membership; the anonymous cookie, if any, proves only a returning visitor; no route carries both. Name the module that verifies sessions and the three functions by their real names. State the workspace model. State that the active-organization claim says where the caller acts, not who owns what. List every other first-party cookie with attributes, and the identity provider's cookies measured on a signed-out visit.
2. **Roles and capabilities.** A table of capability by actor. Actors: the anonymous public (if any), each role, and a member of another workspace. Capabilities: every one the product has or will have. Each cell names the gating permission string. Below it: the permission strings and which roles map to each. Screens read permission-derived booleans and never role names; a control and every sentence about it are shown under the permission its action checks.
3. **Not implemented yet.** Grouped by owning phase, with what stands in today. A permission held by nobody belongs here.
4. **The database's access posture.** Who holds the only key, what deny-all means, grants revoked, which writes must go through functions, and the test suite that proves it. Legacy exceptions are in the backlog with a reopen trigger.
5. **Roles versus entitlements.** Which questions a role answers and which a plan feature answers; where entitlements are read; any plan mirror and stamp and the statement that no permission or quota reads the mirror; the statement that no feature is attached to a provider permission; or, for a product without billing, one line saying so.

## The architecture document's access sections

It documents what exists; what is planned is a backlog row.

- **Boundaries:** say what is not there (no browser database key, no identity token forwarded to the database, no realtime subscription from the browser), that live reads are uncached, how the content-security policy is made, framing denied, and indexing excluded for unguessable-id pages.
- **Routes:** route, behaviour, access (the permission checked, or public). Missing and not-owned give the same answer.
- **Ownership and authorization:** the workspace table, the three functions, what the anonymous bootstrap does and does not do, deny-all as backstop, which writes must use functions because a direct update would bypass a counted quota.
- **Data and invariants:** the ownership chain, a guarantee-to-enforcement table, the lock order.
- **Plans and entitlements** (billing only): the plan module, each feature with what it unlocks and its free fallback, the seam reading it, which function receives each allowance, any stamp and its lifetime.
- **Rate limits:** edge rules by surface with numbers; per-actor budgets as surface, key, budget, refusal; the note that an edge refusal arrives as a rejected call.
- **Feeds:** what each public read returns and withholds (the allowlist).
- **Known risks:** each tied to where it lives, with mitigation or backlog row.

## The flows document

Only journeys where permissions, data integrity, side effects, money, privacy or operational safety are exercised. Each flow states: the actor and precondition; the success outcome; the steps across screen, server, data, jobs and providers; **the authorization check at each protected step, with its deny case**; every trust-boundary crossing; and what an uncertain retry does (a request id plus a desired final state makes a retry safe; a toggle does not). First flows: sign-in and workspace creation; creating and closing the primary resource; the anonymous first action; the once-only action and its refused second attempt; anything that changes what a public surface shows. Later, one section per capability as it lands: moderation, bans and invitations, billing refusals, email, jobs and tokens.

## Authorization test matrix

| Test | Where | What it proves |
|---|---|---|
| Cross-tenant | Every route that touches data | A member of A holding B's ids is refused with the same answer as a missing id |
| Invariant | Once-only actions and quotas | The second attempt is refused; ten simultaneous creates against a limit of one leave one winner |
| Sanitizer | Rendering untrusted text | A script tag renders as text |
| Idempotency | Retried requests and jobs | Two runs act once |
| Token scope | Anything accepting tokens | A token does only what its scope and workspace allow |

Run invariants and races against the real database through the real functions, with identity faked behind the same seam as the provider. A browser suite signed in as each role of one organization, beside the anonymous public, exercises the matrix with real members.

## Rules that came from bugs

- **Origin checks must survive real browser headers**, not a tidy origin (see `references/threat-classes.md`).
- **Assert a refusal through a remote function call by status, code and message together.** A call matching no function answers not-found before any privilege check, so a test expecting only not-found passes against a schema without the function; and a denial probe with wrong argument names proves nothing.
- **A gateway rejection is not proof of database denial.** A missing key skips loudly; a configured key that is rejected fails; admit the key before asserting the database's permission-denied code.
- **A missing quota is an error**: a test passing no quota must be refused.
- **Never assert a control that exists only in some states with a conditional.** It passes exactly when the control is absent; move the check to a harness that has the state.

## Reading the matrix against intent

The matrix is the base for every future test and automated review; without it an agent cannot tell a bug from a feature. The owner reads it as the person who decided what the product is, two questions per row: is this what I wanted, and does the code do this or does the document only say so? Wrong rows are fixed with a sentence ("a moderator should not be able to X"); the agent changes code and document together. Read it again after every phase that adds a role or capability. Mechanically checking code against the matrix is an intended-versus-implemented comparison (`/pm:ai-in-product` uses the same for agent cards; `/pm:quality-launch` for release).

## How you can tell it worked

- The matrix, the route table and the tests agree row by row; a changed permission changed all three in one change.
- Every flow with a protected step lists its deny case and has a test.
- The owner has read the matrix and answered both questions for each row, with changes recorded.
