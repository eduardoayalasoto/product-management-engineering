# Choosing defaults, continued: the session-free front door and legal pages

Purpose: Two defaults about the public side of the product: a front door that reads no session with a separate member home, and legal pages that exist before the first stranger is asked for anything.

Use it when you build the landing page, public header, sign-in landing or legal pages, or want to deviate from those defaults. Other defaults are in `references/choosing-defaults.md` and `references/choosing-defaults-sharing-and-operations.md`.

## The front door reads no session; members have their own home

The landing and every public page (legal, pricing, anything a stranger may open) render the same for everyone and read no session: nothing under them calls the session read, and the root provider takes the request's nonce but never a dynamic flag, which would read auth state into every page's HTML. A signed-in visitor on the landing stays there.

The member home is its own route (`/dashboard` unless the product names another). It calls the session seam itself (the check is in the page, never only in a layout), sends a signed-out visitor to sign-in with a redirect back to itself, and is where sign-in and sign-up land. In the individual shape the workspace row is created on the first visit there, never on the landing.

Shape: one root layout (several would reload the page between them); a public route group whose layout holds the public header and footer and reads nothing; an app route group whose layout holds the user button (and the organization switcher in the organization shape), every page under it checking for itself. The public header has one button to the member home, a plain anchor: a default prefetching link would run member code on every landing view, and analytics needs a full page load out of the landing. A small client component labels it from the provider's client-activity cookie (present and neither empty nor zero reads as signed in); the server renders the signed-out label, so the button works without JavaScript. The label is a guess used for nothing else: a stale cookie says "signed in" and the member home sends the person to sign-in at no cost.

On a server-rendered framework the landing is not static and this rule does not make it so: the nonce policy and theme cookie render every page per request. What it removes is session-dependent page work (provider calls and workspace writes a root-layout session seam can put before the first byte). Do not promise a signed-out speed gain: with no session cookie the read was local in the measurement, and the other reasons are architectural. One wait remains: the provider's middleware still runs on the landing to write the policy, and a browser with an expired token gets a refresh or handshake redirect first.

Rejected: redirecting signed-in visitors from the landing (in the proxy it is authorization by path, on the page it is the session read this rule removes, on the client the landing flashes and jumps); a "Sign in" link beside a "Dashboard" link (two hrefs make a wrong guess costly).

Tests that pin it: a source guard that nothing under the public routes or root layout imports the server session API, the session seam or the signed-in component, and the root provider has no dynamic flag (and, once analytics is on, that the files around the landing import the provider's client library only through the root provider); a unit test of the cookie parser (plain and suffixed names, zero, empty, absent); in the public browser suite, the landing renders with and without provider cookies and with JavaScript off, with no redirect; in the authenticated suite, sign-in lands on the member home, a signed-in visit to the landing stays, and a signed-out request to the member home lands on sign-in with a redirect parameter.

Reason: a stranger's first paint must not wait on the provider or database to decide what to show when it is the same for everyone, and a member gets one address that is theirs. Reopen: never for the session read. A static or CDN-cached landing reopens the nonce policy and server-read theme; taking the landing out of provider middleware reopens where the nonce policy comes from. Say which in the product section.

## Legal pages before the first stranger is asked for anything

Every sentence on them is checked against the code, including that they describe only what runs today, never a tag or job still to come. A first deploy the team alone opens is not that moment; the pages land with the front door (stage 8), and the deploy URL is shared with nobody before then (`/pm:legal-privacy`).

Reason: a page that promises a deletion the code does not do is the one a customer's counsel reads. Reopen: re-check the promises whenever the behaviour they describe changes.

## How you can tell it worked

- The landing renders identically signed in and out, with JavaScript off, and member code never runs on it.
- Sign-in lands on the member home and a signed-out request there lands on sign-in with a way back.
- Every sentence on the legal pages matches what the code does today.
