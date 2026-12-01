---
name: legal-privacy
description: "Use when a product needs a privacy policy, terms of service, cookie or data statements, consent at sign-up, or a public front door, or when any of these must be checked against what the product actually does. Drafts the pages from an inventory of what the product collects, stores and sends, ties them to a test that fails when they diverge, and lists the facts and approvals only the owner or counsel can give. A drafting and consistency aid, not legal advice."
---

# Legal and privacy pages

**This skill is a drafting and consistency aid. It is not legal advice.** It keeps legal text true to what the product does; the owner, with qualified counsel, decides what the pages say, which law applies and whether they are adequate. Never present output as legally sufficient.

**Draft legal pages from what the product collects, stores and sends.** A confident guess can promise a deletion nothing performs. Build the pages alongside the product, with a test that fails when they diverge. The owner supplies facts only they have and approves the text.

## When it applies

- **Write the pages before the first stranger is asked for anything:** a sign-up, an email address, a payment. They land with the public front door; until then the deploy's address is shared with nobody. Before that, a placeholder behind each legal link says the text comes before launch and contains no policy sentence, so it promises nothing the product must match.
- **Change the page in the same change that alters what it describes:** providers, analytics tags, cookies, retention jobs, models reading what people type. Never before, never after.
- **Check pages against the product at go-live** (`/pm:quality-launch`) and at design review, where the pages are read as documented intent.

## What binds

1. **Every sentence matches what the product does today.** Each claim traces to a table, a cookie, a script or a provider call. Nothing describes a tag, job or feature still to come; a tool is named in the policy only in the change that adds it.
2. **Draft from an inventory, not from a template.** `references/inventory.md` lists where to look: configuration and outbound calls, the page security policy's allowed origins, tables holding personal data and each column's purpose, browser storage after every public page, scheduled deletion jobs, and what people type to any embedded assistant.
3. **When another product of the same company has legal pages, start from them.** Keep the company boilerplate (controller, rights, supervisory authority, governing law, accounts, acceptable use, payment, liability) and rewrite everything about processing from this product's inventory.
4. **A test pins the pages to the product.** The policy's list of providers lives in code beside the pages, and the test fails when the product reaches a provider the list omits, or when an area the pages call unbuilt ships.
5. **Sell only what runs.** One launch list drives the plan table, terms, policy and footer. Mark unbuilt capabilities "Coming soon", test both flag states, and keep production billing off while any sold capability is unbuilt.
6. **No page promises a deletion no job performs.** A retention period on the page needs the job that enforces it (idempotent, with no public trigger). Until then the gap goes in the backlog and the page promises nothing.
7. **Essential cookies only unless the visitor accepts the others** (`references/consent-and-cookies.md`).
8. **Require express consent at sign-up.** A new account accepts terms and policy before it exists, using the identity provider's own setting where there is one, switched on by the owner. Each page carries its last-updated date.
9. **Publish a contact address only once the mailbox exists.** A bounced address is worse than none. Rules on a reachable email address, telephone number and geographic address depend on where the operator is established and who the customers are; ask counsel. Then the mailbox exists, and any required number answers, before the front door is shared.
10. **The pages are public and read no session.** They render the same for everyone, and every page, sign-up included, links to them in its footer. Where each page holds its own footer copy, a test holds every copy to one canonical footer and each legal link opens its page from every page (`/pm:ui-design`, shared chrome).

## What the owner does by hand

The agent drafts, inventories, writes the test and wires the links. Ask the owner for each of these by name (`references/owner-facts.md`): the controller's legal identity and addresses; a working email and any required telephone number; each provider's account, storage region and processing agreement; where the product is offered, governing law and supervisory authority; how long each kind of data is kept; the identity provider's consent setting; and reading and approving the full text with counsel. No address a stranger is given serves the text before that approval.

## References

| File | Use it when |
|---|---|
| `references/inventory.md` | building or auditing the list of what the product collects, stores and sends |
| `references/consent-and-cookies.md` | adding a cookie, tag or analytics tool; designing the banner and sign-up consent |
| `references/owner-facts.md` | collecting the facts and approvals only the owner or counsel can give, and recording them |

Related: `/pm:analytics` (cookieless measurement, and what changes when a cookie arrives), `/pm:app-lifecycle` (where the front door sits), `/pm:access-control` (what is held about people), `/pm:quality-launch` (go-live check), `/pm:ui-design` (what a screen may claim).

## How you can tell it worked

- The pinned test fails when the product reaches a provider the policy does not name, and passes after the policy is updated in the same change.
- Every public-page visit leaves only essential cookies and no stored browser identifier before consent.
- Sign-up requires accepting terms and policy first, and the owner (with counsel) approved the text using their own facts.
