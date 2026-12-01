# Releasing a client through a distribution channel

Purpose: the steps that apply when the release goes to a registry, store, directory or installer channel rather than a server you control: leak checks, release scripts, artifacts, availability, installations in the field, issues, contributors and the branch a channel serves.

Use it when: you publish a package, an extension, installers or a listing, or a plugin source that installs read from. The ordered log is in `references/release-runbook.md`; the back-end-first rule is in `references/release-docs-and-backend.md`.

## D. The client release

- **A leak check on the outgoing range**, when a public repository must not carry something (a private sibling's name, commercial plans, a surface not yet announced). Run it on a ref or on the staged set, never on a bare diff, which cannot see an untracked file. The pattern is a backstop; read what you are about to push, because the rule is not a word list. A new untracked fixture naming something private has passed a pre-staging check and sat in public history until the next check caught it.
- **Run the suites hosted CI does not run before the release script, not inside it.** A broken harness found before costs a harness fix; found mid-release it costs a half-run release (`references/test-harness-layout.md`).
- **The release script** runs the gate (integration and live suites included), packages, records the change, pushes, **waits for the hosted checks on the pushed version before tagging**, tags, and attaches the artifact this run just produced, never a leftover.
- **A release with several artifacts is finished only when every one is attached.** Read the release's asset list; a dispatched build that "read like the job was done" is not evidence.
- **Build release artifacts from the tag**, so they are exactly the released code, and test the branch-built artifacts before tagging; the tag build is not a substitute for testing. A build matrix whose release step needs every leg attaches all or nothing, so a download page never offers two versions at once.
- **Publishing is not availability.** A channel may scan a new version before listing it, and a listing may take minutes to show it; its "last updated" field may not move meanwhile. Poll for the version, never infer from a timestamp, and check that the query does not exclude a version still validating. Never announce a listing as live; say when it should appear and describe it as live only once it serves the version.
- **A leak check, a generated listing and authorship** are one pass: generated listings go through the generator; a contributor's commits keep their authorship through the release.

## E. After the channel serves it

- **Deferred deletions only once the channel serves the new version.** A published listing can load images by absolute address from the repository's main line, so deleting or renaming one breaks the live page after the release with nothing local to notice. A test fails on a dangling image reference in every listing source.
- **When the product updates installations already in the field, getting the release onto them is part of the release, verified by reading the installation, never the rollout tool's summary.** "Scheduled" is not "done". Search the installed bundle for a string the release deleted: its absence proves the new code is installed, which a version file does not.
- **A machine set up by hand is not evidence about the image you ship.** When a release adds something the shipped image or installer must contain, the release changes the image; development machines where it was installed by hand pass every test.
- **Issues: sweep every open one**, not only those the changelog names, and read each thread before crediting a fix to it.
  - For each issue the release fixed: a signed comment saying what shipped and in which version, a label asking the reporter to confirm, and the issue left open for the reporter to close.
  - An issue is done only once the fix is installable from the channel the reporter uses; a confirmation label that starts an auto-close clock while the channel still serves the previous version can close an issue nobody could verify.
  - Never use a closing keyword in the change itself, which closes the issue on merge.
- **A public comment describes nothing unreleased in the present tense.** Committed is not done: say "will be in <version>".
- **A reopened issue means the fix addressed a different cause.** Confirm a diagnosis against the reporter's configuration, not against a reproduction you built.
- **A contributor stays visible as a contributor.** Merge so their change survives with their identity; adjust with changes on top; if history must be collapsed, carry a co-author line with their address; never re-implement a contribution as your own, however much you rewrite. When merging a contributor branch, read the diff and never take one side wholesale on shared documents.
- **Close the log.**

## The branch a channel serves is production

When a plugin or skill source names a folder without a ref, installs read the head of the default served branch. Pushing there is a release regardless of tags. Keep next-release work on another branch, and move the served branch to the reviewed version only at the go, with the tag naming its head.

## How you can tell it worked

- The asset list of the release shows every artifact, each built from the tag.
- A search of an installed copy shows a string the release removed is gone.
- No listing, comment or announcement describes an unreleased change as shipped.
- The served branch of any channel moved only at an explicit go, and the leak check ran on the outgoing ref.
