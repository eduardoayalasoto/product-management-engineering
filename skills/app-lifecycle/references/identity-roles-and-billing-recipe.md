# Identity: organizations, roles and the plans file

Purpose: How organizations, roles, plans and features hold together with a hosted identity provider that has billing. A role says who may act and a feature says how much, and the two never touch (`/pm:access-control`). It extends `references/identity-production.md`; code, tests and checks continue in `references/identity-billing-in-code-and-tests.md` and `references/identity-billing-checks-and-gotchas.md`.

Use it when you configure organizations or roles or build the plans file. It was proven on organization plans; the individual shape is not proven, so an individual product declares billing none until someone writes that recipe.

## Organizations

In the organization shape every workspace is a provider organization, a solo user's included. Membership required goes on at setup, before the first migration and before billing. Cost: every new member meets the provider's choose-organization screen and their session is pending (treated as signed out) until they finish; a headless browser cannot, so the harness lands test accounts past it. The organization a person is in is the workspace that owns their data, so the setting is load-bearing from the phase that adds roles; check it rather than assume. The feature check evaluates whichever entity is active, which with required membership is always the organization, so the subscription that pays and the workspace that is limited cannot disagree. In the individual shape organizations stay off.

## Roles

- Roles exist only inside an organization. Every instance ships an admin and a member role. Leave admin alone: it is what whoever creates an organization gets and it cannot be removed.
- The second role is usually the default member role renamed, key included. A product whose second role is a plain member keeps the default.
- The product's permissions are strings in its own permission module, mapped from the two roles. Every other role string holds nothing.
- Do not define the provider's permissions, and never attach a feature to one. With billing on, the provider gates permissions by feature, so a lapsed subscription would silently remove a capability (a moderator losing the right to approve would leave every question in a live room pending forever).
- To sell team size use a seat limit on the organization plan, enforced at invite time with no code. Never sell a role as a feature.
- The provider's own billing operations check a system permission ("manage billing") on its pricing table, checkout and the organization modal's billing tab, whatever the app's role map says. Grant it to the admin role alone, in each instance. System permissions are not in session claims, so the server's feature check cannot test them; never attach a feature to a permission to imitate one.
- Record the roles on the instance, what each maps to, and which hold manage-billing.

## The organization modal and custom pages

Organization management is the provider's modal, never a page you build; its members tab invites with any role the instance defines. What it lacks goes in as a custom page inside it whose data moves only through server actions that re-resolve the caller and recheck the permission. Match a custom page's layout to the built-in pages: compose the kit inside the vendor layout, remeasure the built-in pages at every capture width (title size and weight, divider hairlines, label column, the breakpoint where sections stack and navigation collapses), use the kit's divider token if the hairline is too faint in dark mode, and capture each custom page beside a built-in one. A dialog of yours inside the modal shares its keyboard; see `references/choosing-defaults.md`.

## Billing, only when the product bills

Billing runs through the provider's billing alone: no payment webhook, no subscription table, no price in application code. The one place a price is written is the billing file, which the provider's tool applies and a test reads back.

**Plans and features: one file.** Plans and features live in a JSON file in the repository, applied to each instance with the provider's tool and never rebuilt by hand in the dashboard.
1. Organizations on, with required membership, before billing is enabled.
2. Start the file from the instance (a config pull of the billing keys). The billing block holds organization billing enabled, user billing disabled, a features map and a plans map. A feature's key is its slug; its name is only a label. Each plan has an organization payer type, prices in cents (monthly, and annual per month), visibility and its list of feature slugs. Free plus one paid plan, both for organizations, even before the product means to charge. Leave user billing off: a plan bought by a person belongs to a person who owns no workspace data.
3. Keep two kinds of feature apart. Gated features are the slugs the code reads, one per gate, named for what the paid tier adds (up to ten open rooms, up to a thousand participants per room), hidden from the pricing table and included in the token. Free carries none: Free is their absence, which makes the mapping fail safely, and a feature named for what free has inverts that. Display features are the lines of a plan's visible copy: visible, not in the token, read by no code, so copy can be reworded without touching a slug the code gates on.
4. Preview, then apply: a config patch with the file and a dry-run flag, read what it would send, then run it without the flag. Production is the same two commands with the production instance flag. Always patch with the plans block: a patch carrying only features re-attached every unlisted feature to Free.
5. Read it back: development in a test; production, which no test should hold a key to, at go-live and after every production patch with a config pull compared against the file. Record both, dated: plans, each gated slug and what it unlocks, and who applied production. (A product once went live with production's slugs never read back because its only read-back test refused a production key.)

Two things stay in the dashboard: connecting the production payment account (development uses the provider's test gateway) and granting manage-billing. Prices are the owner's, changed in the file and applied; a price edited only in the dashboard fails the read-back until the file agrees.

## How you can tell it worked

- The billing file read back from each instance matches the repository.
- No feature is attached to a provider permission.
- Roles, their mapping and who holds manage-billing are recorded.
