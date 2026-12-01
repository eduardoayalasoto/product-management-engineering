# Product shapes: what a product declares first, and what each shape skips

Purpose: every stage after the brief reads the shape the product declares. The stages stay the same for every product; a part of a stage the shape lacks is skipped, never the stage.

Use it when you declare the shape at the brief stage, before setup, or when a stage seems to ask for something the product does not have.

Declare the shape before setup. The workspace model in particular decides how the identity provider is configured and how the workspace table is keyed; a product does not grow into it halfway.

## The declarations

- **Workspace model**: organization or individual.
  - **Organization** (the default): every workspace is one identity-provider organization, a solo user's included (an organization of one who never needs to know the word). Roles live inside it. Required membership goes on at setup, before the first migration.
  - **Individual**: the workspace row is keyed to one identity-provider user. No organizations, no organization management, no second role.
  - Either way everything belongs to a workspace, and nothing but the workspace table references the provider's organization or user id (plus one member table where authorship is recorded). The product keys on its own row, never a vendor's id. That makes a change of provider a migration of one or two tables and leaves an individual product a path to organizations by changing one row's key (`/pm:access-control`).
- **Billing**: through the identity provider (the default; the workspace pays through the provider) or none, for a product the owner makes free. Billing procedures are proven on organization plans; billing in the individual shape (user plans) is not proven, so a product that charges takes the organization shape until someone writes and proves that recipe.
- **Anonymous public**: yes or no. Visitors who act without an account, identified by an anonymous token.
- **Embedded agents**: no, or each agent by name, with its job and the actions it may only propose (a person's click runs them). Its card holds the rest and comes before its build (`/pm:ai-in-product`).
- **Member home**: the route sign-in lands on, such as `/dashboard` or the product's own noun.

Then the **reopened defaults**: name every default choice (`references/choosing-defaults.md`) this product changes: the choice, the trigger that fired, what replaces it, and the dated decision-log entry holding the options and reasoning. If none, say so in one line.

## What each shape skips

- **No anonymous public**: every user signs in. Skip the anonymous-token half of authorization, its cookie-secret variable, the anonymous half of the public browser journey and the public-surface edge rule. The public surface is landing and legal pages, plus pricing where the product bills.
- **Individual workspace model**: the workspace is one user. Skip organizations at setup, the organization half of the authenticated harness, the second role and organization management. The matrix has one member actor, who still holds named permissions and every action still checks one, so a second actor or a move to organizations meets a gate.
- **No billing**: skip plan limits and every entitlement, and build no pricing at all (no table, page, link, or plan copy on the landing). Landing and legal pages still land. A product with no billing has no entitlement code.
- **No surface that changes while a person watches**: skip the polling feed.
- **No embedded agents**: skip everything about agents, their host, cost ceilings and the live-model test at release.
- **No public write surface**: one edge flood rule instead of two.

## The individual shape, as proven

- The workspace row is keyed to the provider's user id and created on first sight by an idempotent `ensure_workspace`: check the id's shape, insert with do-nothing on conflict, then select.
- It is called from the one session seam, which requires the provider's two reads of the caller to name the same user and reads an email only when it is the verified primary one.
- An integration test proves one row under concurrent first calls.
- The row is created on the first visit to the member home, never on `/`.
- In the authenticated harness without organizations each test account is its own workspace.
- Still open: the workspace reset is not proven and the shape cannot bill.

## Which shape to propose

- A product with teams stays an organization.
- A solo product may be either. Organizations of one cost an onboarding screen in front of the app and a harness that lands test accounts past it, and buy one workspace kind, one role set and one billing tab. The individual shape needs none of that but cannot bill yet.
- Organization is the default and stands until the product section declares otherwise. The choice is the owner's, recorded in the decision log with real options (`/pm:records`).

## How you can tell it worked

- The product section declares all five items and the reopened defaults (or "None").
- No stage's work was done for a part the shape excludes.
- Only the workspace table references the provider's ids.
