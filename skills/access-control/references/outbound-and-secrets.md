# Secrets, outbound calls and customer credentials

Purpose: the rules for your own secrets, for fetching addresses customers type, and for storing customers' credentials.
Use it when: you add a secret, a webhook target or customer-supplied address, or store a customer's key.

## Secrets

- Never in the repository, an address, a log or a client bundle; server-only modules; only variables marked public reach the browser, and the configuration schema refuses a secret-shaped value in a public variable at build time.
- A value you generate (cookie secret, token key) is generated when added, not left as an empty placeholder.
- **Leaked key:** rotate at once, new value beside old, every holder updated and redeployed, then revoke the old; if it is being used against you, revoke first and accept that holders fail. Planned rotation runs the safe way round. Every runtime holding a copy is a holder.

## Calls to customer-supplied addresses

A product that fetches an address a customer typed makes the request from inside your network. Treat it as hostile:

- Secure scheme only, on the ports needed.
- Resolve the name and refuse every non-public address: loopback, private ranges, link-local (including the cloud metadata address), shared address space, the unspecified address and the mapped form of each.
- Connect to the address you checked (one lookup, to defeat rebinding); certificate still verified against the hostname.
- Follow no redirect automatically; check each hop, small hop limit.
- Cap time and response size; send nothing of yours; report failures in the customer's terms, not raw network errors.
- Test: a name resolving to loopback, a redirect to the metadata address, and a name answering public first and private second.

## Customer secrets at rest

A credential the product holds to act for a customer is encrypted before it reaches the database, with an authenticated cipher and a fresh nonce, under a key held outside the database whose version is stored beside the ciphertext; bound to its row (workspace and secret id as associated data); decrypted only where used; never shown back (last four characters and date only); deleted with the workspace; re-encrypted before an old key is retired. A runtime that only accepts the secret need not be able to read it.

## How you can tell it worked

- No secret appears in the repository, an address, a log or a client bundle.
- The refusal tests (loopback, redirect to metadata, rebinding) pass.
- A stored customer credential is never shown back after saving.
