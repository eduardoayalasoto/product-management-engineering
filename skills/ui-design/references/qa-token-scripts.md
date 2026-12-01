# Finish-gate and token scripts

Purpose: command-line helpers for the finish gate and the token and contrast math. Plain Python 3.9 or later, standard library only, no network; they read files and write nothing. Colour measurement with perceptual lightness and hue drift is documented separately in `references/scripts.md`.
Use it when: a screen is about to be called done, or you need starter tokens or a contrast number you can show. They measure what can be measured; a person still judges look, copy and meaning.

Run each with `python -I <script> --help`; each has a built-in `--sample`. Exit codes for the checks: 0 no blocker, 2 blocker, 3 bad input.

| Script | Does | Typical call |
|---|---|---|
| `scripts/finish_lint.py` | Scans source for inert handlers, dead links, placeholder copy, removed focus styles; warns on template habits and raw-colour drift | `python -I scripts/finish_lint.py src/` |
| `scripts/state_matrix_check.py` | Checks a CSV of surfaces and states against the states each kind requires; reports missing evidence and unexplained NA | `python -I scripts/state_matrix_check.py states.csv --evidence-root .` |
| `scripts/rendered_audit.py` | Audits a measured snapshot (JSON) for contrast on composited backgrounds, focus, names, targets and reflow; honors waivers with reasons | `python -I scripts/rendered_audit.py snapshot.json --waivers waivers.csv` |
| `scripts/contrast_targets.py` | Single or batch checks of contrast ratio and target size, with a simple score | `python -I scripts/contrast_targets.py contrast "#767676" "#ffffff"` |
| `scripts/design_tokens.py` | Starter tokens from a brand colour in summary, JSON, CSS or SCSS | `python -I scripts/design_tokens.py "#0066cc" --style modern --format css` |

## Input shapes

- **States CSV:** `surface,kind,state,status,evidence,note`; kinds are data_view, form, action, control, media, page; statuses DONE, PARTIAL, MISSING, NA. Add required states with `--require kind:state`.
- **Snapshot JSON:** `viewport_width`, `page_scrolls_x` and `elements` with id, text, fg, bg_layers (outermost first), opacity, font_px, bold, w, h, x, y, name, disabled, interactive, inline_in_text, focus_indicator (true, false or null if not measured), focus_hidden, over_image. Export it from the browser's developer tools or a test script; the field list is at the top of the script.
- **Waivers CSV:** `id,code,reason`; the reason must name a rule exception or a ticket.
- **Contrast batch JSON:** `checks` with `type` contrast (fg, bg, large) or target (w, h, min).

## Limits

- Regular-expression scanning misses unusual code styles and can flag text in comments; suppress with a reasoned `design-qa: allow` comment only when the finding is wrong.
- Contrast is exact for the colours given, not for text over images or gradients.
- Focus results from script-driven focus are unverified; use a real keyboard pass.
- Token ramps are mechanical drafts; review them by eye and on real screens.

Method: `references/design-qa.md`, `references/design-tokens.md`, `references/usability-and-accessibility-practice.md`.

## How you can tell it worked

- Each script runs with `--help` and `--sample` without errors.
- A sign-off quotes verdict lines, input names and dates, not summaries.
- Every suppression and waiver in the repository carries a checkable reason.
