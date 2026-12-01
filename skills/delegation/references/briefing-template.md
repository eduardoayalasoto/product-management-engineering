# Briefing template and handoff

Purpose: a skeleton for briefing someone (or an AI agent) so the result comes back with judgement, plus the handoff they write back.
Use it when: you write any brief longer than a paragraph, or you read a handoff and want to know what it should contain.

Copy, fill, delete what does not apply. The goal comes first because it is the part the delegate cannot reconstruct from the material.

## The brief

```markdown
## Goal: what we are trying to achieve, and why
<Outcome in the owner's terms: who it is for, what changes for them.
 The decision this feeds, if any: "we are choosing between A and B".>

## Where things stand
<What is known, with evidence compressed: three lines of the log, the name of
 the failing check, the document and section you suspect. Paste the artifact,
 not a description of it. Name what you already ruled out and why. Prior art:
 what another team learned, the files to read (read-only), what does not apply.>

## Constraints that bind
<Rules the material alone does not show: owners who must approve, audiences who
 must not see this, figures that may not appear in a message, voice and
 language, what may not be changed, shared numbers it must not reuse.>

## Traps
<Plausible shortcuts that would be wrong, and why: "do not fix this in X,
 the same value feeds Y". This is where a long brief earns its length.>

## Load-bearing claims to check
<Any claim your conclusion will rest on. Ask the delegate to confirm or refute
 it against a primary source, not to assume it. Treat "none of them did X"
 as extraordinary.>

## Boundaries
<What the delegate may do alone and what it may not: write only inside named
 paths, never send, publish, delete, approve or spend. See
 references/ai-agent-operating-rules.md.>

## What stays with me
<Sending, publishing, approvals, access changes, spend. Make each step one
 clear action and name it, so you can do it quickly after review.>

## How it is proved, for this handoff
<What the delegate can finish and the evidence you will accept. Where it
 cannot check something, name the concrete blocker and who checks: "written,
 not checked". The milestone's own done criteria stay with you.>

## Scope
<The documents, registers or area it may change.>

## Added while you work
<Dated entries appended when a fact changes mid-work; never a side message.>
```

## What a brief does not carry

A step-by-step procedure; prescribed filenames, tools or formats that are not hard requirements; your argument for why the answer is right (for a reviewer that is steering); what an earlier reviewer found (a fresh review starts clean).

## The handoff the delegate writes

Ask for it by name in the brief, as a file beside the brief. Each part exists because a handoff without it cost a round.

```markdown
<Status line, added by you when you take it over: dated; accepted or not,
 reviewed by whom, where it lives, what still waits.>

Scope covered, and what was touched. "This is a draft handoff, not the
milestone done."

## Built
## Choices where the brief was silent      <each with its reason>
## Where the brief needs correcting        <with the source that says so>
## Decisions this brief forced             <product decisions for the owner,
                                            kept apart from corrections, for
                                            example two rules that cannot both hold>
## Blockers                                <stated as blockers, never as a
                                            claimed fix; an unreproduced
                                            problem stays open>
## Checks actually run                     <what, how, the result read from the
                                            source; what was written but not run>
## Actions for you                         <each outward-facing step as one action>
## Follow-through                          <what must be updated after approval:
                                            derived documents, indexes, registers>
## Deferred candidates
## Inconsistencies noticed, not caused     <left for the owner, not reconciled>

## Your changes                            <added by you, dated; the delegate's
                                            text above stays as written>
```

## How you can tell it worked

- A reader with no other context can state the goal, the decision it feeds and the done criteria from the brief alone.
- The handoff separates corrections from product decisions and states which checks were run versus only written.
- Mid-work changes appear as dated additions in the brief file, not only in messages.
