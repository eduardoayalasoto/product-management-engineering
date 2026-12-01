# Assistant platform listing: the package

Purpose: what goes in the package an assistant platform's portal reads, field by field in kind, how to declare sign-in, the skill inside, and how to pin the archive to the folder. The rules below are what such portals state and what submissions met; the platform's own current pages override them.

Use it when: you build or change a plugin package for an assistant platform's directory. The server side is in `references/assistant-platform-server-and-oauth.md`; data rules in `references/assistant-platform-data.md`; the portal in `references/assistant-platform-review.md`. `scripts/check_listing_package.py` checks the mechanical rules (`references/scripts.md`). Server configuration, the skill and pinning are in `references/assistant-platform-server-config.md`.

## Two ways in

| | Custom connector | Directory plugin |
|---|---|---|
| How a user gets it | Adds the server's address in the assistant (workspace policy permitting) | Finds it in the directory by link or by name |
| What you ship | A remote MCP server | The server and an archive: manifest, server configuration, at least one skill, assets, review materials |
| Sign-in | Whatever the server's discovery offers | Declared in the package: none, sign-in, or mixed |
| Review | None | Automated scans, then people, then daily rescans while listed |

Connect it as a custom connector against production first: it is most of the way there, and the review video is recorded that way. Before approval the plugin runs only as a local install in the desktop app or a coding agent, never on the web.

## Decide these first, and record them in the decision log

| Decision | Default | Why before the first upload |
|---|---|---|
| Who signs in | Sign-in on the server the product already has, if it has accounts | The portal reads authentication from each upload, and an existing connection can lock it |
| Which endpoint | One per plugin, on a host you will keep | Only one server can be connected per plugin and the origin can never change: a new origin is a new plugin |
| Which tools | The everyday actions, minus anything that takes or returns a secret | Restricted data rules and the review reads the server's own tool list |
| Who publishes | The legal entity the privacy policy and terms name, verified on the platform | The directory shows the verified identity chosen when the draft is created, whatever the archive says |
| Which project | One with global data residency | Regional-residency projects may be unable to submit plugins with servers |
| Where available | Everywhere (omit the allowlist) | An allowlist applies at publication |

## Layout

```
<package>/
  plugin manifest        identity, listing, review, publication
  server configuration   the one remote server and how it signs in
  skills/<name>/SKILL    at least one skill
  assets/                icon and logo
```

- **The archive is the folder's contents, not the folder;** the manifest sits at its root. A byte-for-byte match with the folder is what a test can hold.
- **One connected server per plugin,** streamable HTTP, on the production secure address.
- **Keep one manifest format.** When a root manifest carries platform-specific settings, the platform ignores the settings in an older fallback manifest; they are not merged.
- **What cannot be submitted:** app references or lifecycle hooks. Adding a server to an existing skills-only plugin is not supported, so a plugin that will have a server has it from the first upload.

## Manifest fields (stricter reading where pages disagree)

| Field | Rule |
|---|---|
| name | Lowercase letters, digits and single hyphens, at most 64; the stable id and the prefix of every skill's name. A different name on update is refused |
| description | Required; keep within 1,024 characters |
| version | Semantic version; raise on every upload (a new plugin may be labelled 1.0.0 whatever the manifest says) |
| author name | The legal publishing entity; the directory shows the verified identity, and a mismatch was a rejection reason |
| display name | At most 30, one line; no "MCP", "server" or "plugin" appended |
| short description | At most 30 (the subtitle); long description at most 4,000 with no pricing, trials, discounts or promotions |
| developer name | At most 80; replaced by the verified identity at draft creation |
| category | One from the platform's list; omitted means other |
| capabilities | At most 20 strings, such as read and write |
| website, support, privacy, terms addresses | All four required for server review; secure, no credentials, each answering success, each naming the same publisher |
| default prompts | At most 3, each at most 128 characters, unique, no mentions; they replace screenshots |
| brand color | At least 2:1 contrast against white (dark variant against the dark surface) |
| icon and logo | Files in the package; PNG, JPEG, WebP or SVG; at most 5 MiB; icons square and at least 48 px; rasters at most 4,096 px |
| screenshots | Only when the scan reports a UI output template; exact width and bounded height; otherwise none |
| review test cases | **Exactly 5 positive** (description, prompt, tools triggered as comma-separated names, expected behavior; optional attachments) and **exactly 3 negative** (description, prompt: requests where the plugin should not act, with the expected refusal or safe fallback). A draft whose cases lived only in docs was refused |
| demo recording address | Required for server review; opens without an account; shows the main use cases and tools across supported platforms |
| commerce | Declare whether it sells; physical goods only, without freemium upsells |
| release notes | What this version changed; required at final submission |
| countries | Uppercase codes; omitted preserves targeting; empty list removes restrictions |

**Never in the archive:** test credentials, reviewer instructions (the archive is rejected with either), or any secret. Reviewer credentials go in the portal's review details. Imported cases and the video link are read-only in the portal and reapplied at submission, so changing one means a new archive; omitting cases keeps the saved ones, an empty object clears them.

## How you can tell it worked

- The checker passes on the folder and its archive, and a product test holds them byte-for-byte equal.
- The declared authentication was read back in the portal before connecting.
- Five positive and three negative cases are in the manifest and equal the routing evals' file.
