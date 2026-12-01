# Database gotchas in depth: connections and a flaky hosted project

Purpose: Connection, TLS and hosted-project traps, and how to classify an intermittent integration failure.

Use it when you write a connection string, set TLS, connect from a machine without IPv6, or an integration test fails intermittently. Query and function traps are in `references/database-gotchas-in-depth.md`.

## Connections

- **The direct database host is IPv6-only** unless the project has the IPv4 add-on. A machine without IPv6, including many home and office connections, cannot reach it, and the failure reads like a wrong password or a dead host. From such a machine use the session pooler (the exact host is in the dashboard's connect dialog; the login is suffixed with the project ref). Session mode behaves like a direct connection; the transaction pooler does not support prepared statements. Keep saved URLs on the direct host where the runtime has IPv6 (a worker's pooling proxy, a cloud box) and let operator commands switch to the pooler for themselves.
- **TLS is whatever each URL asks for.** Enforcement is off by default, so a URL with no ssl mode connects in clear, including an operator's create-role-with-password statements.
  - With the node driver, require alone does not mean what libpq means: without the libpq-compatibility parameter it verifies the certificate against public authorities, and the provider signs with its own CA, so the connection fails. Use verify-full with the provider's CA as the root cert. Where the CA file cannot ship, require plus the libpq-compatibility parameter encrypts without checking the certificate; record which components run that way.
  - On the command-line tool's connection-string option the URL's own ssl mode means what libpq means, and the tool adds the compatibility parameter itself, so add verify-full with the root cert (or require to encrypt without checking), and never add the compatibility parameter.
  - Then turn enforcement on, but only after every URL asks for TLS, or you cut off the ones that do not. Record the posture (enforcement and network restrictions) in the integration notes. A read-only check once found enforcement off on both projects and two components, including the commands setting login passwords, connecting in clear.

## The hosted development project fails intermittently, in three costumes

1. A CDN gateway error page (a 520 or 522 HTML body) printed into the test output.
2. A bare timeout at exactly the test budget: the test's budget runs out before the gateway gives up, so no error page ever arrives.
3. An assertion that received an HTML document where JSON was expected.

Signature: integration tests only, never unit; a duration equal to the budget; a different file every run, green again minutes later. What to do: search the whole red log, not only the failure list, for an HTML tag, the provider's domain and a request-trace id. An error page is enough to blame the vendor; its absence does not clear the vendor, nor does a passing light probe or a branch-status listing reporting healthy. A retry guard that knows one costume misfiles the other two. Record a cause only when a mechanism explains both the hits and the misses; one correlation is not evidence. A flaky run is not a pass; judge a suite on a series. Seven gate runs went by once before the cause was read out of the log body, and a cause written after two runs had to be deleted after the third.

## How you can tell it worked

- No URL connects in clear; TLS posture and connection host are recorded.
- A flaky integration failure is classified from the full log, not the failure list.
- A cause is recorded only when one mechanism explains both hits and misses.
