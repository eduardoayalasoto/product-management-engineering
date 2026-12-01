# Entitlements and plan limits

Purpose: how plan features are read, enforced and kept apart from roles.
Use it when: you add a plan limit, a paid feature, an API-token or anonymous action that consumes a plan, or a quota.

## Entitlements come from billing

- Read on the server from the billing provider; never from your own tables or a client claim.
- **Gate on features, not plan names; fail towards the free tier.** An unknown or renamed feature grants nothing. Name a feature for what the paid tier adds, so the free tier is the absence of every feature.
- **No subscription table and no hand-wired payment webhook** for the product's own billing.
- **A caller with no session** (an API token, an agent's grant): read the workspace's subscription from the billing backend, parse strictly, take each plan's features from the provider's plan list by id (not from a possibly partial copy inside the subscription), keep items that are active or cancelled with the period end still ahead, and treat any error as free.
- **An anonymous action that consumes a member's plan** enforces an allowance stamped on the resource when a member acts, from that member's verified session; never refreshed from a failed read; a missing stamp passes the free allowance, never null. The architecture document says how long a lapsed plan's stamp outlives it.
- **A background worker that must route by plan** may read a mirror the app writes only from a verified read, never from a simulated plan or a failed read. No permission or quota reads the mirror.
- A product without billing has no entitlement code, pricing table or plan copy.

## Roles and entitlements never touch

A role says who may act; a feature says how much. A feature never identifies which member may act, and a role never carries a limit. Gating a capability on a feature means a lapsed card removes it mid-session, at the worst moment (for example, moderation gated on a paid feature would strand every pending question in front of a live audience). Sell team size where it fails safely (a seat limit enforced at invitation). Never attach a feature to the identity provider's own permissions. Write this down in the permissions document even when it feels obvious: prose is all that guards it.

## How you can tell it worked

- No permission or quota decision reads a plan from your own tables or a client claim.
- A lapsed plan removes a limit, never a member's ability to act.
- A test passing no quota is refused, not granted a default.
