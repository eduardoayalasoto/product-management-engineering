# Design checklists that work without outside tools

Distilled checklists for direction, work screens, forms and navigation, charts, audit, hardening and polish. Outside style guides and generators are optional advisers; where one disagrees with the method, the method wins, and a suggestion enters a product only as a token or primitive in the kit.
Use it when choosing a look, designing screens people work in, or running the audit before a release.

## Direction (no look yet, or the look is the problem)

- Name the subject, the audience and the design's one job. Distinctive choices come from the subject's own world: its materials, vocabulary and real units.
- Plan, review the plan, then build: a palette of 4-6 named values, typefaces and their roles, a layout concept (wireframes to compare), principles. Revise any part that reads like the default for any similar page, and say what changed.
- Generated-design defaults are not choices: warm cream with serif display and terracotta; near-black with one acid accent; hairlines with zero radius; identical rounded cards with one soft shadow and gradient washes; template chrome (tracked all-caps eyebrows above headings, meta strings joined by middle dots, an arrow on every link).
- One or two clearly distinct type families, a set scale, lines under 80 characters, no single accented word in a headline.
- Motion is rare: one orchestrated moment, plus motion that answers an action; respect reduced motion. Spend boldness in one place and remove one accessory before calling it done.
- Words: the person's terms, active voice, a button says what happens, an action keeps its name through the flow ("Publish" then "Published"), an error says what happened and how to fix it and never apologises, sentence case.
- Choosing between options (palette, font pair, chart type) is fine from a catalogue; measure each candidate and take the pick into the kit by hand. Do not import a second design system.

## Screens people work in (dashboards, admin, tables, settings)

- Quiet is the starting point, not the goal: show the product's people, objects, numbers and the one thing to do next. Give it a face: mark and name in the shell, one element only this product has, its chart hue on the main data, words of the trade rather than "Items" or "Records".
- Write the screen's one question in a line. The biggest block answers it; the largest figure answers the title; the one finding goes under the title; the most frequent job is one click away. At 1440 x 900 every block shows its header and first rows; cap lists at 4-6 rows with "View all".
- Data tells the truth: totals computed from rows; a change is the difference of the two values shown; every relative figure names its baseline; a fact shown twice is one variable; show evidence beside the answer; no placeholder text or vanity totals.
- Shell: product mark and workspace switcher on top; sidebar about 230 px; current item a neutral pill; sentence-case group labels; counts only on queues needing action; never a dark or saturated sidebar on a light screen.
- Canvas: one gutter, one left edge; cards in a row share a bottom edge; column count follows item count; narrow tables (five columns or fewer) about 760 px wide; one h1, a noun, not a greeting; pick a density band and move row pitch, padding and type size together.
- KPIs: one container split by dividers beats separate tiles; the answer figure at least 1.3 times its siblings; a delta names its window; colour means good or bad, not up or down; zero change is grey; a change from zero reads "+4 (new)".
- Charts (form first, colour last): sometimes the answer is a stat. One series per chart, three at most; faint gridlines; round ticks with the top above the maximum; unrotated labels; no smoothing; annotate spikes; dashed forecasts; one subject keeps one hue; status colours reserved for status; a legend for two or more series; a table alternative; no pie above five categories; marks 3:1, labels 4.5:1.
- Tables: rows 36-53 px; grey sentence-case headers; no zebra; numbers right-aligned in tabular figures; a sign on every change; a missing value is a grey dash and a real zero is printed; a full list states its total; status pills never wrap.
- Forms and settings: label above field, never floating; one control height per context; a disabled control stays legible and says why; destructive actions last, in their own section, naming the object; one save model per view; show what a setting produces beside it.
- Forms (behaviour): a visible label (a placeholder is not one); errors below the field, linked to it; after a failed submit, focus to an error summary; validate on blur; multi-step forms show progress and keep entries; autosave long forms; read-only differs from disabled; bulk deletes can be undone; closing with unsaved changes asks first; toasts are polite and never take focus.
- Navigation: current item marked neutrally; breadcrumbs from three levels deep; back restores scroll, filters and input; focus moves to main content after a route change; an unavailable destination says why instead of disappearing; onboarding is skippable.
- States: loading is the final layout with flat placeholders at real size and no layout shift; an error stays inside the failed block, says when data was last good and offers Retry; an empty block keeps frame and header; first run puts the first action where data will appear; empty states tell apart first use, no results, filtered out, no permission and failure.
- Phone: a sidebar wider than 30% of the phone fails; fold navigation into a top bar with a sheet or a bottom bar of 4-5 items; below about 640 px a table becomes two-line rows (fields move, never dropped) or scrolls in its own frame with the first column fixed.

## Next

The screenshot critique, scored audit, hardening and polish checklists are in `references/audit-and-hardening.md`.

## How you can tell it worked

- Each screen has a written one question and a defined empty, loading and error state.
- Charts name their form first and use status colours only for status.
- Direction was checked against the generated-design defaults before building.
