# Independent review

Purpose: a reviewer who never saw the work reads a change for what would block or break it, repeated after each fix until a round is clean. It applies to anything that ships: code, a data model, a document set, a configuration.

Use it when: before any release or deploy-like step, after each fix to something a round found, and whenever a deliverable is about to leave the team.

## Who reviews

The author never clears their own work. The reviewer is a fresh person or a fresh assistant session that was not part of the build: not a continuation, copy or helper of it, and not briefed with the author's beliefs. Where tooling allows, give the reviewer read-only access, no side-effecting integrations, no memory of earlier sessions, and high effort. Name anything you could not switch off. A reviewer from a different background finds different things; if only the author's own kind is available, a fresh one still beats no review. A repository or project may rank its preferred reviewers, but it cannot rule out the review itself.

## When

- Before every release, however small the change and however green the checks.
- Before every push or publication that reaches users.
- After fixing anything a round found: a fix is unreviewed work, and fixes produce the worst defects. Never report readiness from a round you fixed anything after.
- Per completed phase (a set of related stages ending in something the owner can try), not per tiny stage; a stage round can be advisory and clears nothing.
- Run the full applicable checks before reviewing a finished change; rerun them if a fix followed the last run.

## The subject: computed, not described

Compute the subject mechanically from the version history or file list, not from a prose summary, which can leave a new file or unapplied change unreviewed.

- Round 1 of a release covers everything unreleased: last release to now, plus anything uncommitted or unsaved.
- Before a first release it covers the whole history, including the first change.
- Later rounds cover only what changed since the previous round; give the rest of the range as context to read for interactions.
- Never narrow a range by hand to make it fit. If it is too big, split it: by consecutive stages, or by surface (public, data and permissions, member screens), each round reading its area in full.
- Exclude generated prose and working notes from the subject; give them as context. Keep the coordinator's suspicions and triage notes out until the series closes, because they steer a fresh reviewer.
- Keep the subject still for the length of the round. To review while the next phase proceeds, review a frozen snapshot in a separate copy. Saving means "reviewed from here"; publishing means "this round is closed".

## Running a round

Write a brief of exactly five parts:

1. What the product is in two sentences, which binding specifications exist, and how its pieces fit (trust boundaries, ownership, where writes go).
2. The subject, with the earlier range as context.
3. The usage model: who uses which surface, how many, at what moment; what stays serious however exotic the trigger (another customer's data, private data on a public surface, lost or duplicated writes, anonymous access to a member capability); what does not block.
4. The question: what would block or break this release? Label each finding INTRODUCED or PRE-EXISTING and require the literal triggering sequence and who performs it.
5. A numbered output: claim, evidence location, what to change; terse, ranked, no praise.

Do not include earlier findings, suspected areas, your argument for the design or a request for approval; a reviewer asked whether it approves will say yes.

Check what the reviewer read before accepting a round. A short clean round is a failed round: a genuinely empty round argues its way there over paragraphs and says what it read and why it holds. A reviewer that could not open the material has reviewed nothing, however long the answer. A round that ran out of time and reported nothing failed. If no qualified reviewer can run, stop the release.

## Triage (the part that goes wrong)

Findings and their severity labels are claims, not results. Verify each against the real material, including the INTRODUCED label and cited locations.

- **Question zero:** say in one sentence what actually goes wrong for the person. If it does not sound bad read aloud, there is nothing to fix.
- **Frequency:** weigh how often the trigger happens. A trigger needing two uncommon conditions at once is Low unless it crosses a line. Rare preconditions: two people acting on the same work at the same instant; a system failure at the moment of an act; two acts in the same second; someone deleting what running work depends on; state only an unreleased version could have written; an unsupported device.
- **Lines that make a rare trigger serious:** another customer's data, private data on a public surface, lost work, irreversible external action that was not approved, anonymous access to a member capability.
- **Three questions for every finding:** What exact sequence produces it? Does the system permit that sequence? Who does it and why? If it needs someone already holding the owner's session, they had the screen.
- **Rank by cost to this product:** who sees it, how many, at what moment.
- **Price the fix.** A fix that did not need to happen is itself a defect. Prefer removing the rare case (constrain the input, refuse the state, choose a default that cannot produce it) over supporting it. Accepting a finding is a legitimate outcome if the limit is written where the product keeps its assumptions and the case stops loudly rather than silently giving a wrong result.
- **Prove the fix:** run its regression test before the fix; if it passes, the finding was false, so revert the fix and keep the assertion.
- **Clustered findings:** when one mechanism draws findings two rounds in a row, stop patching. Choose in writing: cut it, redesign it once by removing machinery, or pause it behind a switch that is off. If the redesign adds machinery, the owner decides.
- When a repair changes a user-facing sentence, read its neighbors; when a state described everywhere changes, search every document for the old phrasing.

An empty round after triage is a result ("three findings, none survive the usage model").

## Stopping rule

Stop when the latest round has no INTRODUCED finding above Low after triage, no High or Critical of any age remains open, and nothing was fixed after it. Lows go to the owner's list and open no round. Pre-existing findings go to the backlog with a deferral reason and a revisit trigger; High and Critical are fixed now regardless of age. Number rounds in one sequence, cite the number wherever the outcome lands, and record disproved findings as wrong so hit rates stay legible.

## How you can tell it worked

- The last round came from a fresh reviewer given only the mechanical subject and found no introduced finding above Low.
- Nothing was fixed after that round, and no High or Critical of any age is open.
- Every finding was checked against the real material before being fixed or dismissed; accepted Lows and deferred items are recorded with triggers.
- The report of what the reviewer read exists and is more than a verdict.
