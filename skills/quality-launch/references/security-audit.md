# Security audit (static)

Purpose: map entry points to trust boundaries and dangerous sinks, compare intent with implementation, refute every candidate, and report only what survives with cited evidence.

Use it when: a release proposes a security pass, access control or data exposure is in question, or the product handles other people's data or money. Scope and rules shared with the performance audit are in `references/static-audit.md`.

## 1. Map entry points and sinks

Read every file in scope in full (recall first), then find callers and downstream sinks.

- **Entry points:** request and remote-call handlers, serverless functions, webhooks, queue consumers, upload handlers, sign-in callbacks, endpoints triggered by schedulers.
- **Sinks:** raw queries and filters; command execution; dynamic code evaluation and dynamic imports; HTML rendering and templates; outbound requests; file paths; permission and role writes; logs and analytics; deserializers and archive extraction; response headers and cache directives; prompts and tool calls of automated agents.

For every value reaching a sink, decide whether an attacker can influence it and trace it to its source.

## 2. Inspect the four high-value paths

Authorization, data access, session and identity, and input-to-output encoding, across files. Compare sibling handlers: if one enforces a check another omits, the omission is a finding. Input in one module reaching a dangerous operation in another is where real bugs hide.

## 3. Cross-reference intent

Apply `references/intended-vs-implemented.md` against the system documents. A rule documented but not enforced is a finding on its own. If documents are absent, say so and recommend creating them first.

## 4. Self-refute every candidate

Keep unless evidence at a specific location shows one of: a real sanitizer, encoder, validator or authorization check stops it at the sink; the sink is not dangerous (typed, hard-coded, isolated); a client-side gate is re-enforced on the server; an unvalidated credential is immediately forwarded to a system that validates it; a flag gates the path and users cannot influence it per request; the path is unreachable in production.

Name the attacker and the victim first. Refute only when the sole victim is the attacker on their own device, account or data and no shared system or privilege boundary is crossed. Never apply that refutation to outbound-request sinks, shared billing or quota, data exposure, cross-customer or cross-principal flows, or server-side execution and rendering. Never refute merely because the code is old.

## 5. Verify citations

Re-open every cited location; confirm line and quoted text are current.

## 6. Report with a coverage backstop

Map each surviving finding to a standard top-ten list of web application risk categories. For each category with no findings write "examined, none found" or "not examined" with the reason. Three categories are easy to underweight: cryptographic failures (plaintext or weakly protected credentials, tokens or personal data; predictable tokens), vulnerable components (only where a reachable exploit path exists, not version drift), and logging failures (access denials and privileged actions that leave no trace).

## High-miss checklist

- Privileged data clients that bypass row-level rules: every authorization decision must then be in code; flag queries missing the owner or tenant filter.
- Claims from an external identity provider trusted without checking how they map to data scope.
- Check on one identifier, action on another that is never proven to belong to it.
- Forgeable request signals: endpoints gated by a query parameter, guessable header or unsigned payload instead of real authentication; worse when they mutate data, send messages or trigger paid usage.
- Encoding for the sink, not only validation of input; content security policy that is missing, uses wildcards or allows inline scripts.
- Prompt injection and agent abuse: untrusted content reaching a model prompt; attacker text driving a privileged tool call; exfiltration of instructions or secrets; unvalidated model output flowing into a query, command or page.
- Server-side request forgery and renderer abuse: attacker-influenced addresses or markup reaching a fetch or a renderer.
- Validator and consumer differences: unanchored patterns, prefix allow-lists, normalization on one side only.
- Fail-open paths: error, timeout, cache-miss, stale-cache and flag branches that default to allow.
- Secrets and personal data in logs, traces, analytics or error bodies.
- Public-data-only violations: public or bot routes that over-fetch private fields.

## Severity anchors

- **Critical:** unauthenticated or cross-customer access to data, money or execution.
- **High:** an authenticated user crosses a privilege or customer boundary, or secrets or personal data leak.
- **Medium:** a boundary that holds only by accident (fail-open path, forgeable signal) or needs an unlikely precondition.
- **Low:** a defense-in-depth gap with no direct exploit path.

Lead with the highest severity; beyond about twelve findings, consolidate the tail by root cause.

## Finding format

```
N. [Severity] [Category] [location]
   Evidence: [location - verbatim snippet]
   Attack scenario: attacker -> sink -> impact, step by step
   Impact: what data or functionality is compromised
   Fix: concrete change
```

Do not report generic hardening with no concrete impact, outdated components with no reachable path, or test code that does not ship.

## How you can tell it worked

- Every finding quotes the code it accuses at a current location and names attacker and victim.
- Each top-ten category is marked with findings, "examined, none found" or "not examined".
- Refutation carve-outs were applied correctly (no cross-customer or outbound finding dropped as self-harm).
- The audit did not modify what it audited.
