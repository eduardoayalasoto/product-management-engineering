# Distribution, review and clients

Purpose: how to get the server listed, reviewed and used, without relearning the same lessons.
Use it when: you list the server, answer a review, release a companion package, or write setup instructions.

## Before the first listing

- **Production serves what the listing describes.** After a promotion the order is the package, then its registry entry, then the directories, each describing what the previous one already serves.
- **One account for everything:** the owner's. The registry namespace and the right to edit a listing later come from it.
- **The repository's README and description are what directories read.** Lead with what the server does, not with the product category.
- **The member endpoint answers a probe:** an unauthenticated request gets 401 with the resource-metadata challenge and discovery answers 200; some directory bots classify authentication from exactly that.
- **A reviewer account that is not a real one:** a separate test organization with sample data on a plan that lets every tool succeed (on a free plan a reviewer's create can fail on a plan limit).
- **A public docs page for the server,** linking the listings; some directories ask for a docs address and look for a backlink. Pin its links with a test.
- **Assets:** a square icon (one directory asks 512 by 512; a custom icon added points to one score), a privacy policy, terms, a support page that reaches a person (`/pm:legal-privacy`).

## Kinds of listing

- **An official registry entry** in the companion repository: name, description and version required; description and title short (about 100 characters); it can list the hosted address, an installable package and a desktop bundle. The package's metadata must carry the same name as the entry, and the registry refuses the entry until the package manager shows the version. Versions are immutable; a change is a new version.
- **A scored directory** scans the hosted endpoint over sign-in and scores descriptions, argument descriptions, output schemas and icons. Rescan after every tool change. Verified badges need a score threshold, a homepage, a domain record, a backlink and sometimes a paid plan.
- **A directory with a server listing and a connector listing:** the first builds the package and starts it in a sandbox (read the generated build before the first run; it is a guess; it builds from its own possibly stale copy, so sync it), and scores only a published release; the connector's health check needs a token from a separate test organization. Its review flags read-only servers.
- **A platform directory with a review portal** (for chat assistants): `references/platform-review.md`.

## The companion public repository and package

- **Two jobs:** the product's public issue tracker (no application source, no outside pull requests) and an open-source local-process server that wraps the product's REST API with the hosted server's tools, under a permissive licence, installable by package manager, as a desktop bundle on each release, and directly from the repository at a tag.
- **README** leads with what the server does, then what the product is, then the ways in. Issues and support get a section of their own: issues are public, pull requests are not accepted, and nothing that grants access goes in an issue.
- **Package rules:**
  - Same tool names, titles and annotations as the hosted server for shared tools; descriptions are written for what each server returns, never copied unchecked.
  - It starts and lists its tools with no token; the token is read when a tool calls the API.
  - It starts through its installed entry point on every platform (an entry check that compares the module address to the argument fails behind a link or shim).
  - The token never appears in output: transport errors are generic, server error text has the token cut and is capped, an address carrying credentials is refused.
  - Bounded replies (under a size cap; each API response read to at most a few megabytes; a too-large reply tells the agent to ask for a smaller page).
  - Writes are never retried by the package; the caller's request id is the retry key.
  - Ids are validated before reaching an address; a write's reply must carry what it names (an empty object is not success).
  - Its user agent is `<package>/<version>` so the per-call log counts it.
- **One version everywhere** (package, bundle manifest, registry entry, tag), one release procedure, continuous checks on supported runtime versions with a smoke step that pipes the handshake and tool listing into the server with an empty token, and line endings forced to one form so a pack does not depend on the machine.
- **The package follows production's API, never the reverse,** so it is updated after a promotion. A product release that changes the tool surface, descriptions and output schemas included, owes updates to the package, then the registry entry, then the listings, in that order. The package cannot follow sign-in: it keeps needing a token.

## Clients

**A client works only once a happy path with it is recorded:** date, client and version, who ran it, which environment, which tools were called. Route tests, a directory's scan and another product's record are not that record.

- **Hosted sign-in clients:** note where the provider's authorization server lives (a provider address on the product's own domain worked; a shared development domain is a reported risk not yet tried with every client).
- **Chat assistants as custom connectors** register by a stable client metadata address; the owner signs in once and read-only calls render. Before approval a plugin runs only as a local install, so test and record the review video through a custom connector pointed at production.
- **Command-line and desktop clients with a token:** the configuration holds only the variable's name, never the value (tell users to keep the file out of shared project configuration and source control). A bridge that proxies a remote server is a third party and receives the token; say so where you document it.
- **Hosted assistants call from the vendor's servers,** so many users share a few addresses: size per-address limits for that.
- **Editor install links** are built from the server name and endpoint in the editor's own link format; recheck them each time.
- **Inspector tools** need a current runtime and a free callback port; a tunnel that changes origin invalidates every token already issued, because the audience is the exact address.
- **Directories are clients too:** their traffic shows in the per-call log.
- **Clients own refresh and disconnect.** The server stores no access or refresh token; a revoked grant can work until the token expires (a day by default), while a removed or demoted member is refused on the next call.
- **Write setup instructions per client** from the recorded happy path, dated.

## How you can tell it worked

- Every listing and client in the distribution record has a date, a version and what was called.
- After a tool-surface change, the package, registry entry and listings were updated in order and rescanned.
- No listing or README announces a capability (sign-in, tools) that production does not yet serve.
