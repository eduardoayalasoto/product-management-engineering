# Identity: gotchas and what to record

Purpose: Identity traps that failed silently the first time, and the settings to record with dated read-backs.

Use it when sign-in or the provider's components behave oddly, or you document the provider's configuration. Provider UI and versions change without notice; correct a stale line instead of adding a new one beside it.

## Gotchas

- A task screen runs before the app: with forced organization selection a new member meets it first and the session is pending. Read the instance's settings rather than assume a feature is off because the app does not use it.
- A development instance occasionally refuses a server action silently: an authenticated mutation returned 200 with a signed-out status and "dev browser missing" three seconds after sign-in, with cookies identical to requests accepted before and after. The aftermath is the cost: the action's own redirect runs, the sign-in component bounces back because the browser is signed in, the form clears like a success, and the suite fails much later on a missing row. Rule the harness out first (an action before the client script loads also answers signed out), then record any signed-out server-action response to name the cause.
- A major version may delete the signed-in and signed-out wrapper components, throwing at render: branch on the server instead, on a member route, never on the landing. A wrapper component in a public page brings the session wait back.
- The provider's dynamic flag on the root layout reads the session into every page; without a session cookie the read is local, so signed-out visitors gain nothing measurable from removing it. The provider takes the nonce and nothing else.
- Moving members off the landing removes a bounce nobody wrote down: update the sign-in and sign-up fallback redirects and every redirect parameter, or members land on the marketing page.
- A surface that skips the provider (a heavy public surface, about 238 KB of script saved on phones) cannot link same-tab into one that needs it, because the root layout does not re-render on client navigation. Make every such link a full navigation or new tab, pin it with a test, and never put a provider component on that surface.
- The provider's menus portal to the body and open behind a modal dialog (unseen, untouchable, silent). Wrap the dialog's contents in the provider's portal-container wrapper and let the dialog scroll an inner box.
- A design token named like one of the provider's own variables loops (a primary colour that refers to itself turned the button transparent). Alias through a name of the product's own.
- The provider fades the border colour it is given to 7 to 11 percent, expecting full strength, so a kit's faint edge token is faded twice. Pass the kit's text colour as the border colour; no variable brings a resting edge to 3:1 (about 1.3:1 on white at full strength), so where the kit holds control edges to 3:1 reaching it means overriding the provider's styles and confirming by computed edge on the rendered page, at rest and in focus. Some social logos are served as dark images; invert each that renders dark, in dark mode only. Measure on the rendered sign-in page in each mode; edges once measured 1.02 to 1.11:1 on production pages.
- Social buttons change form with the provider count: block buttons for one or two, icon buttons from three, the last-used provider staying a block above the row. A provider switched on in the dashboard changes the live page with no deploy. Style both forms and test with the variant forced each way, then measure the live page after any provider change.
- Production keys work only on the domains the instance is configured for; a site also answering on the host's default subdomain serves pages there but refuses sign-in. When production sign-in fails check: the host is a configured domain; the provider's DNS records still verify; social credentials have not changed.
- Sign-in can be down while every page answers 200: the production instance signs in through records on your own domain (sign-in, accounts, mail and two signing CNAMEs). When they stop resolving or are proxied, sign-in, sign-up and every OAuth grant fail while the health route and pages answer 200. Keep them DNS-only and give the monitor a check on the sign-in host.
- The production instance needs its mail DNS records and express consent to legal documents at sign-up, both dashboard settings a person confirms and records.

## What to record

Instances; components in use and that they are dressed through appearance variables referencing kit tokens; workspace model; roles and their mapping; billing tab, billing file, gated slugs and dated read-backs, and who holds manage-billing; that no feature is attached to a provider permission; test accounts (one per role); webhooks consumed; the cookies set on signed-out visitors (client-activity cookie under plain and suffixed names, plus the edge provider's bot cookies on the provider's frontend host; the privacy page names them); the OAuth re-read per instance for an MCP server; production mail DNS and legal-consent setting, confirmed by a person; a dated read-back or a screenshot of every dashboard setting.

## How you can tell it worked

- A signed-out visit to production sign-in shows readable control edges in each mode.
- The monitor watches the sign-in host, not only the health route.
- Every dashboard setting has a dated read-back or screenshot.
