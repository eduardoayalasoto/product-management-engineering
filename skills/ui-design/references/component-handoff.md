# Components, documentation and developer handoff

Purpose: organize components by level, document each one the same way, hand tokens and components to builders, and version the system without surprising its users.
Use it when: defining a component library, writing component documentation, or handing a design system to the team that builds it. Tokens: `references/design-tokens.md`; kit structure: `references/kit-method.md`.

## 1. Component levels

| Level | Examples | Rule |
|---|---|---|
| Basic elements | Button, input, icon, label, badge | One job, tokens only, all states |
| Combinations | Form field, search bar, card, list item | Compose basic elements; no new raw values |
| Sections | Header, footer, data table, dialog | Own layout and behavior |
| Page templates | Dashboard layout, sign-in layout | Arrange sections; no business content |

Map tokens to components: a button uses colour, size, border, shadow and type tokens; an input uses colour, size, border and space; a card uses colour, border, shadow and space; a dialog uses colour, shadow, space, layer and motion.

**Variants.** Sizes (for example small 32 px high, medium 40, large 48, with padding and type size per size); colours or roles (primary, secondary, ghost); states (default, hover, active, focus, disabled, busy, error). Every component implements all its sizes, variants and states before release.

## 2. Naming

| Thing | Pattern | Example |
|---|---|---|
| Token | category-property-variant-state | `color-brand-500-hover` |
| Component | PascalCase; variant as suffix | `Button`, `ButtonGhost` |
| Style class | block__element--modifier | `button__icon--loading` |
| Folder per component | component, styles, tests, examples, types, one export file | one folder, one entry point |

## 3. Component documentation

For each component write: name and one-line purpose; when to use and when not; a minimal usage example; the options (name, type, default, description); the variants with a small picture or example each; the states; accessibility (semantic element, labels, keyboard behavior, focus, announcements); the tokens used; and known limits.

## 4. Release checklist for a component

- All sizes, variants and states built.
- Keyboard operable; visible focus; works with a screen reader.
- Uses only tokens, with no hard-coded values.
- Types or option definitions complete; examples for every variant; tests pass; documentation complete.
- Accessibility: correct semantic element, ARIA only where needed, contrast at the minimum or better, target size at least 24 px (44 px for touch-first).
- Passes the finish gate (`references/design-qa.md`).

## 5. Handoff

**Formats:** JSON for tools and scripts; CSS custom properties for any project; SCSS variables for pre-processed projects. Integration patterns: import the stylesheet of variables once at the root; expose a theme object to the code that styles components; feed the same values to the utility-class configuration. A design tool can import the JSON through a token plug-in so styles stay in sync.

**Checklist**
- Token files added to the project; build pipeline configured; variables imported at the root; changes reload during development.
- Design tool updated with the tokens; component library aligned with the design files; a component workshop or catalog page exists with a story for every variant.
- Validation: colours render as designed; type scales properly; spacing matches; breakpoints work; dark theme tokens if a dark theme exists.

**Deliverables:** token files in each format; a short readme with usage; a changelog of token versions; the component documentation.

## 6. Versioning

Keep a version and a changelog in the token file's metadata.

| Change | Version step | Migration |
|---|---|---|
| Add a token | Patch (1.0.x) | None |
| Change a token value | Minor (1.x.0) | Optional |
| Rename or remove a token | Major (x.0.0) | Required, with a mapping from old to new |

Announce major changes before they land, keep the old name working for one release where possible, and record each change in the changelog.

## How you can tell it worked

- Each component has the same documentation fields, and every variant and state has an example.
- Builders can import tokens in their format without hand-copying values.
- Every change to a token name or value is in the changelog with the matching version step.
