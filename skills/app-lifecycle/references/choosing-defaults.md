# Choosing defaults and when to deviate

Purpose: A new product starts from these defaults; propose them rather than re-deriving them. A product may reopen one by recording in its product section that the choice's trigger fired, what replaces it, and a dated decision-log entry holding options and reasoning. A default is not a claim that the product has it built.

Use it when you propose the starting choices for a product or someone wants to deviate from one. Read the full entry before reopening: the reason is usually that the obvious alternative was already tried. Dialog and theme defaults are in `references/choosing-defaults-ui-primitives.md`; sharing, rate limits, monitoring, analytics, front door and legal are in `references/choosing-defaults-sharing-and-operations.md` and `references/choosing-defaults-front-door.md`. Each entry gives the rule, its reason and when it may be reopened; the mechanisms assume a server-rendered web framework with a nonce-based content policy, a hosted identity provider with organizations and billing, and a hosted relational database.

## At a glance

| Default | Reopen when |
|---|---|
| Every workspace is an organization | a product for individual users declares the individual shape |
| Organization management stays in the identity provider's own modal | never |
| Billing provider's own table and one billing file; capacities from one plan module; no currency literal in code | the landing prints its own plan cards from that file when the provider's signed-out table cannot show what a plan sells, and always (where plans show) once the landing carries an analytics tag |
| One native top-layer primitive for dialogs and popovers | never |
| Theme read from a first-party cookie on the server | one palette skips the second token set, not the tests |
| File-based share images asserted on the raw response | never |
| Polling, not realtime | the five-second delay is the complaint |
| Two POST-only per-IP edge rules, one per surface | no public write surface needs more than one |
| External monitoring proposed after go-live, covering every runtime | the owner already uses another service; extend when error tracking arrives |
| Cookieless behaviour analytics, off without a project id | any non-essential cookie brings the banner |
| Session-free front door, a separate member home | never for the session read |
| Legal pages before the first stranger is asked for anything | re-check promises whenever behaviour changes |

## The default stack, in neutral terms

A server-rendered web framework with typed code; a utility CSS layer plus the product's own component kit; a pinned icon set; a hosted relational database; a hosted identity provider (users, plus organizations and billing as the shape declares); a git-push build host serving the public edge; a second, long-lived host only when the product runs an agent runtime that spawns a subprocess a function host cannot run, or when an agent's run outlasts the function time limit (`/pm:ai-in-product`); a model provider when the product embeds agents; a DNS provider with the proxy off for every name the app host serves and for the identity provider's records (an origin that holds its own certificate, such as a status host or a worker, may be proxied, and only proxied names get that protection); the identity provider's own emails first and a transactional email service for app email later (`references/transactional-email.md`); a cookieless behaviour analytics tool (not for a product aimed at under-18s); an error tracker named and unwired until its trigger fires; an uptime service, with a public status page the owner confirms before it exists; a unit test runner plus a browser test runner.

## Every workspace is an organization

Membership is required; a solo user is an organization of one and never needs to know the word. Reason: one workspace kind, one role set, one billing tab. Cost: an onboarding task in front of the app, and headless sign-in must land test accounts past it.

Reopen: a product for individual users declares the individual shape, with the workspace row keyed to the user. That keeps the product keyed on its own row, so a later move to organizations changes one row's key rather than every domain table, and it needs no organization management, second role or onboarding task. A product with teams stays an organization; a solo product may too. The individual shape was built once without billing, so a product that charges stays an organization until user plans are proven (`references/product-shapes.md`).

## Organization management is the provider's own modal

In the organization shape, open it from the provider's profile call or organization switcher, never a page the product builds. Its members tab invites with any role the instance defines, custom roles included. What the modal lacks goes in as a custom page inside it, whose data moves only through server actions that re-resolve the caller and recheck the permission the page is shown under.

Reason: the provider's components are the surface; they are dressed, never rebuilt. A hand-built invitation form was retired once the provider's role picker offered the custom role. Reopen: never; the individual shape has no organizations to manage.

## Pricing is the provider's table, its plans in one file

Whenever an organization-shaped product bills, checkout is the provider's own table on the public pricing page, signed out included. Signed out it renders cards with prices and no buttons, so the page supplies its own call to action. Plans, features and prices live in one billing file in the repository, applied to each instance by the provider's tool and read back by a test that fails on any drift. A server-rendered summary above the table derives every capacity from one plan module, and a unit test refuses any currency literal in application code. Plans live in the organization tab.

Reason: a price is written once, in the file the provider applies; the dashboard cannot drift from the file unnoticed (a read-back test went red the moment file and instance disagreed on one label).

Reopen: the landing may print its own plan cards when the signed-out table hides most features or carries no button, and must once it carries an analytics tag, provided every name, price and visible line is read from the billing file and the read-back test holds. Checkout stays the provider's table. The table's organization payer type: never while membership is required (an organization pays, one of one included; a user-tab plan is unreachable then). With no billing there is no pricing table or entitlement code. In the individual shape the user would pay, in the user-plans tab, which is not built yet.

## How you can tell it worked

- The product section lists "None" or each reopened default with its trigger, replacement and dated decision-log entry.
- A source guard or test pins each default the product keeps.
- Nobody re-argues a default without pointing to its trigger.
