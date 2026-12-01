# Identity: content security policy, headers and public keys

Purpose: How the content security policy and response headers are produced and proven, and how public and secret keys are validated in the schema.

Use it when you set response headers, a nonce policy or key validation. The suite is in `references/identity-signed-in-test-suite.md`.

## The content security policy and response headers

Every app needs a policy header (`/pm:access-control`). Take the nonce policy from the identity provider's middleware, never a hand-written one: the middleware writes a policy its own scripts satisfy, while a hand-written one must keep up with every origin sign-in loads from. Configure strict mode with frame-ancestors none, object-src none, base-uri self and img-src self plus data (the provider merges these into its own). The data image source is there for the provider itself: the sign-in and sign-up components draw an inline SVG the default policy refused with a console error on every visit; a browser test loads both and fails on any policy refusal. Strict mode issues a per-request nonce with strict-dynamic; the framework's own scripts carry it because the policy is also set on the request headers it reads. A nonce needs dynamic rendering, which app pages already have.

- A third-party origin joins the directives only once its integration is wired (cookieless analytics adds its connect and image origins once a project id is set).
- Static headers on every path: nosniff; strict-origin referrer policy, so no page hands its path and query (an id, an invitation ticket) to the next, never no-referrer, which makes the browser send a null origin; frame denial.
- A surface that must be framed gets its own policy and branch in the proxy, never a hole in the general one. A standalone static landing document gets its own policy as static headers, admitting only the sources it uses (`/pm:analytics`).
- Prove headers on raw responses from the landing and from a page reached by an id: frame-ancestors none and strict-origin on both; on every response carrying the provider's policy a nonce is present and two requests get different nonces. A product once deferred its policy believing it must write a nonce-aware one itself; the middleware is that policy. The middleware also runs on the landing, so a browser with an expired token gets a refresh or handshake redirect before any page renders; only a page outside it avoids that, and it loses the nonce policy.

## Public keys and the schema

Publishable key: needed at build, compiled into the bundle, low risk. Secret key: critical. The schema checks each key's shape and every public-prefixed key refuses a secret-shaped value, at build, with a test that the message does not contain the secret; a host that scopes secrets away from the build still validates the public half at build. Nothing in the provider or framework stops a secret key pasted into the publishable variable, and both keys sit side by side on one dashboard page and are pasted by hand; if a build or dev server ever ran with it, rotate. The server's sign-in redirect reads a dedicated public sign-in-URL variable, not the provider's setting; set it or redirect yourself, or a development instance is sent to the provider's hosted portal. Further variables: the webhook secret (empty until needed), the test email and code (tests only; the code is the password to every test account, so change the default).

## How you can tell it worked

- Raw responses show a per-request nonce, frame denial and strict-origin referrer policy on the landing and on an id-reached page.
- A secret-shaped value in a public variable fails the build and the message does not contain the secret.
- The sign-in redirect variable is set so development is never sent to the provider's hosted portal.
