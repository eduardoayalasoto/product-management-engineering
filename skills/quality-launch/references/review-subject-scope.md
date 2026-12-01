# Choosing the review subject and running beside the next phase

Purpose: the rules for what a review round reads when the range is unusual (a first release, an oversized subject, merges, deleted code) and how to review a frozen snapshot while the next phase builds.

Use it when: you plan the first release's review, a range is too big for one round, history began elsewhere, or you want to keep building during a review series. The core method is in `references/independent-review.md`; `scripts/review_subject.py` computes the subject (`references/scripts.md`).

## First release or history that began elsewhere

**Before the first release, review the whole history.** Earlier phase series cover their phases; they do not replace the whole-product review. The subject lists every commit's author and message, every file the head holds, and every line its history removed. Include the first commit: a push sends every commit, and a range starting at the first commit would omit it. A copy whose history began in another repository uses the same whole-history subject; the source's tags and branches are not this product's releases. Before any release nothing is live, so the brief marks every finding as introduced, including code that came with the history.

## Dividing an oversized subject

Split, never shorten, in one of two ways:

- **By commits when the history falls into stages.** Each round gets a contiguous slice and the rest of the range as context, oldest first; later rounds read earlier slices for interactions.
- **By surface when the history does not partition** (a first release covering the whole product, or commits that each touch everything). Each round takes the whole range and reads its assigned area in full, with other areas named as context: public surfaces; data, permissions and money; member screens. Together the areas cover every changed file. Area rounds read one still snapshot and run in parallel, each with its own brief and output file so concurrent rounds do not all read the last brief written.

## Untracked files, generated documents, coordinator notes

- Every untracked file under a size cap is included with its content, so a directory of small generated files goes in whole (copied data, fixtures, scratch output, build artifacts without ignore rules). Delete only what this session generated; otherwise ignore it or ask the owner before the round. A subject much longer than the change's size suggests usually means this.
- Give generated documents as context for code questions, not as review subject; prose can exhaust a round that fits the code and tests.
- **Keep coordinator notes out of the subject until the series closes.** Suspected defects and running triage steer a fresh reviewer. Commit them only after the final code-clearing round, or keep them outside the repository.

## Merges, removed code, excluded paths

- **A range containing a merge also carries the range's cumulative diff,** because a log with patches shows a merge without its diff and omits conflict resolutions or edits inside merges. A bare head reference needs none. The cumulative diff nearly doubles the subject; size the round accordingly.
- **Send the net diff when a range wrote code and later removed it,** replacing each commit's patch with the cumulative diff plus every line its history removed, which a push still sends. Exclude paths that are not the change (working notes from earlier series).

## Phase size and cadence

Size phases for agents: a few hours of builder turns, ending in something clickable and deployable; a first version usually needs two to four. A stage is one consistent, testable piece inside a phase. State the phase split, review cadence and rough builder-hour estimate in the plan before building; repository instructions or the owner may set another cadence, recorded in the plan.

## Before the first push or a push with side effects

- **The first push goes only where the owner named.** List every push address of the remote with credentials stripped; each must name that repository. If any differs, push nothing and ask.
- **A push can have side effects beyond the deploy** (an integration applies data changes, a hook publishes). Complete prerequisites before pushing so it finds nothing pending; a production data change waits for the owner's go. Keep files you do not intend to run out of any pickup location.

## Running a round beside the next phase

**Commit means "reviewed from here". Push means "this round is closed".** Local history is working state; a deploying line receives only the state a closing series cleared. Advisory stage rounds clear nothing.

1. Tests green on your own run, then freeze the subject: commit it and note the snapshot id.
2. Give the reviewer its own checkout of that exact snapshot, under a name no other session on the machine uses.
3. Review there while the next phase builds in the main tree. In that checkout the range ends at the snapshot, never at a branch name, which moves as the next phase commits.
4. When a round closes with no introduced finding above Low and no High or Critical of any age, push the snapshot **that round reviewed**, never the branch tip. If a fix followed the last full gate run, the full gate passes on that snapshot first. Read the snapshot id from the review checkout (a new shell lost it), and refuse an empty value, which would turn the push into a delete. A round that found anything the bar names is fixed, retested, re-snapshotted and reviewed again.
5. Remove the review checkout. **If you linked a dependency folder into it, delete the link first;** a forced removal deletes through the link and empties the main checkout (`references/test-rules-environment.md`). The reviewer only reads, so its checkout needs no dependency folder.

**The checkout is the load-bearing part.** Committing alone isolates nothing; the reviewer deliberately reads the working tree and diff, and pointing it at the builder's tree yields findings about half-written code that no longer exists.

**The whole-range release round is different:** parallel review finds issues against code that has moved, fixes land on a changed tree and a structural finding can cost the newer work. That trade is fair at a phase boundary with a settled foundation, never at the end; the whole-range round must see everything together.

## How you can tell it worked

- Every round's subject was computed by a script or a recorded command, and a first-release round covers the whole history including the first commit.
- An oversized range was split by commits or surface with every changed file in some round's area.
- What was pushed equals the snapshot the last clean round reviewed, and the review checkout was removed without emptying another tree.
