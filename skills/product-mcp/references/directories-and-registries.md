# Directories, registries and catalogs

Purpose: what each kind of listing takes, scores or refuses, and how to keep listings current. Directories change their rules without notice: reread each one's own page before submitting, record the date, and correct this file when it disagrees.

Use it when: you choose where to list the server, prepare a submission, answer a scan score, or update listings after a tool change. Packaging is in `references/companion-package.md`; platform review portals are in `references/platform-review.md` and the assistant-platform files. Server-building listings, connector directories, catalogs, curated lists and the update order are in `references/directories-server-building-and-lists.md`.

## Before the first listing

- **Production serves what the listing describes.** After a promotion the order is the package, then its registry entry, then the directories, each describing what the previous one already serves. A package README announces sign-in only once sign-in is live in production.
- **One account for everything:** the owner's. The registry namespace and the right to edit a listing later come from it. Check which account a command line is signed in as before any publish.
- **The repository's README and description are what directories read:** lead with what the server does, not with "issue tracker".
- **The member endpoint answers a probe:** an unauthenticated request gets 401 with the resource-metadata challenge, and the discovery documents answer 200. A list's bot classifies authentication from exactly that. An anonymous surface answers discovery without a challenge and refuses tool calls instead.
- **A reviewer account that is not a real one:** a separate test organization with sample data on a plan that lets every tool succeed (on a free plan a create can fail on a plan limit while sample data holds the allowance). A directory's connector check gets a token from that organization, never a real one.
- **A public docs page for the server,** linking the listings (some directories ask for a docs address; one verification looks for a backlink). Pin its links with a test.
- **Assets:** a square icon (a container catalog asks for 512 by 512; a custom icon added points to one score), a privacy policy, terms, a support page that reaches a person (`/pm:legal-privacy`).

## The kinds of listing

| Kind | Lists | Takes | Typical time |
|---|---|---|---|
| Official registry | Hosted endpoint, a package, a desktop bundle | An entry file in the companion repository and a publisher tool | Minutes |
| Scored directory | The hosted endpoint, scanned over sign-in | Argument descriptions, output schemas, listing fields, an icon | Same day |
| Server-building directory (server listing) | The package, built and started in a sandbox | A build configuration, a maintainer file, a published release | Same day |
| Server-building directory (connector listing) | The hosted endpoint | A test-profile token from a test organization | Same day |
| Assistant connector directory | The hosted endpoint | Sign-in, a title and hints on every tool, a reviewer account | Weeks, sometimes no answer |
| Assistant plugin directory | A package naming a hosted endpoint | Identity verification, a ZIP with review materials, a clean tool scan | Weeks to a first decision |
| Container catalog | The hosted endpoint, bearer header | A definition file by pull request; test credentials through its own form | Weeks, sometimes no review |
| Curated lists | The package, or the endpoint | A passing listing in a server-building directory and its score badge; the right auth marker | Days to merge; some lists are dormant |
| Forms and indexes | Either | A repository address and configuration | Same day to no response |

## Official registry

- **The entry file** lives in the companion repository, against the schema it names. Name, description and version are required; description and title are at most about 100 characters; the name is namespaced by the publisher's account.
- **It can list three ways in to the same server:** the hosted address (streamable HTTP, with an authorization header marked required only while sign-in is not live), a package (registry type, the package's version, stdio transport, environment variables with a secret flag) and a desktop bundle (the release asset's address and its SHA-256).
- **The package's own metadata must carry a field equal to the entry's name, and the registry refuses the entry until the package manager shows the version.** A package manager may answer a publish as accepted and process it for seconds to minutes, so the release script checks for the version and that field, and stops until both exist.
- **Publish by logging in through the publisher tool,** which prints a code the owner enters in a browser after checking the authorization page shows the owner's account, so no token passes through the agent's shell. Run it with any token environment variable unset: when set, the tool signs in with it and prints no code. Another account is refused at publish.
- **Versions are immutable;** a change is a new version, and a version superseded before the registry step simply never appears there.
- Downstream registries said to ingest the official one are unverified; do not promise appearance.

## Scored directory

- An external-address listing of the hosted endpoint, scanned over sign-in: the owner signs in to the directory, then through the product's own sign-in so the scanner can connect.
- **It scores the server.** One server went from the mid-forties, to the low seventies with listing fields filled, to about ninety once every argument had a description and every tool an output schema (each had scored zero of ten), to the high nineties with a custom icon.
- **Rescan after every tool change.** A verified badge may need a release, a high score, a homepage, a domain record, a backlink and a paid plan.

## How you can tell it worked

- Every listing has a row with state, date and how it is updated, and the date of the directory page reread.
- A clean-container build reproduced the server-building directory's generated build before its first run.
- After a tool change, the package, entry and listings were updated in order and rescanned.
