# Directories: server-building listings, connector directories, catalogs and lists

Purpose: the rules for the listings that build or probe your server, connector directories, container catalogs, curated lists and indexes, and the order of updates after a tool change.

Use it when: you list in one of these or update listings after a tool change. The kinds table, the official registry and the scored directory are in `references/directories-and-registries.md`.

## Server-building directory

- **Two listings:** the server (built from the repository) and the connector (the hosted endpoint, keyed by the registry name).
- **The server listing builds the package and starts it in a sandbox,** and its checks need only that it starts and answers introspection. So the package must start and list its tools with no credentials; a token is needed only when a tool is called.
- **The generated build is a guess; read it before the first build.** A guessed install command for the wrong package manager, and a start command missing the CLI's server subcommand (a multi-command CLI started without it just exits, so the directory found no tools and scored none) are real failures. Reproduce the build before trusting it: in a clean container, clone, run the build steps, run the command, and pipe the handshake, the initialized notification and the tool-listing request into it.
- **It builds from its own copy of the repository, which can be stale.** An empty "pinned commit" means the latest commit it knows, not your head; use the sync action.
- **A passing build test is not a release.** Tools and coherence are scored only for a published release made by its build-and-release action; scores arrive minutes after. Automatic release on each repository release is available.
- The connector check uses a test profile holding a token from a test organization. It scores each tool definition, lowest first on usage guidance, and flags "only read operations". A maintenance score rises with CI on several runtime versions, dependency updates, code scanning, vulnerability alerts, a pinned welcome issue, a recognized licence and semver releases (not prereleases).
- **Driving its admin pages** needs the owner's sign-in: use a browser the owner signed in to and attach to it by its debugging port. Its build fields may be code editors: select all, delete, and insert text rather than typing, then read the hidden field values back before releasing.

## Assistant connector directory

Requirements to expect: a remote HTTPS server; sign-in; a title and a read-only or destructive hint on every tool; every tool called once as a custom connector before the portal's confirmation; a docs address, privacy policy, support contact that someone reads, an icon; a fully populated reviewer account with step-by-step instructions; a name, one-liner, description, categories, use cases, prerequisites and a permanent slug. The portal flags tools without titles before accepting. Until it is live its page shows no numbers. If reviewers object to hints, the fallback is to mark the creates destructive (`references/tools.md`).

## Container catalog, curated lists and indexes

- **Container catalog:** a pull request adding a definition, readme and tool list; a remote entry names the transport, address and an authorization header fed by secrets, a square icon and formatter-clean files. Test credentials go through its own form, never the pull request. Reviews can be slow; an entry written before sign-in existed describes only the bearer header, so update it.
- **Curated lists:** a list for installable servers wants the package, a passing listing in a server-building directory and its score badge: do that first, then the pull request (one opened early met a bot asking for a score). A sister list for remote servers marks each entry none, key or sign-in, and a bot probes the endpoint; a 401 reads as sign-in. Lists want what the server does, not why to buy it: one neutral sentence. Check the last merge date; hundreds of open requests and no merges means no answer.
- **Indexes with issue forms** can draft and merge their own request the same day; read the metadata they generate (a bearer token for a sign-in server is a typical error). **Bots add servers unasked** from lists; claim the entry.
- **By form:** repository address plus configuration. Some marketplaces are inactive or have no verified submission path.

## After a tool change

A description or schema change is a surface change. After promotion, in order:

1. The package and its registry entry (`references/companion-package.md`).
2. Scored directory: rescan. Server-building directory: update the server's and the connector's descriptions after the owner approves the new text, bump the pinned package version if the build installs it, and confirm a new release exists. Assistant plugin directory after publication: the deploy is enough because it scans daily and keeps a changed tool's old definition live until the change passes (`references/assistant-platform-after-publication.md`).
3. The product's public docs page, the API contract, and the privacy page if a returned field changed.
4. The distribution record and the owner's tracker.

## How you can tell it worked

- A clean-container build reproduced the generated build before its first run.
- A curated-list request was opened only after the prerequisite listing passed.
- After a tool change, the package, entry and listings were updated in order and rescanned.
