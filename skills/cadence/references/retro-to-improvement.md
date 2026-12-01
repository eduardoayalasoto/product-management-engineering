# From retro to improvement

Purpose: make the learnings of a session or period change the working setup (templates, checklists, automation, written instructions) so the same friction does not return. The output is fixes made and checked, not a list of lessons.

Use it when: a retro or the end of a work session surfaced friction, mistakes or rework, and you want a durable fix. For the discussion format itself, see `references/retro.md`.

## Step 1: List what actually happened

Only friction from this session or period, each with the moment it happened:

- Someone corrected the work (quote the correction).
- A rule or checklist existed and was missed.
- Work was done twice or undone.
- An assumption turned out wrong.
- A tool, script or procedure failed or needed a workaround.
- Someone waited on something that could have been done earlier.

Leave out successes and guesses about the future. An item with no moment behind it is a worry, not evidence.

## Step 2: Find the cause of each

| Cause | What it looks like | The fix goes in |
|---|---|---|
| Missing | Nothing told the person or assistant | The file everyone reads first if every session needs it; otherwise the document read at the moment the rule must change a decision, plus a pointer to it from the index |
| Present but not applied | The rule existed and was skipped when it mattered | The route to the rule (index, checklist step) or automation |
| Tool gap | A script, check or template was missing or wrong | The tool |
| Wrong advice from a shared guide | A guide or template said something wrong or omitted a step | The project's own instructions, naming the guide and what to do instead |
| One-off | It will not recur | Nowhere; say so |

## Step 3: Fix it, strongest mechanism first

1. **Automate where automation can hold the fix**: a required field, a validation, a template that cannot be saved without the item, a check that runs before sending. Prose loses when compliance depends on someone remembering a sentence at the right moment.
2. **Improve an existing instruction before adding a new one.** Reword the misread rule, or move it to where it will be seen when it applies. Tighten wording without dropping a condition or exception. Removing a rule is the owner's decision: propose it, do not do it.
3. **Add a new rule only with a receipt**: the date and what happened that taught it.

Put each learning where it must change a decision, not in a general "lessons" file. Keep first-read files short; each additional line must earn its place.

## Step 4: Verify reversible fixes where they apply

Test an automated check with one sample that must trigger it and one that must not. Open the revised instruction in the place the reader will meet it. Run the new script. Report any fix you could not check as unchecked. Changes outside the project (someone's personal settings, another team's templates) are proposed with exact text, not made.

## Step 5: Report

One line per item: the incident, its cause, the fix, how it was verified. When nothing deserves a change, "no setup change warranted" is a valid and better outcome than a rule that will never fire. Do not add approval gates the owner would not want to click through: a check that asks too often trains a reflexive yes.

## Step 6: Keep the corrections where they live

A correction to a shared guide goes in the project's own instructions, not in an edit to the shared copy, which would be overwritten by its next update. If the owner wants the issue reported to the guide's maintainer, draft it with the text and the receipt, without session identifiers, paths or personal data, and leave sending to the owner.

## How you can tell it worked

- Each fix names the moment it came from and its verification status.
- Automation was preferred to prose wherever it could hold the fix.
- No rule was removed without the owner's decision.
- The next session or period does not hit the same friction, or the report says "no setup change warranted" with the reason.
