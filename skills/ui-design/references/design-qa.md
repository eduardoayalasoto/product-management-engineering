# Design QA: the finish gate for a built screen

Purpose: check the built, rendered result before a screen is called done: controls that do nothing, placeholder copy, removed focus rings, missing states, low contrast, small targets and broken reflow.
Use it when: a screen, page or component is about to be handed off or shipped, or generated screens look half-finished. It judges the build, not taste: objective defects block; template habits only warn. Direction, kit and visual review stay in the other references of `/pm:ui-design`.

## 1. Three passes

| Pass | Question | Tool |
|---|---|---|
| Source | Is anything unfinished in the code? | `scripts/finish_lint.py` |
| States | Does every surface have the states its kind owes the user? | `scripts/state_matrix_check.py` |
| Render | What did the screen actually show, measured? | `scripts/rendered_audit.py` on a snapshot, plus `scripts/contrast_targets.py` for single checks |

Usage and exit codes: `references/qa-token-scripts.md`. Capture one snapshot per key state (populated, empty, error, long content) at 320 px and at a desktop width, not only the happy path.

## 2. Hard rules

1. An unlisted state is a missing state.
2. Measure the render, not the style sheet: contrast on the real composited background beats a declared colour pair.
3. Never block on taste; record in the sign-off whether the brief asks for the look.
4. A waiver names the exception it relies on or a ticket; no reason, no waiver.
5. Unverified is not a pass: text over images and focus seen only through script focus get checked by hand with a real keyboard.
6. This is not a conformance claim. It covers what can be measured; a screen-reader pass and a check of meaning cover the rest.

## 3. Pass 1: unfinished work and template habits

**Blocking:** an event handler that does nothing, only logs or alerts, or holds a to-do; a link to "#", an empty address or an inline script address (if it performs an action it should be a button); placeholder copy (lorem ipsum, TODO, TBD, "[insert ...]", "$XX", "coming soon"); an outline removed with no replacement focus style. A button with no handler, type or enclosing form is a high-priority review item (it may be wired elsewhere).

**Warnings only:** habits that generated or hurried design clusters around: purple gradient washes; content split into identical rounded cards with one radius and the same soft shadow; a spaced all-caps label over every heading; fade-and-slide on every section; hover lift on every card; numbered 01/02/03 markers where no real sequence exists; stock phrases such as "unlock the power", "seamless", "all-in-one". Rate generic risk low (0-1 habits), medium (2-3), high (4 or more); the thresholds are a convention. On medium or high, compare with the brief: if it asks for the look, record that; otherwise replace one habit with a choice taken from the product's own data, vocabulary or imagery. Too many distinct raw colour values outside token files (a dozen is about a neutral ramp plus brand and status) means drift from the system.

Silence a line with a comment: `design-qa: allow CODE (reason a reviewer can check)`.

## 4. Pass 2: required states by kind

| Kind | States (blocking in bold) |
|---|---|
| Data view | **loading**, **empty**, **error**, populated, long content |
| Form | default, **focus visible**, **validation error**, **submitting**, success, **server error** |
| Action | default, hover, **focus visible**, disabled, **busy**, **failure** |
| Control | default, hover, **focus visible**, active, disabled |
| Media | loading, **error**, populated |
| Page | **narrow (320 px)**, wide, long content |

A state is done when it is designed, built and evidenced (screenshot, story, test or snapshot). Add product-specific states (offline, dark theme) as extra required states.

**What good looks like.** Loading: the final layout with placeholders sized like the content once the wait passes about a second; nothing under about a tenth of a second; progress and something else to do past about ten. Empty: say why and give the next action, and tell apart first use, no results for this filter, and cleared by the user. Error: say what happened and what to do, keep the person's input, put field errors beside the field and add a summary for long forms. Disabled: a visible reason nearby, or do not disable. Busy: disable the trigger and show progress in place with a stable width. Long content: test with the longest real value; wrap by default, truncate only with an ellipsis and a way to read all. Hover, focus and pressed must not depend on each other.

## 5. Pass 3: rendered checks

| Check | Rule | Threshold |
|---|---|---|
| Text contrast | Minimum contrast | 4.5:1, or 3:1 for text of 24 px or 18.66 px bold |
| Focus visible | A visible change on focus | Any visible change (a faint ring passes the script but may fail review) |
| Focus not obscured | Focused control not entirely hidden by sticky headers, banners or chat launchers | Not entirely hidden |
| Reflow | No two-way scrolling at 320 px | Data tables, maps and diagrams may scroll in their own container; waive with a reason |
| Name | Every control has an accessible name | Not empty |
| Target size | At least 24 x 24 px | Exceptions: spacing (a 24 px circle around its centre touches no other target), an equivalent control elsewhere on the page, inline in text, browser default control, essential |

The 44 px size often quoted is a comfortable touch size, not the minimum; choose it deliberately for touch-first screens. Text on gradients or photos has no single background: check the lightest point under the text by hand.

## 6. Sign-off (paste verdict lines, not summaries)

Screen and build; viewports captured; the brief; a human reviewer. Then: lint verdict, blockers fixed, suppressions with reasons, habits and risk (and whether the brief asks for the look); state coverage and each NA with its reason; a table of snapshots (viewport, state, verdict, blockers, waivers) and whether focus data came from a real keyboard pass; items checked by hand. Not covered by the scripts: a screen-reader pass of the main flow; copy read aloud (every button says what happens, every error says what to do); real data (longest name, biggest list, slowest connection); a source-level accessibility scan (image descriptions, labels, headings). Decision: ship, ship with follow-ups (ticket ids), or not done.

## How you can tell it worked

- No blocking finding remains, and every waiver or suppression names a rule exception or a ticket.
- Every surface has all required states with evidence, or an NA with a reason.
- Rendered checks ran at 320 px and desktop width in each key state, and a person signed the decision.
