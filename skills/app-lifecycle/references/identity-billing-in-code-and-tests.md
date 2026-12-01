# Identity billing: reading entitlements in code and the tests that pin them

Purpose: How the plan module, session seam, sessionless callers and pricing page read entitlements, and the tests that pin them.

Use it when you read entitlements in code, build the pricing page or write the billing tests. Plans and roles are in `references/identity-roles-and-billing-recipe.md`.

## In code

- One plan module is the single source of capacities: slug constants, a Free and a paid capacity record, and a pure function from a feature check to entitlements. It maps each feature independently; holding nothing is Free; an unknown slug grants nothing. It imports nothing from the provider, so the unit suite holds the whole table without a key.
- The session seam reads it, passing the feature check from the session. Signed out is Free. The authenticated harness substitutes a verifier, so a test puts a plan on a request without a checkout.
- Check each quota inside the transaction that creates the thing: the server passes the allowance the session proved to the SQL function as a required parameter; the function locks the owning workspace row, counts and raises a named error at the limit. The screen explains the limit; the database enforces it.
- A caller with no session on the app server (an API token, a job) has no feature check. Only when the product has such callers: read the organization's subscription and the organization plan list (cached a few minutes; the list's page size defaults small and caps at a maximum, and a plan missing from the page reads as Free, so pass a limit above your plan count); parse both with a schema; treat a subscription whose status is not active as Free; keep each item on an organization plan that is active, or canceled with its period end still ahead (a cancel ends at period end, so dropping a canceled item cuts the paid period short); take each kept item's slugs from the plan list matched by plan id, never from the item's embedded plan features, which carried only the visible ones, so with gated features hidden every machine call on a paid workspace read as Free; feed the slugs through the same function. A parse failure or any error is Free, and a Free from a failed read is never stored. This behaviour is observed, not documented.
- A worker on another runtime never gets the provider's secret key (it can impersonate any user). When it must know a plan, it reads the plan mirror the app writes; an allowance comes from the app server.
- Checkout is the provider's pricing table for organizations on the pricing page and the member billing screen, signed in or out. Signed out it renders cards with prices and no buttons, so the page supplies its own call to action. It opens on annual billing with no prop to change that; pin it in the browser suite. A server-rendered summary above it, and the page's metadata description, take every capacity from the plan module, with a line saying the provider handles prices, payment and cancellation. A landing may print its own plan cards when every name, price and line is read from the billing file; once it carries an analytics tag, its own cards are the only pricing it shows. With no billing: no pricing table, page, link, plan copy or entitlement code.

## The tests that pin it

- Plan module, unit: nothing held is Free; an unknown slug or a Free plan's own feature grants nothing; features are independent; every gated slug is pinned as a string literal so a rename fails before it reaches an instance.
- Billing file, unit: every capacity a visible line states matches the plan module; gated features hidden and in the token, display features visible and out of it; Free carries no gated slug; no visible line sells what is not built (`/pm:quality-launch`).
- Instance against file, integration on development: the file's organization plans with Free default, each plan's slugs, names and prices exactly as the file has them, the paid plan carrying exactly the gated slugs. It refuses a production key and skips loudly without one. A red read-back while someone edits the file is a race, not a code failure.
- Sessionless caller, unit, fed the shape the provider really returns: an item whose embedded plan carries only visible features still yields the paid entitlements through the plan list, and a canceled item keeps them until period end and loses them at it.
- No price in code, unit: a currency-amount pattern (itself tested) scanned over every text file under source; the summary rendered with the plan module mocked to unusual numbers; one organization table per pricing page below the summary.
- Browser: the summary shows the module's capacities and no currency symbol; cards found by element-key class, never wording; the paid card shows an amount without the test copying it; opens on annual; cards fit and stack on a phone.
- Concurrency: ten simultaneous creates against a limit of one leave one winner.
- An absence is assertable only once the surface is proved present (loaded root, cards, prices); otherwise "no buttons when signed out" passes against a table that never rendered.
- Never create a real charge from a test.

## How you can tell it worked

- No currency literal exists in application code and every gated slug is pinned as a string literal.
- A canceled item keeps entitlements until its period end in a unit test.
- Ten simultaneous creates against a limit of one leave exactly one winner.
