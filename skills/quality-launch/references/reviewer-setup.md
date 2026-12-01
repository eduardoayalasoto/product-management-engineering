# Reviewer setup, fallbacks and diagnosing a round that stops short

Purpose: what to check about the tool or person doing a review, how to choose a fallback when the preferred reviewer cannot run, and how to read a round that came back short.

Use it when: you prepare a manual review round, a reviewer tool fails or runs out of usage, or a round returned a sentence of preamble and nothing else. The method is in `references/independent-review.md`; the subject is computed as in `references/review-subject-scope.md`.

## What each reviewer can still see

Any automated reviewer starts with some context you did not choose. Before accepting a round, list what it can still see and name it in the report:

- **Instructions and memory:** project or personal instruction files, saved sessions, auto-memory, bundled skills, administrator additions. Switch off whatever the tool allows; name what remains.
- **Connected tools:** plugin surfaces, connected apps, external servers, web search, image generation. A sandbox or read-only flag may bind only shell commands while a user configuration adds tools acting outside it, and ignoring user configuration may not remove connected apps or search. Leave that configuration out and switch those features off by name.
- **Write access:** the reviewer reads only. In a review checkout the git directory sits outside the work tree; give read access there, never write.
- **Local-only files:** a gitignored instruction file in a trusted folder can load for the reviewer; a fresh checkout of the snapshot does not hold it.

A sandbox flag alone is insufficient; verify by what the reviewer's event log shows it actually did.

## Event checks for an automated round

Fail a round that shows any of: no successful read command, a completed call to an outside tool, a web search, file changes, a missing report or event stream, or a failed turn. A round that ran out of turns reported nothing and is failed, not clean. Pass the review model the user confirmed explicitly, since ignoring user configuration also omits your configured model. On some operating systems the sandbox mode needs an explicit override; a round that timed out with zero commands under one mode may complete under the other.

## Selecting a fallback

- **When none of the named reviewers can run, use another installed one without asking.** If no other family can run, use a fresh session of the builder's family. Never use the building session, and never skip review. "A model never reviews its own family's work" means prefer another family, not insist on one.
- **When a named reviewer cannot meet the isolation bar,** use the product's recorded fallback if it qualifies, otherwise the next installed one, without asking. Name the reviewer that actually ran and why it replaced the named one.
- **An installed reviewer can still be out of usage.** An exit that signals usage exhaustion means: run the same round with the next installed reviewer, or the subject-only route if none is installed. Record the reviewer and the reason.
- **With no reviewer tool at all, give the prepared prompt to a fresh, separate process:** a new read-only session of your assistant, started as a separate process in the checkout under review. Never a subagent, a fork or a resumed session of this one. Require read-only tools, no connectors, high reasoning effort or above, memory off where possible, project and personal instructions off where possible.
- **Where no fresh session can be started, stop** and hand the owner the prompt path. The round has not run until a fresh session answers. Apply the same report and evidence checks. Delete the subject and prompt files when the round ends.

## Manual runs

- **The prompt comes from a file, the working directory is the repository under review, and standard input never waits on a terminal.** Close standard input when the tool takes the prompt through a file flag; when it reads standard input, pass the prompt file itself. A tool left waiting on a terminal hangs without output. Long inline prompts trip permission classifiers.
- The prompt is the five-part brief plus paging instructions: some file tools return at most about a thousand lines per read and may not say there are more, so tell the reviewer the subject's length and to page.

## Diagnosing a round that stops short

- **A reviewer unable to use its tools** (for example, waiting for an approval flag nobody gave) can exit successfully after a sentence of preamble. That reads like "found nothing" and is not.
- **A round can fail by running out of room,** leaving the same short output. Read its log: memory flushes distinguish context exhaustion from a reviewer that read nothing. Split a large phase subject by stage commits or area; never shorten the range. Keep and verify findings emitted before the failure.
- Accept a clean round only with a report naming what was read and why it holds; a short clean answer without read evidence fails.

## Related work

The method holds for any reviewer. For design or arguing a decision through, bring a peer in early (`/pm:delegation`); this skill reviews what was built. For briefing and verifying any delegate, use `/pm:delegation`.

## How you can tell it worked

- Each round's report names the reviewer actually used, what it could still see, and why any fallback replaced the named one.
- No round was run by the building session or a subagent of it.
- A short or empty round was diagnosed from its log, not accepted as clean.
