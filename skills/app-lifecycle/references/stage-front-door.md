# Stage 8 in detail: the front door, roles and plans

Purpose: Make the product safe for strangers: organizations and the second role, billing, and the public landing and legal pages, selected by the declared shape.

Use it when you build roles, plans, the landing or legal pages. Go-live, releases and what comes next are in `references/stages-go-live-to-next.md`.

## 8. The front door, roles and plans

Three blocks, chosen by the declared shape:

| Block | Applies when |
|---|---|
| A. Organizations and the second role | workspace model is organization |
| B. Billing: paid limits and the pricing page | billing is through the provider, in the organization shape; skipped with none |
| C. The public front door: landing and legal | always |

Block C never moves behind further feature phases. Its screens exist from stage 3 on sample data; here they become true. A plan may split the stage: block C first, block B before go-live, block A once the product is worth it. Block C then takes the sample pricing display down (page, links, plan cards, every sample price in source), and public pages name no price until block B builds pricing from the billing file. Where the owner already runs a product on the same stack, start from its front door.

**Done when**, by block. A: organization boundaries and both roles are enforced server-side and the second role's actions work on every surface that shows their effect. B: every plan limit is enforced under concurrency, every capacity derives from the plan module, and signed-out visitors read pricing from the billing file. C: signed-out visitors get the finished landing and legal pages, approved by the owner, on a phone, and before block B no price, route or plan card; a pasted link renders a preview card; nothing reached by an unguessable id is indexable; touched and new tests pass.

**Owner's part, first (blocks A and B).** Some dashboard settings silently change what code may do; do them before building.
- Organizations before billing. User plans and organization plans live in separate tabs, slugs are scoped per tab, and a plan cannot move between them. Enable billing first and you build plans in the wrong tab twice.
- Check membership is still required; from here it is load-bearing, because the organization a person is in is the workspace that owns their data.
- Second role: rename the provider's default member role to the product's second role, or keep the default where the second role is a plain member. Leave the admin role alone.
- Never define the provider's own permissions or attach a billing feature to one. The product's permissions are strings in its own code mapped from roles; a lapsed subscription would otherwise silently remove a capability. Roles decide who may act; features decide how much.
- Plans: Free plus one paid tier in the organization tab, even before charging. Free carries nothing the code reads; it is the absence of paid features. Name a feature for what the paid tier adds, never for what free has, so a mistyped slug can only cost someone something they paid for. Plans live in a billing file the provider's tool applies, each key being the slug the code reads; gated features stay hidden from the pricing table and visible lines are display-only. Built by hand, a slug derives from the display name and may match nothing, silently dropping paying accounts to Free.
- Should the second role be paid? Gating the act on a feature lets a lapsed card stop the act at the worst moment. Sell team size as a seat limit on the plan, enforced at invite time with no code.
- Prices are the owner's, written once in the billing file. Application code holds none; a unit test refuses any currency literal in source.
- The provider's command-line tool is signed in only for the billing apply and read-back, then signed out: its session reaches every instance, production included.
- An optional public contact address stays empty until the mailbox exists; every contact detail the legal pages promise must work before the front door is shared.

**Doing it well**
- Gate on features, never on plan names or roles. A caller with no paid feature is on Free; a missing or renamed feature fails toward Free. Enforce limits inside the transaction (`/pm:access-control`).
- B: the provider's pricing table is checkout, signed in or out. Signed out it shows cards without buttons, so the page supplies its own call to action plus a short server-rendered summary reading the plan module.
- The landing is the same for every visitor and reads no session. Focus on the members who run the product: who it is for, core benefit, jobs and pains, before and after, practical objections. Research comparable products but name no competitor.
- Every public page is phone first; assert layout (one column, no sideways scroll), not just DOM. Public pages share one navigation.
- Legal pages: terms and privacy written for the served jurisdictions (`/pm:legal-privacy`). Start from a sibling product's pages if there are some: keep company boilerplate, rewrite processing from this product's code, add a unit test that fails when code reaches a provider the policy does not name. Essential cookies only. Every sentence matches what code does today; name an analytics tool only in the change that adds its tag. After launch, switch on the provider's legal-consent checkbox with the page URLs.
- Sell only what runs: one launch list read on every selling page, unbuilt items shown as coming soon, standalone test passed before billing or promotion (`/pm:quality-launch`).
- Search and sharing: absolute metadata base, per-page title and description, canonical per indexed page, a file-based preview image per segment, the card asserted on the raw response. Keep unguessable-id resources out of the robots file and sitemap.
- Use test modes for users, invitations, roles and subscriptions; never create a real charge.

**Check by hand what tests cannot see.** The paid tier really grants more (subscribe in test mode with the test card, do the paid thing in browser and by API token, cancel, check access holds to period end; a refusal means wrong tab or mismatched slug). The front door on a real phone. A pasted link in a chat: an empty card usually means the application URL is unset. Then reread the permission document as in stage 6.

## How you can tell it worked

- No stranger-facing page names a price, tool or capability the code does not deliver.
- The landing renders the same for every visitor on a phone and a pasted link shows a preview card.
- A subscribed test workspace gets more than a free one and loses it only at period end.
