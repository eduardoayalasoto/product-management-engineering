# Usability and accessibility practice across devices

Purpose: platform-neutral practice for making screens usable by everyone on phones, desktops, wearables and spatial displays, with a scorecard for an audit.
Use it when: designing for a device class you do not usually design for, reviewing a mockup before it is built, or scoring a screen against a common bar. The measured finish gate is `references/design-qa.md`; contrast and size math is in `references/design-tokens.md`.

## 1. Accessibility as the base

| Principle | Practice |
|---|---|
| Perceivable | Every control and icon has a meaningful name for assistive technology ("Submit order", not "Button 1"), with a hint when the result is not obvious. Never use colour alone: pair it with an icon, text or pattern (an error is colour plus an icon plus words) |
| Operable | Targets at least 24 px at the minimum, about 44 px for touch-first screens; alternatives to precise gestures; support switch and voice control where the platform offers them |
| Understandable | Use the platform's standard patterns so people already know how they work; keep behavior predictable; plain labels |
| Robust | Use real semantic elements and controls, not styled generic boxes, so assistive technology can interpret them |

**Text scaling.** Support the system's text size setting through named text styles; layouts must reflow, not clip or truncate, and stay usable when text is several times larger (plan for about three times).

**Contrast over translucent layers.** Frosted or translucent materials and photo backgrounds change contrast under the text. Test the busiest underlying region, in light and dark themes, and with the reduce-transparency and increased-contrast settings on. Prefer semantic colour roles over fixed hex values so themes and high-contrast modes work.

**Motion and feedback.** Honor reduced motion. Give haptic or sound feedback for primary actions (success, failure, selection) where the device allows, and always give a visual equivalent. Captions or text for any audio content.

**Quick designer checks**
- Does it still work in grayscale?
- Is every interactive element large enough?
- Is every icon-only control named?
- Does the layout survive the largest text size?
- Is it usable with the transparency reduced?

## 2. Device ergonomics

| Device class | Input and distance | Practice |
|---|---|---|
| Phone | One hand, touch, close | Put primary navigation and actions within thumb reach (bottom bars); keep content clear of cut-outs, rounded corners and the home gesture area (safe areas); use ongoing-status surfaces only for high-value background state such as a timer or delivery |
| Desktop | Pointer and keyboard, medium distance | Sidebar for primary navigation; standard menus with the expected items; support several windows and split views; every primary action has a keyboard shortcut |
| Spatial display | Gaze and hands, arm's length | Windows feel physical (depth, light); controls can attach to window edges; elements give a subtle response when looked at; depth signals importance (nearer is more important) |
| Wearable | Glance of 2 to 5 seconds, wrist | One vertical scroll; glanceable summaries; high-value data surfaced on the home face; full-bleed images to reduce the sense of bezels |

| Feature | Phone | Desktop | Spatial |
|---|---|---|---|
| Navigation | Tab or navigation bar | Sidebar and menu bar | Ornaments and sidebars |
| Input | Touch, voice | Pointer, trackpad, keys | Gaze, hands |
| Density | High | High precision | Grounded in space |

## 3. Visual system basics

- **Materials:** thin materials for secondary elements (tab bars, floating buttons), regular for menus and sidebars, thick for large static containers. Keep a clear hierarchy between content and controls; do not stack many translucent layers.
- **Colour:** semantic roles, light and dark themes, high-contrast variants.
- **Type:** one system family per platform, text styles instead of raw sizes, a serif companion only for editorial contexts. Do not specify a typeface that is not publicly licensed for your use.
- **Spacing:** multiples of 8 (8, 16, 24, 32); margins usually 16 or 24; minimum vertical size of a tap row about 44.
- **Whitespace:** leave breathing room between layers; density overload is the commonest defect on translucent interfaces.

## 4. Audit scorecard (100 points)

| Section | Points | Check |
|---|---|---|
| Visual design | 20 | Materials used with restraint; text styles are semantic; semantic colour with both themes; spacing on the grid |
| Navigation and layout | 20 | Native patterns for the device; primary actions reachable; safe areas respected; enough whitespace |
| Accessibility | 30 | Names on all elements; targets large enough; layout survives large text; contrast at the minimum or better (`scripts/contrast_targets.py`) |
| Interaction and motion | 20 | Fluid, natural motion; feedback on primary actions; standard gestures work as expected |
| Device features | 10 | Uses what the device offers (ongoing-status surfaces, glance faces, shortcuts) where it adds value |

| Total | Reading |
|---|---|
| 85-100 | Ready for release or review |
| 70-84 | Needs polish before release |
| Below 70 | High risk; systematic rework |

For the measurable part, the batch mode of `scripts/contrast_targets.py` subtracts 10 points per failed contrast or size check (a convention: 90-100 ship, 70-80 fix first, under 70 rework).

## 5. Reporting

Bottom line first (status and score), then for each finding what, why and how: "Expand the hit area to 44 px (what) because 32 px targets are too small for touch (why); add padding without enlarging the icon (how)". Tag confidence: measured by a tool, needs a test on a real device, or assumed. Findings that depend on settings a tool cannot read (screen-reader labels, text scaling, reduced transparency) stay "needs a device test" until someone does it.

## How you can tell it worked

- Every finding says what, why and how, with a confidence tag.
- Contrast, target size and text scaling were checked on the busiest region and at the largest text setting, not assumed.
- The score uses the five sections above and each lost point traces to a named element.
