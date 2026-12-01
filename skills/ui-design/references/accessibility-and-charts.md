# Accessibility quick pass, framework hygiene, retheming and charts

Purpose: the concrete checks a reviewer runs on contrast, touch, forms, layout and navigation, the chart procedure and its accessibility rules, framework class hygiene, and the four steps to retheme an existing product.

Use it when: you review a built screen quickly before the scored audit, draw a chart or a KPI row, or move a product with hard-coded colors onto tokens. Colors and states are in `references/controls-and-content.md`; the audit is in `references/audit-and-hardening.md`.

## Contrast and touch

- Text 4.5:1, large text 3:1; meaningful icons and control boundaries 3:1; focus rings 2 to 4 px at 3:1 against their surroundings. Measure with `scripts/color.py` (`references/scripts.md`).
- Sticky bars and overlays never hide the focused control.
- Targets: the method's 44 px (the WCAG 2.2 floor is 24 by 24) with 8 px between touch targets.
- Every drag has a single-pointer and a keyboard alternative.
- Sign-in allows password managers and paste.
- A changed count is announced as a whole phrase in a polite live region ("3 items in cart"), never a bare number.

## Forms and feedback

- Every field has a visible label; a placeholder is not one.
- An error sits below its field, linked to it for assistive technology; after a failed submit, focus goes to a linked error summary while the inline errors stay.
- Validate on blur, not on every keystroke; helper text explains a field before an error is made; an error names the cause and the fix.
- Multi-step forms show progress and a way back or out, and keep what was entered so nobody enters it twice.
- Autosave long forms and restore drafts after interruption; read-only looks different from disabled; bulk deletes can be undone; closing a sheet with unsaved changes asks first.
- Toasts are polite live regions and never take focus.

## Layout and navigation

- Never disable zoom; use dynamic viewport units, not 100vh; one z-index scale, never an arbitrary huge value; body text 16 px or more on phones; tabular figures for data, prices and timers.
- The current navigation item is visibly marked (neutral); breadcrumbs from three levels deep; back restores scroll, filters and input; after a route change, focus moves to the main content; destructive items sit apart; an unavailable destination says why instead of disappearing; onboarding is skippable.

## Framework hygiene (utility-class stacks)

- Write complete class names, never interpolated ones (a class assembled from a variable is never generated).
- Declare colors in the theme and use them by role (primary, surface, border), not by arbitrary value.
- Balance headings with the text-wrap property, never a hand-placed line break.

## Retheming an existing product

1. Audit the hard-coded values.
2. Map each to a semantic role: background, surface, foreground, primary, border, ring.
3. Migrate in small batches.
4. After each batch, check contrast, states and both themes.

Add missing tokens rather than creating a parallel theme system.

## Charts: the procedure

In order:

1. **Pick the form first:** sometimes the answer is a stat, not a chart.
2. **Assign color by its job:** categorical, sequential, diverging or status.
3. **Run a palette validator, never eyeball it** (lightness separation for color-blind viewers, contrast against the background, hue drift of tints).
4. **Apply the mark specs:** one series per chart, three at most; faint gridlines, no y-axis line; round ticks with the top tick above the maximum; unrotated x labels; no smoothing; annotate a spike about three times the usual change; forecasts dashed.
5. **Add hover by default.**
6. **Do the accessibility pass:** a table alternative; no pie above five categories; marks 3:1 against the background and labels 4.5:1; empty, loading and error states; locale-aware numbers and the time granularity labeled; sortable tables expose their sort state.
7. **Look at the render,** at phone and desktop widths and in each theme.

Non-negotiables: categorical hues in a fixed order, never cycled; one axis, never two; color follows the entity, not its rank; status colors reserved for status; text in text tokens, never the series color; a legend for two or more series; one subject keeps one hue.

## Craft floor

- Real illustration or none; body and placeholder text at 4.5:1; on a colored surface tint secondary text from the surface's hue, never plain grey.
- More space above a heading than below it.
- Theme the browser's own surfaces: text selection, caret, scrollbars, focus ring, underline offset.
- Refuse nested cards, eyebrow labels, gradient text, a colored side border over 1 px on a card, decorative glass, sparklines standing in for content, emoji or glyphs as icons, a modal for a task that needs neither interruption nor protected focus.
- Words: an error says what failed, why when known and how to recover, with no internal codes as the message; a confirmation names its action, never Yes, OK or Submit, and prefers undo where recovery is safe; empty states tell apart first use, no results, filtered out, no permission and failure.
- Onboarding teaches at the point of use, lets experienced users skip and makes empty states teach the first action; use an inline sentence in place of a tooltip.
- App screens: a fixed type scale rather than a fluid one; transitions of 150 to 250 ms and no page-load choreography; placeholders at real size, not spinners in the middle of content; overlays that escape clipping; "if the save button looks different in two places, one is wrong".

## How you can tell it worked

- Contrast figures for text, icons and focus rings were measured, not judged by eye.
- Each chart has a written form decision, a validated palette, a table alternative and a hover state.
- A retheme batch ended with a contrast and states check in every theme.
