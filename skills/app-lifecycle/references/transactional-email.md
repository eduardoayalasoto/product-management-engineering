# Transactional email

Durable, honest delivery of app email: sent once in practice, never lost, with one-click unsubscribe. Use it when you add transactional or alert email, choose a provider, or debug "sent twice" and "never arrived". It applies to any provider with an HTTP send API. The identity provider's own email (sign-in codes, invitations) is not covered.

Four terms: an event is what happened; a message is one email about it to one recipient; a receipt is the durable row saying what became of that message; the sender turns pending receipts into provider calls, wherever it runs.

## What binds

1. **The event and its pending message commit together.** A trigger on the event's table writes an outbox row in the same transaction, unique per event and kind. Code that inserts the event and "then queues the email" has a crash window. A restricted writer needs a privileged-definer trigger, never an insert grant on the outbox.
2. **One receipt per message, unique, written before anything is sent.** Unit: event, channel, recipient, with a unique constraint so expanding twice adds nothing. A receipt holds the member's id, never their address; addresses are read from the identity provider at send time. If it cannot be read, the event waits; it is never expanded into an empty list.
3. **Claim under a lease, send only while the claim is fresh, mark only while it is still yours.** Claim due receipts with skip-locked row locking so two senders never claim one; a pass may repeat, overlap or be missed and caught up. Mark with a condition on the claim token; zero rows updated means the claim was lost. From a runtime whose connection can drop, claim one at a time.
4. **Classify the provider's answer.**
   - Accepted (a message id): sent, with the id.
   - Refused this message (invalid address, inactive recipient): failed in your own words, never retried.
   - Did not take it (429, 5xx, refused token, request never left): back to pending with growing delay (30 s, 1, 2, 5, 10, 30 minutes, then hourly), failed after a fixed number of tries.
   - No answer (timeout, dropped connection, crash before the mark): stays sending. A request that never left the machine is safe to retry at once; one that left and timed out is not.
5. **An unanswered send is settled, never resent blind.** With an idempotency key, retry with the receipt id as key and a deterministically composed body. Without one, put the receipt id in message metadata and search the provider by it: found means sent and reconciled; not found means send; search failing means wait. Ask only after the lease has run out, because search lags acceptance and flickers. Reconcile against the server that sent it, so a token rotation stays on one server.
6. **There is no exactly-once.** Say "at least once, with duplicates made rare" and promise nothing more in copy, docs or terms. A duplicate can still go out if the provider accepts a request long after the sender gave up, if search has not settled, or after an idempotency key expires. A message can be marked failed that the recipient got. A channel that cannot be asked (a chat API without search) is at most once: mark an unanswered send failed, saying it may have arrived, and never resend.
7. **Timings fit together.** With lease L, freshness F and send timeout T, the latest the provider can accept is F + T after the claim, and the search is asked no earlier than L after it. Make L - F - T far larger than the search's settling time (for example L 300 s, F 120 s, T 10 s).
8. **Unsubscribe is one-click by POST, and a GET never acts.** Every unsubscribable message carries the list-unsubscribe header with one HTTPS address and the one-click post header (RFC 8058), both covered by the DKIM signature.
   - The one-click address acts only on a POST whose body is the one-click value, answers directly (no redirect), needs no cookie or sign-in, and has no origin check; the token is the authority.
   - A GET goes to a page that checks the token, says what will stop and has one button. The footer link goes there too.
   - The token is the receipt id plus an HMAC of it, deterministic so a retried send carries the same link, checked in constant time before any query. Rotating its secret breaks every link already sent: rotate only after a leak.
   - It stops what that receipt reached: a member's receipt suppresses that member on that channel. A confirmation email carries no unsubscribe.
9. **An address someone typed gets one confirmation email and nothing else until confirmed.** The link carries a random token stored only as a hash, expires in days, and is confirmed by a button press, not by opening the link. Confirmation emails have their own sending budget per member and workspace, because they go to addresses the app does not know.
10. **One provider server (or account, project) and token per environment.** Development's token never sends to customers; production's is never in a development file.
11. **Development sends every email to the provider's discard address, and production refuses that setting.** Each receipt records that it was redirected and the screen says so. The production build and every production deploy of the sender refuse a non-empty redirect.
12. **Disable tracking in every message**, in each send call, not only server settings: no open pixels or rewritten links. Plain text unless more is needed. The footer says, truthfully for that recipient, why they get it.
13. **Logs hold ids and counts, never bodies, recipients or the provider's response body.** A receipt holds the provider's error number and your own words.

## Messages that depend on each other

A follow-up (a "resolved" after an "opened") goes only where the first went: its receipt exists only if the first's does for that channel and recipient, records it as the predecessor, is claimed only once the first is sent, and never sends if the first failed (the claim function closes it as failed in the same transaction). No channel added in between gets a lone follow-up.

## Setting it up

- Verify the sender domain before the first send: SPF, DKIM and the return-path record, all DNS-only. Policy at monitor-only with no reporting lets anyone spoof the domain: rank it as a risk and tighten once mail flows.
- A new provider account may be restricted until approved; the code reports that in plain words.
- Set the provider token and sender address together or leave both empty. The unsubscribe secret is an irreplaceable key (`references/environments-and-secrets.md`).
- The sender runs anywhere a schedule can call it. A runtime other than the app gets its own database login limited to the sender's functions and is deployed separately (`references/data-and-database-production.md`). Overlapping senders are safe by item 3, which makes cut-overs safe.

## Proving it

Test the real sender functions against a real database with every migration, using a fake provider that can accept, refuse, fail or hang:

- a retried send after a 5xx goes once; a dropped answer is settled by search with no second send; a crash before the provider is sent on the next pass;
- several senders racing send each receipt once; a refusal is not retried; a stale claim never sends and its mark is refused;
- a follow-up waits for its first, skips an unreached channel and never sends after a failed first;
- the redirect is recorded and a production build with it set fails;
- unsubscribe: a GET changes nothing, a POST without the one-click body is refused, a forged token is refused before any query.

Then drill the real provider using only discard addresses: one event, one message, a second pass that sends nothing, and a simulated crash after the send that is settled from search without a second copy. Backdate a claim instead of waiting out the lease, and wait for search to answer "found" several times in a row first. Run production's own drill before customers rely on it.

## How you can tell it worked

- A real message reached a real inbox once, and a retry did not send a second.
- One-click unsubscribe worked from the message as received.
- The product's copy and terms never say "exactly once".
