# Design tokens: scales, accessibility math and responsive values

Purpose: derive a coherent starter set of tokens (colour ramps, type, space, radius, shadow, motion, breakpoints) and check them for contrast, so screens pull values from one source.
Use it when: starting a kit from one brand colour, extending a ramp, or setting fluid type and spacing. How a kit is structured, themed and cascaded is in `references/kit-method.md`; component naming and handoff are in `references/component-handoff.md`.

## 1. Colour ramps

Build ten steps per hue: 50, 100, 200, 300, 400, **500 (the brand colour)**, 600, 700, 800, 900. Lighter steps mix the base toward white, darker steps toward black (about 92%, 82%, 64%, 46%, 24% white for 50-400; about 14%, 30%, 46%, 62% black for 600-900), then adjust by eye: a mechanical ramp is a draft.

| Step range | Typical use |
|---|---|
| 50-100 | Subtle and light backgrounds |
| 200 | Hover on light surfaces |
| 300 | Borders |
| 400 | Disabled |
| 500 | Base |
| 600-700 | Hover and pressed on base |
| 800-900 | Text and headings |

Also define: a neutral ramp tinted with the brand hue (low saturation) for text, borders and surfaces; four status hues (success, warning, danger, information) each with a text colour that passes on it; and a surface set (page, card, raised, overlay). Never encode meaning by hue alone.

**Contrast rule.** Contrast ratio = (L1 + 0.05) / (L2 + 0.05), with L the relative luminance of the lighter (L1) and darker (L2) colour; luminance = 0.2126 R + 0.7152 G + 0.0722 B after converting each sRGB channel to linear light. Minimums: normal text 4.5:1; large text 3:1 (24 px, or 18.66 px bold); meaningful graphics and control edges 3:1; the stricter enhanced level is 7:1 and 4.5:1. For every step record the better of white or near-black text and its ratio; a step where neither reaches 4.5:1 cannot carry text. Rough pairing: text steps 700 and darker on 50-100 backgrounds, 800 or darker on 200, white or the lightest step on 500 and darker (verify, since a light brand colour fails white text).

## 2. Type, space, shape, depth, motion

- **Type scale:** base 16 px with a ratio between 1.125 and 1.333 (1.25 is a common choice): xs about 10, sm 13, base 16, lg 20, xl 25, 2xl 31, 3xl 39, 4xl 49, 5xl 61. Define weights (400, 500, 700) and line heights (tight 1.2 for headings, normal 1.5 for body, relaxed 1.7). Use named text styles, not raw sizes. Text must still work when users enlarge it to several times the base.
- **Space:** a 4 px half-step on an 8 px grid (4, 8, 12, 16, 24, 32, 48, 64...); name semantic steps (xs to 3xl) on top. A fixed grid keeps rhythm and makes review fast.
- **Radius:** a short scale (none, small, medium, large, full) that matches the character: tighter for formal products, rounder for friendly ones.
- **Shadow:** three levels (small, medium, large) with a soft low-opacity black; stay within one light direction.
- **Motion:** durations around 120, 200 and 320 ms and one easing curve; respect the user's reduced-motion setting.
- **Layers:** base, sticky, overlay, modal, toast with fixed numbers so nothing needs arbitrary stacking values.

## 3. Naming and format

Name tokens by category-property-variant-state (`color-brand-500`, `color-brand-500-hover`, `space-4`, `radius-md`). Export the same source as JSON (tools), CSS custom properties (any project) and SCSS variables (pre-processed projects). `scripts/design_tokens.py` prints a starter set in all four forms (`references/qa-token-scripts.md`).

## 4. Responsive values

**Breakpoints (mobile first):** about 480, 768, 1024, 1280 px, with the base style designed for the narrowest phone. Check 320, about 375 and 414, 768, 1024, 1280 and a large desktop width, and phone and tablet in both orientations.

**Fluid type:** `font-size: clamp(min, preferred, max)` where preferred = base + scaling factor x viewport width, and scaling factor = (max - min) / (max viewport - min viewport) x 100. Worked example: 16 px at a 320 px viewport to 24 px at 1200 px gives about `clamp(1rem, 0.5rem + 2vw, 1.5rem)`. Typical headings: h1 32 to 64 px, h2 28 to 48, h3 24 to 36, h4 20 to 28, body 16 to 18, small fixed at 14.

**Fluid spacing:** the same clamp idea; for example a card gap of 12 px on phones, 16 on tablets and 16 on desktop, and a section gap of 48, 80 and 120 px.

**Layout:** a 12-column grid with gaps from 16 to 32 px; auto-fit grids with a minimum card width for lists of similar items; container queries when a component's layout depends on its container, not the screen. Dynamic viewport units account for phone browser bars.

## 5. Checks

- Every colour step with text on it has a contrast ratio recorded.
- No raw values in components; everything comes from tokens.
- Dark theme (if it exists) has its own ramp checks; do not invert mechanically.

## How you can tell it worked

- Each token has a name, a value and, for colours, a recorded contrast against the text placed on it.
- Fluid type and spacing show their min, max and viewport range, and were viewed at the narrowest and widest widths.
- Components contain no raw colour, size or timing values.
