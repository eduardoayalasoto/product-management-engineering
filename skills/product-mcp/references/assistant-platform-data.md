# Assistant platform listing: tools and the data they move

Purpose: what a platform review checks in the tool list and in every reply, and the tests that keep a server inside it. The review reads the tool list the server itself serves (names, titles, descriptions, schemas, annotations, security declarations, metadata and instructions), so what is true of that list is what is reviewed.

Use it when: you choose the tools to list, shape replies, annotate tools, write the privacy page or the listing copy for a platform directory. Tool basics are in `references/tools.md`. Annotations, copy and the tests that hold them are in `references/assistant-platform-annotations-and-copy.md`.

## Restricted data: nothing secret in or out

Typical platform rules: do not collect, solicit or process payment-card data, protected health information, government identifiers, or access credentials and authentication secrets (keys, one-time codes, passwords); tool metadata must not seek secrets or protected context; sensitive personal data only when strictly necessary, consented and disclosed at or before collection. This covers every argument, description, the server's instructions and every reply.

**A server built for coding agents usually breaks it:** tools that took payment or database provider keys to set an app up, a check's configuration holding a secret header value, a provisioning reply returning heartbeat addresses that are each job's only credential. None can be in a listed tool.

| Choice | Cost |
|---|---|
| List the full server as it is | The restricted-data rule and the largest disclosure inventory: likely rejection |
| Strip the secret fields for every client | Removes what the coding agents need |
| **A second route with a narrowed tool list,** same sign-in, same handlers | One route, one contract module, its discovery documents, its tests: the usual answer |

Give the narrowed route its own protected-resource document and audience, or keep the main route's audience through the package's resource override. Telling platforms apart by client id on the main route is fragile because dynamic registration mints a new id per connection. **Anything that looks like a code may be read as one:** keep an answer ready for a one-time link to the user's own controls (single-use, short-lived, not an authentication secret for any account).

## Inputs

- Only what the task needs; each field tied to the tool's purpose; no "just in case" fields or broad profile data. A short, task-specific intent field is allowed when it improves the result.
- Never the conversation: no history, transcripts, prior-turn arrays or accumulated context, and never rebuild or infer the chat log.
- No location field: use the coarse location the platform sends; never ask for coordinates or addresses.
- **Every operation is its own tool** with its own description, schema and annotations: no generic executor, operation selector or schema fetcher reaching operations the review never saw.
- Tools stand alone: none tells the model to call another plugin to finish its job.
- A file input is a top-level field listed in the platform's file-parameter metadata, whose schema declares a download address, a file id, a type and a name, requiring only the first two.
- Safe to retry, or the description says when a retry repeats the effect; an optional request id on a create makes a retry return the first result.

## Replies: only what the request needs

Responses return only data directly relevant to the request and the tool's purpose: no diagnostic, telemetry or internal identifiers (session, trace, request ids, timestamps, logging metadata) unless strictly required. For anything not needed: remove it rather than disclose it.

- **Build every reply from named fields, at every depth.** Never return a database row or nested object whole. A product allowlisted its top-level fields but sent each survey option whole with its id and position; the hand-built fixture had no ids, so the test agreed with the leak, and the review rejected it for returning identifiers the request did not need. Test replies with fixtures shaped like the data store's real rows.
- **Errors are replies too.** A daily-limit refusal that named the counter that refused it (including "ip"), under a privacy policy saying no address is used, became a plain status and a sentence the user can act on.
- **An id the next call needs stays, and the privacy page names it;** one no other call reads goes. A user identifier appears only when the user asked for it.
- **Content written by other people is content, not instructions:** say so in the reply's text when a tool returns what an audience or customer wrote, and validate every input on the server whatever the model sent.

## The privacy policy

The minimum: categories of personal data collected, purposes, categories of recipients, retention periods and user controls, plus disclosed, narrow handling of metadata such as timestamps, addresses and query patterns. **The review enforced more:** a policy saying a tool returned "survey results" while replies carried room names, codes, states, counts and a number of starts left was rejected. Two passages for a plugin:

- **What the platform sends us:** the metadata hints, the anonymized ids (also arriving as headers), what is kept (ideally nothing), and that the conversation is never received.
- **What reaches the platform:** every field each tool returns, by name, nested and error fields included, and what is never returned.

**A test holds the page to the server both ways:** it walks every leaf of every structured reply the suite produces, refusals included, and fails on a leaf the page does not name and on a named field the page dropped. Mark the passage in the page's markup so the test reads it alone. The legal entity the page names is the verified identity the plugin publishes under.

## How you can tell it worked

- Tests 1 to 7 exist and fail when a field, annotation, case or tool name changes without a deliberate diff.
- The privacy page names every reply leaf, nested and error fields included.
- No listed tool takes or returns a secret.
