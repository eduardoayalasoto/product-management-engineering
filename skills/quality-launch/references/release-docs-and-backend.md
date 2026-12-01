# Release documents, bookkeeping and the back end first

Purpose: the documents pass, the backlog sweep and the back-end-first ordering that complete a multi-artifact release after the candidate is finished.

Use it when: you run steps 5 to 7 of a release log, or a client needs new behavior from its back end. The log, who decides and the candidate checks are in `references/release-runbook.md`.

## B. Documents and bookkeeping: one pass, then one review

5. **Staleness check on every release-facing document:** README, listing text, assistant instructions, architecture document, test document, the package description and metadata. When the release changes a state every document describes (production exists, a service moved, a capability went live), search all of them for the phrases of the old state and fix them in one pass, not line by line as reviewers name them.
   - A generated listing is regenerated, never hand-edited, and a test holds the committed file equal to the generator's output.
   - Re-read the public marketing copy against what ships before every production promotion; on a pricing page a drifted promise is worse than a support ticket.
   - Then run one independent documents round with one question: which sentences assert behavior the product does not have? Name the range, say it is documentation only, exclude prose you would have written differently and omissions that do not mislead. A rewrite inherits the claims it does not examine.
6. **Changelog section and version**, terse.
7. **Backlog sweep: close every entry the release resolved.** Strike the heading with the version it shipped in, say what shipped and where it lives, keep the original diagnosis underneath and never delete the entry. Check its premises, not only its status; a stale premise sends the next reader to plan against a world that no longer exists. Better: close the entry in the change that fixes it, and let the sweep be the backstop. An entry whose revisit trigger this release fires is acted on or re-set with a new trigger and the reason; a trigger left firing is a deferral nobody decided.

## C. The back end first, whenever the client needs anything new from it

- **A client that relies on new back-end behavior is not published until that back end is in production.** A back end that predates a new message drops it silently: no error, the data just never arrives.
- **Every back-end release stays usable by the last published client.** Protocol changes are additive; the client gates a new affordance on having received what feeds it (capability detection), never on a version number, and degrades rather than showing a control the other side cannot answer. Do not bump a protocol version to protect an ordering you control: order the release, do not break the contract. A frozen-fixture compatibility suite holds it (`references/test-harness-layout.md`).
- **The order:** back-end gate, development deploy, smoke, production promotion, every runtime the push does not build brought current (a fleet one host at a time), production smoke, client release tests, client tag and publication. Record every repository's version id with any cross-repository result.
- **Promote by fast-forward, never through a merge request merge.** A merge commit on the release line breaks the fast-forward rule, and the next promotion can no longer fast-forward.
- **When two repositories share a contract file, keep it byte-identical** and pin its version with a test in each. Every contract change bumps the version and needs each side's explicit agreement before builds start. Probe each published client's parser before widening a response; if a client would reject it, ship client tolerance first.
- **An unauthenticated smoke cannot see the authenticated path.** After a deploy that touches sign-in, sessions, ownership, entitlements or connection admission, also run the authenticated canary on dedicated canary credentials. A development environment on a different identity instance is no evidence about production sign-in; say so.

## How you can tell it worked

- Every release-facing document was searched by old-state phrase and one independent documents round ran.
- The back end carrying new behavior is in production before any client that relies on it is published.
- Every backlog entry the release resolved is struck through with its version.
