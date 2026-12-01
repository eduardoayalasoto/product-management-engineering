# Assistant platform listing: server configuration, the skill and pinning

Purpose: how to declare sign-in in the package, write the skill that routes requests, and pin the archive to the folder.

Use it when: you write the package's server configuration or its skill, or an upload was read with the wrong authentication. The manifest fields are in `references/assistant-platform-package.md`.

## Server configuration: declare sign-in before the first upload

**Declare the authentication for the server before the first upload, even when it is "none".** The portal reads authentication from the uploaded version and has no editor for it. A product whose anonymous server shared a domain with a protected one uploaded with no declaration; the portal followed the domain's root protected-resource document, read the plugin as sign-in and asked for a reviewer account, and completing the sign-in locked the draft to sign-in. A new version declaring "none" did not unlock it; only a new plugin did.

| Type | Means | Portal |
|---|---|---|
| none | No sign-in | Supported; never declare a protected server as none |
| sign-in | Every call signs in | Supported |
| mixed | Some tools anonymous, some signed in (not sign-in plus a fixed key) | Supported |
| fixed key | A credential in a header | Schema accepts it; the portal has no flow and no token field, so it cannot connect |

For sign-in and mixed, choose how the assistant registers: by client metadata document (nothing else in the package), by dynamic registration (nothing else), or a provided client (a client id in the package, the secret typed into the portal, never in the manifest). Optional overrides apply only when discovery supplies nothing (absolute addresses, no credentials or fragments). Field names are case-sensitive. **Server headers stay empty:** public submission rejects non-empty ones.

## The skill inside the package

A public submission needs at least one valid skill, whatever server it connects. It also routes requests to tools: the model reads skill metadata first. In one product's routing evals five of eight cases passed because prompts that did not name the product were answered as text; naming the product in every positive case made it eight of eight, and a skill whose description says when to use it and whose body names every tool and the order to call them fixed the routing. **Write the skill for the user who never names the product.**

- Each skill is a folder directly under skills, not starting with a dot; frontmatter with name and description (at most 1,024); unique names; the combined plugin and skill name within 64; a non-empty body. Safety scans of skills can take up to two hours.

## Pinning the archive to the folder

The portal reads only the archive. Build it from the folder's contents with a script, and keep a test in the product's suite that fails when archive and folder differ by a file or a byte. Two more pins: the review cases equal the routing evals' cases, read from one file; and the tools the skill names equal the server's tool list, so a renamed or removed tool fails a test, not a review.

## How you can tell it worked

- The declared authentication was read back in the portal before connecting.
- The skill names exactly the served tools, by test, and positive cases name no product the user would not name.
- A product test holds the archive byte-for-byte equal to the folder.
