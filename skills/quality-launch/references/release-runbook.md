# Any release as one logged checklist

Purpose: run a release that is more than one deploy (a package, an extension, installers, a listing, a client and the back end it talks to) as one ordered list with evidence at every step. The single-deploy promotion in `references/release-readiness.md` is one instance of this shape.

Use it when: you release to any distribution channel, ship a client and its back end together, release more than one artifact, or write an operator script. The client and after-publication steps are in `references/release-channels.md`. Documents, bookkeeping and the back-end-first rule are in `references/release-docs-and-backend.md`.

## One list, run with a log

- **One ordered list in one place.** Each step names its command, what counts as a pass and the evidence it leaves (a version id, an exit code, a report path). Reasons live elsewhere and are followed when a step surprises you, not instead of the step. A procedure spread over several files gets run from memory, and a file that silently stops loading removes a required step without anyone noticing.
- **Run it with a log.** Copy the step numbers into a "Release run: <version>" section of the release plan (or the backlog when there is no plan) and tick each with its evidence. `scripts/release_log.py` creates the section and checks it (`references/scripts.md`).
- **A skipped step is written down as skipped, with the reason.** Close the log with the versions, the version ids, the evidence paths and every skip.
- **When a step proves wrong or missing, fix the list in the same pass.**
- **If a script exists for a step, use the script.** A script encodes the procedure; a hand-rolled step is subtly wrong (a package that will not load, a test build pointed at a staging back end attached to a public release). A guard that makes the wrong artifact unbuildable is the backstop, not the rule.
- **A script the release calls refuses what it does not read.** Each command accepts only its own options and refuses the rest before doing anything. A dry run is a command of its own, never a flag a command might ignore. A configuration that names no target is refused, never defaulted to production. A refusal names the bare flag and never echoes its value (a pasted connection string would print its password). A status command reads a not-ready answer rather than failing on it, because not ready is when it is needed.
- **Who decides.** The owner decides that a release happens, explicitly; an authorization is spent by the release it authorizes. The owner also decides any version beyond a patch. Everything else in the list is procedure and runs without asking. Never infer a go from "ok", a thumbs-up or silence; ask, even for "it is only the website".
- **The version is a patch unless the owner said otherwise.** The test for a minor is whether users gain something they could not do before, not how large the change looks. Spending a minor on a refinement makes the next real one say less.
- **Scripts come on the second manual release.** On the first, record commands and evidence in the release document; on the second, script them and route the command from the entry file. Run the script only after a clear go for that one release.

## A. The candidate is finished

1. **Trees clean and pushed, read rather than assumed.** Read the status and the list of untracked files before staging; never stage everything blind. Anything machine-specific or assistant-local that is not ignored goes into the ignore file in the same change; in a public repository a stray file is published, not just recorded. Compare a generated or vendored copy with its source by hash, never by eye.
2. **Live checks at the candidate version**, against the real model or the real tool the product drives. They cost money, so they sit outside the gate (`references/test-harness.md`).
   - Name the cheap models up front: a cost guard that refuses an unnamed model turns every capability into "not exercised", which is the guard working, not the product failing.
   - The pass is the exit code plus a person's reading. Explain every unhandled entry and read every render report the check writes. "The model did not do the thing" is a re-run of that scenario, never a pass.
   - A finding triaged as pre-existing is accepted inside the check's own table, marked as an accepted gap with its backlog entry, so it stays visible and stops failing runs. Accept only the product's own limit, and only where the scenario still runs the assertions after it. Anything not accepted blocks the release, a known false failure included: a check that is itself wrong is fixed and rerun first.
   - When the version of the tool the product drives changed since the last release, run the full live suite, not the partial one.
3. **The full-range independent review**, in every repository the release touches, with ranges computed from version history off the last release (`references/independent-review.md`). A round that ran out of turns and reported nothing is a failed round, not a clean one; give the reviewer a cap that fits the subject.
   - Before hardening anything a round calls a security boundary, write one sentence: if this is wrong, who can do what, and what is the damage. When the actor is the user themselves (their own account, device or data) it is a scoping or presentation rule, not a boundary: build the cheapest thing that is right in the steady state.
   - A rule that partly applies itself (an idle timer, a heuristic, a derived timestamp) cannot be a boundary, because access changes with nobody acting.
   - Repeated findings in one mechanism are evidence about the requirement, not the code. Compare where the complexity lands against what it prevents: machinery in the path that decides whether the core action runs costs more than a cosmetic outcome is worth.
4. **Pins, by kind.** A version pin that is only a comparison point ("an update is available") takes the version the live checks ran against. A pin that selects what an installer downloads is a change of its own with its own installer tests, never a release-day bump. Record both in the log.

## How you can tell it worked

- A "Release run" log exists with every step ticked with evidence or marked skipped with a reason, and `scripts/release_log.py check` exits 0.
- No script ran without the owner's explicit go for that release, and none accepted an option it does not read.
- The back end serving production carries any behavior the client needs, proven before the client was published.
- Every backlog entry the release resolved is struck through with its version, and no entry's trigger is left firing.
