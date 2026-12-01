# The companion public repository and the local package

Purpose: run the public repository that holds the product's issue tracker and the open-source local-process server wrapping the product's REST interface: README, package rules, one version everywhere, release procedure, CI.

Use it when: the owner chose a companion repository (`/pm:app-lifecycle` says when to propose it) and you build, release or update the package. Listings are in `references/directories-and-registries.md`. The release procedure, CI and what a product release owes are in `references/companion-package-release.md`.

## What it is

- **Two jobs:** the product's public issue tracker (no application source, outside pull requests not accepted) and an open-source **local-process (stdio) server wrapping the REST interface** with the hosted server's tools, under a permissive licence and a stated minimum runtime version.
- **Three ways to install:** the package manager, a desktop bundle attached to each release, and directly from the repository at a version tag.
- **Its own assistant instructions** hold the package's rules and release procedure and say nothing about the private application beyond its public interface.
- **Layout:** the REST client (reads, actions, pagination, any text the tools build); the server (tools, error mapping, the reply-size cap); tests with no network; the desktop manifest; the registry entry file; a bundle script; a maintainer file for directories; an ignore file for the bundle; line-ending attributes; CI and dependency updates.

## The README

- Leads with what the server does, then what the product is, then the ways in (sign in to the hosted server, the hosted server with a token, the local package).
- Says what the server cannot do, from the product's never-exposed list.
- A tool table per kind (reads, writes) matching the server's tools.
- **Issues and support in a section of their own:** issues are public, pull requests are not accepted, and nothing that grants access goes in an issue (a README once told users to post a room code, which lets anyone join; send such details through the support page).
- Badges for the directory card and CI; one-click install links untested until someone records a run (`references/client-setup.md`); a pinned welcome issue on how to report a bug.

## The package's rules

- **Same tool names, titles and annotations as the hosted server for shared tools.** Descriptions are written for what each server returns; never copy one across unchecked (a package whose read returns one text document with no ids must send the model to its own read for ids, not to a structured, paged result it does not have).
- **It starts and lists its tools with no token;** the token is read when a tool calls the interface. Directory checks start it with no real credentials, and so does the CI smoke step.
- **It starts through its installed entry point on every platform.** Package managers start an entry point through a link on some systems and a shim on others. An entry check comparing the module address with the argument never matches through a link (a first version did nothing on two systems while a one-system test passed); compare resolved real paths.
- **The token never appears in output.** Transport errors are reported generically (they can quote headers); server error text has the token cut and is capped (about 500 characters); a base address carrying a user name or password is refused before any request and never echoed (its origin is, in the error for a response that is not the product's interface). Tests pin each.
- **Bounded replies:** one reply under a size cap (the protocol library refuses about ten megabytes), each interface response read to at most a few megabytes; a too-large reply tells the agent to ask for a smaller page.
- **Writes are never retried by the package;** the caller's request id is the retry key.
- **Validate ids before they reach an address** (for example identifiers in the format the interface uses).
- **A write's reply must carry what it names:** an empty object must not count as a created room or survey.
- **Its user agent is `<package>/<version>`,** so the product's per-call log counts it.
- Documentation keeps the token out of shell history (prompt for it silently); a base-address override for a self-hosted install accepts secure addresses, and insecure ones only for loopback.

## One version everywhere

The version lives in the package manifest, its lock file (top level and the root package entry), the desktop manifest, the registry entry (its own version, the package's version, and the bundle's address) and the README's tag pin. **The bundle script refuses to pack until all agree,** packs with a pinned bundle tool at an exact version, and writes the bundle's SHA-256 into the registry entry. **A verify-release script** downloads the release asset and compares its hash with the entry, then checks the package manager shows the version with the right registry-name field. Each of these drifted or nearly did on a release day before the script existed.

## How you can tell it worked

- The bundle script refuses to pack on a version mismatch, and verify-release compares the asset hash and the registry-name field.
- The published package, installed in a clean container on another system, lists the expected tools with an empty token.
- No release was tagged before its independent review round was clean.
