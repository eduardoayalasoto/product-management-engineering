# Releasing the companion package

Purpose: the release procedure, CI and repository health, and what a product release owes the package.

Use it when: you release the local package, set up its CI, or a product release changes the tool surface. What the package is and its rules are in `references/companion-package.md`.

## The release procedure

1. **Set the new version** in every file above.
2. **Independent review of everything since the package's last release** (the tag of its latest release, never one that came with a history begun elsewhere; the whole history before its first), plus the working tree, from a fresh session with no checklist, repeated until no introduced finding above Low and no High or Critical of any age is open (`/pm:quality-launch`). **Before the tag, not after:** a release is public, and a wording defect found minutes after a release forced a second version.
3. **Run the bundle script,** then record and push: the registry entry now carries the new hash.
4. **Publish the package.** With two-factor authentication the owner confirms in a browser with a security key, so this step is the owner's. It precedes the registry, which checks the published manifest.
5. **Tag the reviewed version, push the tag, then release from it** with the bundle attached. Use the full identifier, not a short one, for the target. A release is public, so run it once the owner has approved releases in that repository explicitly; without that approval a permission check refuses it. With automatic directory release on, the release also starts a directory build.
6. **Run verify-release,** then **start the published version the way a user does, on a different operating system from your own:** pipe the handshake, the initialized notification and the tool-listing request into the installed command in a clean container and count the tools in the reply. A run on your own system proves nothing about the entry point.
7. **Log in to the registry and publish;** the owner enters the login code, so this step is the owner's too.
8. **Then the directories** (`references/directories-and-registries.md`).

## CI and repository health

- **CI on the supported runtime versions:** clean install, tests, and a smoke step piping the handshake and tool listing into the server with an empty token, checking the output for the server's name and a tool, **and checking the exit status** (an `|| true` once let a crash pass whenever the expected strings had printed).
- **Line endings are forced to one form** in every checkout: a version packed with automatic conversion shipped the wrong endings in both the package and the bundle. A pack must not depend on the machine.
- Dependency updates, code scanning and vulnerability alerts on; the bundle ignore file keeps tests, scripts, the registry entry, instructions and the maintainer file out; the manifest's file list limits the package to source, README and licence.

## After a product release

**The package follows production's interface, never the reverse,** so it is updated after a promotion. A release touching the tool surface owes, in order: the same tools in the package source, its README table and examples and the desktop manifest's tool list; a new version through the procedure; then the directories.

**A change to hosted tool descriptions or output schemas is a surface change.** A trigger list naming only tools added, removed or returning something different let a release that gave every tool an output schema pass without a package release; the package kept declaring none, and the surface a directory scored was no longer the one the package offered.

**What the package cannot follow is sign-in.** The interface stays token-only, so the package keeps needing a token. When the hosted server gains sign-in, change the README and the registry entry (the remote header becomes optional).

## How you can tell it worked

- The published package, installed in a clean container on another system, lists the expected tools with an empty token.
- No release was tagged before its independent review round was clean.
- A tool-surface change reached the package, then the registry entry, then the directories, in that order.
