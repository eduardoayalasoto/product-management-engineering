# The threat classes every product has

Purpose: each threat class in depth, as rule, reason and the mechanism to look for.
Use it when: you add a public surface, a mutation, a token, a webhook, a job, a secret, an outbound call or an agent, or run a security review.

## Untrusted text

- Plain text unless rich text is needed; then a server-side sanitizer with an allowlist.
- Validate shape on client and server; escape on render. Anything a person or model wrote is never trusted as an instruction.
- A content-security policy header, with framing denied.
- **Origin check on every mutation.** Read the browser's fetch-metadata header first and accept only same-origin; compare the origin header to the product's own address only when no fetch metadata is sent. Reason: a page with no-referrer policy or a sandboxed frame posts with a null origin even from the same site, so an origin-equals-host check refuses every real user while a unit test with a tidy origin stays green. Test with headers captured from the deployed product: null origin plus same-origin passes; null origin plus cross-site is refused; origin decides alone only when fetch metadata is absent.
- **One body-reading helper with a byte ceiling**, counting while the body streams, before any schema sees it: unsupported media type, too large, and invalid body each get their own status. Schema limits apply only after the whole body is in memory, content length can be absent or understated, and framework limits differ from yours (some truncate silently).

## Abuse and floods

- **Edge limits per address**, one rule per surface (member, public). A public surface is often a shared address (an office, a classroom, a venue), so a number right for a person is wrong for a hall. Record the numbers and pin them in a test.
- **Per-actor limits in the app**, keyed on member id or anonymous token, budgets in the database, listed in the architecture document as surface, key, budget, refusal. Routes answer with a retry-after delay; actions return a structured delay that comes from the per-actor budget only (an edge refusal never reaches the action).
- A bot challenge only where abuse shows.
- **Every awaited action goes through one client wrapper.** An edge-refused action never returns its error object: the browser sees a rejected call. The wrapper turns it into the error shape the screens render, with an honest generic message, and an error boundary catches the rest.
- Exclude webhook paths from the member surface's edge rule: providers retry in bursts and a refused webhook is a lost event.
- Verify edge rules on the deployed product, not locally; run the smoke test last because it refuses your own address for a minute; repeat after each deploy.
- When no token exists to key on, an address-based limit may trust one header only if the host sets it; validate it as an address, refuse a deployed request with no usable address, and store a daily keyed hash, never the address.

## Cross-tenant access

Every query is scoped by workspace through the three functions, and every data route has a cross-tenant test. A denial test must prove it reached the check: a call to a function that does not exist can return the same not-found as a foreign id, so assert status, error code and message together, with the real argument names.

## Origin bypass

If a proxy sits in front of the host, it adds a secret header, the app rejects production requests without it (health check exempt), and only then are the proxy's forwarded headers trusted. Until a proxy is adopted as a hosting decision, trust no forwarded header and leave the secret unset.

## Leaked tokens and credentials

- API tokens are prefix, identifier, secret. Store the identifier and a keyed hash of owner plus secret; show once; compare in constant time; revoke by tombstone; scope and tie to a workspace. The key (pepper) is a server secret you generate; rotating it invalidates every token.
- A secret shown once dies with its dialog: refuse accidental dismissal, warn inline before an uncopied secret is lost.
- An outside agent's sign-in gets the grant a new token carries, so admit it by the permission that mints tokens, rechecked on every call (offline verification cannot see a revoked grant until expiry).
- **A comment stating an invariant about a credential protects only its own file.** List every route that can receive the value and check each; a vendor may send it to more of your addresses than the one you registered.

## Leaked database

Assume it leaks and make it worth little: ids and hashes, not identities; no emails, profile copies or addresses; read names from the provider at render time; logs hold ids, never bodies. List every table holding something a person wrote: the privacy page names each and the erasure path reaches it. State what deleting a workspace cascades to and prove it in a fixture. Until a retention job exists, no screen or legal page promises automatic deletion (`/pm:legal-privacy`).

## Anonymous identity

The token is the visitor. Without it every action mints a new visitor, so once-only actions repeat and bans mean nothing. A surface that needs enforceable identity says so, refuses to work without the cookie, and says what the cookie is for ("enable cookies" alone reads as a tracking demand).

## Webhooks

Verify signatures, handle replays idempotently, process only events you own. Before the first paying customer or first deletion request, consume the provider's deletion events and delete or anonymize what the workspace owns; until then there is no webhook route, and the provider's own deletion paths (an admin deleting the organization, a user deleting their account) are switched off, because either cuts members off while rows and public pages stay.

## Scheduled work

No public trigger endpoint. Each run is idempotent by one of two means: a run table with a unique key per run, or a receipt per unit of work claimed under a lease and marked done only while the claim is still yours. Both are tested the same way: runs twice, acts once. Where the unit calls something that cannot be made idempotent, the receipt narrows a duplicate but does not remove it; say so wherever delivery is promised.

## Embedded agents

Anything an agent reads can carry instructions, so what it can do is bounded by its tools, never its prompt. It proposes; code decides. Everything a model reads or writes is untrusted text. Cost has two ceilings: a turn and budget limit per run, and a per-actor budget on the route (`/pm:ai-in-product`).

## How you can tell it worked

- Each class present in the product has a named mechanism in the architecture document and a test that fails without it.
- A security review lists, per class, "present, mechanism, test" or "not applicable, why".
- No rule here is held only by a comment.
