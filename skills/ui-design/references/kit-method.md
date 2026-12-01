# Kit method

The rules for the design kit: tokens, themes, the cascade and primitives. "The kit" is the product's tokens, primitives and README; "the design stage" is where the product first chooses its look, before screens are built.
Use it when writing or changing a kit, or reviewing whether screens compose it.

## What binds

- **Keeping a brand's colours does not inherit a design system.** A decision that the look stays still runs the kit stage. The floor: a type scale with line heights and weights, a spacing scale, at least two radii, an elevation scale, motion durations and easing, a layering (z-index) scale, control heights, and an icon set with sizes and stroke. Each value is a token, and a test asserts every required token name exists in every set.
- **Compose, never invent.** If a screen needs something the kit lacks, add a modifier to an existing primitive and use it. A one-off style in a screen is a bug: the second screen that needs it will not find it.
- **The tokens file is the only place a raw value may appear.** Primitives are built from tokens only, and a test refuses any colour literal in them. A stated invariant with no test is a comment. Exceptions are surfaces that cannot read the style language (browser theme metadata, generated images, a standalone icon file). List each in the README; a literal that mirrors a token is pinned by a test against it.
- **Static specimen pages are the contract.** Every primitive and every screen drawn with fixture data opens in a browser with no build, server or keys, and the app composes from the same kit.
- **How the app consumes the kit.** Tokens are imported once at the root and feed the framework theme; utilities resolve to token variables, never literals; a raw colour in a component is a review failure. Each primitive becomes a component of the same name, and screens compose components, not raw classes. Specimens are the reference for markup and copy, not code to port.

## Theme

- **One palette or two, decided at the design stage.** Two sets mean the theme attribute is rendered on the server from a first-party cookie, so the first paint is already right, and a contrast test parses the tokens and checks every stated floor for every set, with control edges composited onto their real surface before the 3:1 check. One set skips the second palette, not the test.
- **When no cookie means "follow the device", the server cannot know which palette shows.** The non-default set is then written twice (under the explicit theme attribute and inside the device-preference media query), and the token test parses each block on its own and asserts both declare the same names and values. Splitting the file at the first selector lumps both blocks together, so a value edited in one passes every test and shows a different palette depending on how the reader arrived. Every theme-dependent mark (logo variant, toggle icons) ships both variants and switches in style rules for all three states; a toggle with no stored choice reads the device preference before flipping.
- **Some surfaces never follow the theme.** Anything a camera must read keeps identical paper and ink in every set; anything shown to a room on a shared display pins one set. Name them in the README.

## The cascade and primitives

- **Resets at zero specificity.** Write `:where(.screen button)`, never `.screen button`: a tag-scoped reset outranks every single-class rule, restyles every third party inside its scope and fails by element type, which is why nobody sees it. Test: the same kit class on a button and a link computes equal styles.
- **The kit styles only the elements it was asked for.** When a page brings an element no screen used (ordered list, table, definition list, code block), search the kit for its selector first. If missing, the global reset draws it, and nothing goes red because the words are still right. Add the rule beside its sibling and pin the pair against each other in a test.
- **One native top-layer primitive** for dialogs and popovers, with an undismissable state that refuses accidental dismissal (Escape, backdrop, a vendor's key handler); each call site says its reason. A secret the server shows once keeps its close button, and the first press warns that closing loses it. Destructive actions confirm first. Initial focus uses the native autofocus attribute, set before the dialog opens. Every dialog has a close button in its head (icon-only, with an accessible name, disabled while a save is in flight), not only Cancel in the footer.
- **A vendor's menu inside a modal renders inside it.** A menu attached to the page body opens beneath the dialog's top layer, over an inert page, so nobody can reach it. Give the vendor the dialog as its attach point.
- **The primitive restores what the framework's reset removes.** A modal dialog is centred only by the browser's automatic margin, which resets zero out; it also inherits text styles from its trigger, so the class resets alignment, wrapping, size, weight and line height. A popover carries no author display value (layout goes on an inner wrapper), or it never hides when closed. A test pins these declarations. A scroll box holding a table with visually hidden headers is positioned, or the hidden headers widen the page.
- **A grid stretches what it holds.** A lone button placed straight in a grid fills its track; actions sit in a row primitive. A tag-scoped container rule can outrank the row class inside it.
- **A column sized in character units is sized for one font.** The unit is the width of one digit in that font, so a typeface change resizes every such column. On a face change, search for the unit, re-measure against the widest string at every size, and write the measurement beside the value.
- **Shared chrome is written once.** Header and footer come from one component or template. A static site without templating keeps one canonical copy and a test holding each page's copy to it. Hand-copied chrome drifts one page at a time, and no screen's review owns it.

## Vendor-supplied surfaces

Third-party widgets (sign-in, billing, organization settings) wear the tokens through their appearance interface and are measured on the rendered page, because which elements a vendor paints text with is not derivable from its docs.

- **Alias token names the vendor also uses.** A kit token sharing a name with a vendor's own custom property refers to itself inside the vendor's scope and can render transparent.
- **Give a vendor that fades a colour the full-strength colour.** Vendors often draw borders at a small percentage of the border colour, so the kit's edge token fades twice and nearly vanishes. Hold vendor control edges to the 3:1 floor on the rendered page, in each mode; invert a dark logo in dark mode.
- **A surface that changes form with its settings is measured in every form.** A switch in the vendor's dashboard changes the live page without a deploy (for example social sign-in buttons as blocks for one or two providers and as an icon row from three). Force each form in a test and hold every override to all of them.
- **A custom page inside a vendor component takes the vendor's layout.** Measure title row, dividers, label column and stacking breakpoints against built-in pages at every width, compose the kit inside the sections, and capture it beside a built-in page.

## How you can tell it worked

- A test fails when a colour literal appears outside the tokens file, when a required token is missing in any set, or when the two copies of the non-default theme differ.
- The same kit class on a button and on a link computes equal styles.
- A new element type (list, table, code block) has a kit rule pinned beside its sibling.
