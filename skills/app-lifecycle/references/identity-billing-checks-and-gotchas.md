# Identity billing: the manual paid-tier check and gotchas

Purpose: The one manual check that a paid tier really grants more, and the billing traps that fail silently.

Use it when you verify a paid tier end to end or debug a paying account that gets free limits. Code and tests are in `references/identity-billing-in-code-and-tests.md`.

## Check once by hand: the paid tier really grants more

Subscribe through the pricing table on development in test mode with the gateway's test card, then do what the paid tier adds, in the browser and through a workspace API token whose next request must see the paid allowance; cancel and check both keep the paid features until the end date shown. If refused, one of three is wrong: the plan sits in the user tab instead of the organization tab (read the payer type from the billing plans endpoint); a feature slug does not match the plan module's literals; or only the token is refused because slugs are read from the item's embedded features rather than the plan list.

## Gotchas

- The plan's tab must match the workspace model. User and organization plans live in separate tabs, slugs are scoped per tab, and a plan cannot move between tabs after creation, so a wrong-tab plan is built twice. The quietest version: plans in the user tab with forced organization selection, so the paid tier is unreachable for everyone with nothing in any log.
- In the dashboard a feature's slug is generated from its display name at creation ("Up to 1,000 participants / room" becomes a slug that matches nothing, silently dropping paying accounts to Free). Renaming keeps the slug; only editing the slug changes it. In the billing file the key is the slug and the name is free text. Gate only on slugs chosen for that purpose, never on display lines (written to sell, they sometimes contradict the plan they sit on). Make the mapping fail toward the free tier.
- Until the product can delete a workspace, turn off the provider's own deletion paths (an admin deleting the organization; a user deleting their own account), set in each instance and read back. Either would cut members off while rows stay stored and public pages stay up.
- No webhook until the personal-data trigger fires. Then consume user-deleted and organization-deleted events: verify the signature, handle replays idempotently, process only events you own, exclude the route from the member edge rule (a refused webhook is a lost event), and record the endpoint with a screenshot.

## How you can tell it worked

- A test-card subscription grants the paid allowance in the browser and through an API token.
- Plans sit in the tab that matches the workspace model.
- The provider's own deletion paths are off until the product can delete a workspace.
