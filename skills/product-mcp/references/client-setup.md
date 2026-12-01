# Clients: how each connects and what to verify

Purpose: per client kind, how it connects, what to verify, and how to write setup instructions that do not overclaim.

Use it when: you record a verified client, write setup instructions, or debug a client that cannot connect. Listings and packaging are in `references/directories-and-registries.md` and `references/companion-package.md`.

**A client works only once a happy path with it is recorded:** the date, the client and its version where it shows one, who ran it, against which environment, and which tools were called. Write it in the distribution record. Route tests, a directory's scan and another product's record are not that record: a product built with all of this in hand still lists every client as untested for itself until it has its own.

## Client kinds

| Client kind | How it connects | What to verify |
|---|---|---|
| Hosted assistant, custom connector | Add the endpoint address; the provider's sign-in, consent and organization picker | Sign in, choose the organization, call a read and a write; note whether it registered by metadata document or dynamic registration |
| Hosted assistant, directory plugin | The plugin package; no sign-in for an anonymous surface | Before approval, every tool against production through a custom connector created as a plugin; the listed plugin once approved (`references/assistant-platform-package.md`) |
| Command-line coding agent | Add the endpoint with the HTTP transport, then sign in from its server menu; or with a bearer header whose value is a variable reference, single-quoted so the configuration holds the variable's name, with the variable set in the environment the agent starts in (unset, the literal text goes out and the connection fails) | Both ways in |
| Desktop assistant | A desktop bundle from the package, which asks for the token and stores it as a secret; or a third-party remote bridge in the local configuration with the bearer header | Both ways in |
| Editors with one-click links | A link built from the server name and endpoint in the editor's own link format (recheck each time; a base64 or URL-encoded configuration) | The link installs and a call works |
| Protocol inspector | Its CLI, registering itself by dynamic registration | A full run; an automated browser grant can replace it for sign-in |
| Other JSON-configured clients | The stdio package with the token in its environment block | A call through the package |

## Notes

- **Where the authorization server lives.** A production grant with the provider's production instance on the product's own subdomain worked with a hosted assistant. A reported risk is that some clients misbehave when the authorization server is on a different domain (a shared development domain is that case); record which registration mode each client used, and mark the shared-domain case untried until it is.
- **Before approval a plugin runs only from a local install** in a desktop app or a coding agent; a ZIP uploaded as a personal plugin offered only "open in desktop app" on the web. So on the web, test and record the review video through a custom connector pointed at production.
- **Command-line agent with a token:** the configuration holds only the variable's name; a value typed in is written into the configuration file, so tell users to keep that file out of shared project configuration and source control.
- **A bridge that proxies a remote server is a third party and receives the token;** say so where you document it (the entry runs the bridge with the bearer header, the token in the entry's environment, then a restart).
- **The desktop bundle** is the package's, built and released as in `references/companion-package.md`; it carries the package's tools and needs a token.
- **Hosted assistants call from the vendor's servers,** so many users share a few addresses: size per-address limits for that (`references/server.md`).
- **Inspector tools need a current runtime and a free callback port.** For a run against a development tunnel, start the app with its address set to the tunnel's secure origin: the token's audience is that exact address, and a tunnel that changes origin invalidates every token already issued.
- **A coding agent that reads the same tool metadata a hosted assistant reads is a cheap routing check** before review. That is evidence about the descriptions, never about the hosted assistant.
- **Directories are clients too:** a scored directory's scanner over sign-in, a catalog's connector check with a test token, a list's unauthenticated probe, a platform portal's scan. Their traffic shows in the per-call log.
- **Clients own refresh and disconnect.** The server stores no access or refresh token; a revoked grant can work until the token expires (a day by default), while a removed or demoted member is refused on the next call.

## Writing setup instructions

- One section per client, from that client's own current documentation, dated; commands copied from a run, not from memory.
- Sign-in first, a token second, the local package third.
- Say what each way stores and where, and that a token is a password.
- A client without a recorded happy path is described as untested, never as supported.

## How you can tell it worked

- Every client row in the distribution record has a date, a client version where shown, an environment and the tools called.
- Setup instructions exist per client, dated, and no untested client is described as supported.
- A command-line configuration in the docs holds a variable reference, never a value.
