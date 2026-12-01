# Choosing defaults, continued: share cards, live updates, rate limits, monitoring, analytics

Purpose: Defaults for what strangers see in a pasted link, how live updates and rate limits work, and how the running product is watched and measured.

Use it when you set up sharing metadata, live updates, rate limiting, monitoring or analytics, or want to deviate from one. The first half and the rules for reopening are in `references/choosing-defaults.md`; the front door and legal pages are in `references/choosing-defaults-front-door.md`.

## Share cards: no page declares its own social metadata

The root layout carries only globally true fields (type, site name, locale, card kind); every page states a title and description and the framework builds the card from them. Each segment's image is a file-based share image whose fonts come from installed files read once, never a request-time fetch. A source guard refuses the social-metadata keys anywhere else under the app directory, and the assertion reads the raw response body, never the DOM. A page reached by an unguessable id gets a neutral card and a no-index directive. A canonical link is stated per indexed page and never on the root layout, because a root canonical is inherited by every page that states none and each no-index page would then name a different URL as canonical.

Reason: frameworks merge metadata shallowly onto the resolved object, so a page-level key can silently discard the file-based image. Icons that go with it: a well-formed vector icon and a checked-in raster favicon rendered from it. Reopen: never.

## Polling, not realtime

Poll every five seconds while the tab is visible, pause during the visitor's own mutation, over a public snapshot function and an allowlist data object (a typed object listing exactly what a public read may return; nothing a member wrote for members reaches a public surface).

Reason: bounded public reads supply live updates without reopening the browser's database boundary (no browser ever holds a database key). Reopen: when the five-second delay is the complaint, not before; then decide realtime as its own question (`references/data-and-database-production.md`). A product with no surface that must change while a person watches has neither.

## Two per-IP edge rules, write methods only, one per surface

One rule for the member surface and one for the public surface, carried by passthrough edge functions; per-actor budgets in the database behind them. HTTP routes answer 429 with a retry-after header; server actions return a structured retry delay, taken only from the per-actor budget, because an edge refusal never reaches the action and arrives in the browser as a rejected call that one client wrapper turns into the screen's error.

Reason: on some hosts the method and rate-limit options exist only in an edge function's inline config, and a public surface often shares one IP (a hundred phones on a venue's Wi-Fi are one address). Reopen: a product with no public write surface needs one rule, not two.

On a host with no edge rules, move the per-IP limit to the first layer you control: a proxy in front where the host accepts one (the origin seal in `references/capability-proposals.md`), or, where the host's own proxy sets the client address and nothing reaches the app around it, a per-IP budget in the app keyed on that address. Otherwise per-actor budgets stand alone until a proxy arrives, and the product section says so. The threat-model rule behind this is `/pm:access-control`'s.

## Monitoring is the health route plus an external monitor

The health route checks configuration and database reachability, returns a count and never a row, and is the one route an origin seal must exempt. A proxy layer protects nothing by path; every page checks for itself. The monitor probes the health route, on whatever service the owner already uses or a new one. A public status page linked from the footer is the default, confirmed by the owner before it is created, because on some services creating the monitor publishes it and the agent cannot take it down. Error tracking is named and unwired (`/pm:measure-operate`).

The outside monitor watches every runtime the product runs, not only the app. A worker, a second host or a scheduled job reports nothing through the app's health route. Give each a check of its own from outside: a health route for whatever serves requests, and for scheduled work a dead-man check (a heartbeat the job sends and a monitor that alarms when it stops). Where sign-in runs on the identity provider's hosts under your domain, add one there too. A check the system runs on itself is no witness when the system is what is down.

Reason: a 200 landing page hides a dead database, and a green health route hides a stopped worker. Experience: an infrastructure pass ranked "nothing outside watches production" its first risk, with a single watchdog that read only probes, never the app, status host, alert sender or itself. When: proposed once go-live's done-when holds, not before, since development has nothing to watch. Reopen: the service, when the owner uses another; extend when error tracking arrives.

## Behaviour analytics, cookieless

Use a standalone static landing document with safe URL and referrer inputs and full-load exits (`/pm:analytics`). Both halves: cookies off in the analytics project and both storage consents denied from the page. A unit test forbids the word "granted" in the component and checks the denial is queued before the tag; a browser test reads the cookie jar and web storage. Analytics is off entirely when the project id is empty.

Reason: the product ships with essential cookies only; whether it may also go without a consent banner is the owner's call with counsel. Reopen: any non-essential cookie brings the banner.

## How you can tell it worked

- A raw-response check shows each public page's card with title, description and image, and no page-level social keys exist in source.
- Every runtime, including workers and scheduled jobs, has an outside check, and the monitor was proposed only after go-live.
- Analytics loads nothing when its project id is empty.
