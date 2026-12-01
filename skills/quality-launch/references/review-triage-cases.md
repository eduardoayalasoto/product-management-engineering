# Triage for specific findings and fixes

Purpose: judgment rules for the part of independent review that goes wrong: deciding what a finding is worth, choosing between repairing and removing, and noticing when a mechanism keeps drawing findings.

Use it when: a round returned findings and you are about to fix, defer or reject them; two rounds in a row found something in one area; or a repair touches copy, documents or platform behavior. The general triage and stopping rule are in `references/independent-review.md`.

## Layout and performance claims

A layout or performance claim is settled on the running build, not by re-reading the file, in either direction. Stylesheet arithmetic can be right with a false conclusion (a flex item's automatic minimum is its content, so cells wider on paper can shrink rather than overflow). "Obviously it shrinks" is as speculative as "obviously it overflows". Measure visible text against neighbors in the same column, not the named container, because the defect itself can produce matching box edges. Measure performance on both builds, with the baseline built from the previous version in its own checkout. Let the numbers retire the fix.

## Clustered or recurring findings

**When findings cluster, look for one false premise underneath before fixing any of them.**

**When one mechanism draws findings two rounds running, stop patching it.** Repeated inverse defects in one area mean the design is wrong. Before the next round choose one in writing:

- **Cut it:** revert to before the first fix, then ask once what signal the design is missing.
- **Redesign it once:** write the redesign before building it. It earns that attempt only by removing machinery; a redesign more elaborate than what it replaces repeats the problem. There is no third design: if it added machinery, or the next round finds another finding above Low in the same mechanism, the choice goes to the owner as cut or pause.
- **Pause it:** when one surface keeps drawing new Highs while the rest of the change is clean, propose at the second such round that it ships behind a switch off by default, its open findings in the backlog with the trigger that reopens them, and the next round scoped to what is reachable with it off.

Scale this by whether the work was requested: hardest on unrequested hardening, lightest on a feature the owner asked for by name.

## Harms tied to the actor or the surface

- When a rule hides information from product users, grade further probes by harm to an honest user. A probe usable only by someone deliberately defeating their own measurement is Low.
- **When a repair writes a field that says who decided, scope it by the subject** (this participant, this item), never by the rows' current state; a state filter skips exactly the rows another actor already decided.
- **When the actor is an attacker, ask whether the finding adds a capability the attacker lacks in that position.** A mechanism granting nothing new is a description, not a vulnerability. Watch for reasoning from one entry point without reading the neighboring rows of the permission table.
- **Improve the average; the exception is the person's work.** Polish serves the case most people meet and lets the rest degrade honestly with geometry intact (a same-size placeholder so nothing jumps). Anything losing or duplicating what a person made gets full treatment, however rare.

## Choosing the repair

- **A fix has a price, and the price compounds.** A confirmed defect is still a decision. Watch for rounds getting narrower, each trigger needing more actors or more precise interleaving: that finds what code permits rather than what users hit. Ask what the fix costs to understand next year by someone who was not here; state the residue's price plainly; if acceptable, write that down and stop. Ask whether the fix replaces a mechanism or adds one: replacement is usually right, a special case per round compounds.
- **Accepting a finding is a legitimate outcome.** A rarely wrong rule somebody can hold in their head beats an always-right one nobody can.
- **Prefer removing the rare case to supporting it:** constrain input, refuse the state, drop the option or choose a default that cannot produce it. An unreachable case needs no code, test or comment and cannot interact with the next fix.
- **Beware the fix that opens a door.** Two conditions right alone can be wrong together; continue the loop past the fix that felt final.
- **Fix the class, not the instance.** When a finding resembles an earlier one, say so in the next brief and ask for the audit.

## Copy, documents and platform changes

- When a round changes one user-facing sentence, read its neighbors and the assertions around its pin; a repair can make a nearby claim false.
- **Search every document when a state they all describe changes** (production exists, a feature went live): find old-state phrases and fix them in one pass. When a rule is repealed, find the sentences that argued for it (comments, fixtures, paragraphs) and ask what each still holds up.
- **Repair a drifted pair by copying the sentence that is right into the place that is wrong;** never write a third version, and pin their agreement in the same change.
- **When a repair delegates behavior to the platform, enumerate what the old code decided.** A deleted handler takes its judgment with it and the diff shows only deletion. When replacing a control, inspect its odd attributes (a soft-disabled marker where a hard one would do, a seemingly redundant handler) and search the deleted lines for the comment arguing for them.

## Planning ingest, queue and concurrency work

Budget for a fix commit's own review round in ingest, queue and concurrency code; these areas reliably draw findings against the fix.

## How you can tell it worked

- A second round on one mechanism triggered a written choice (cut, redesign once, or pause), not another patch.
- Each accepted finding records the residue's cost and who accepted it.
- A state-change repair was followed by a phrase search across all documents.
