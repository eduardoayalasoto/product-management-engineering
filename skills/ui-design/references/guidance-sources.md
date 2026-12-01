# Outside design guidance: which source leads, where they disagree, what to keep out

Purpose: use style guides, catalogs, audit tools and chart methods without letting any of them become a second design system. The kit binds and outside guidance advises; this file says which kind of source leads at each stage and how to settle disagreements.

Use it when: an agent or reviewer proposes something from an outside source, two sources disagree, or you decide whether to install design tooling. The distilled checklists that make these sources unnecessary are in `references/checklists.md`.

**Over all of them:** a suggestion reaches code only as a token or a primitive in the kit, recorded in the kit README. Where a source disagrees with the method (`references/kit-method.md`, `references/controls-and-content.md`), the method wins. Re-read a source before relying on a detail that matters: they change often.

## Which kind of source leads, stage by stage

| Stage | Leads | Take | Keep out |
|---|---|---|---|
| The jobs, before any screen | The jobs map (`/pm:ui-design`, before any screen) | The jobs map; data rules kept out of the copy | A screen per table |
| Direction: no look yet, the look is the problem, a public page that must persuade | A design-direction brief (`references/checklists.md`, Direction) | A direction grounded in the subject; a plan (palette, type, layout, principles) checked against generated-design defaults before building | A new direction per screen; once one is picked it stops leading |
| A choice between options (palette, font pairing, chart type, a stack's convention) | A searchable catalog | Candidates to choose from; the pick goes into the kit by hand | Persisted design-system files and installers: a second design system beside the kit |
| The kit | The method | Tokens and primitives that satisfy every method rule, each held by a test where one can be written | Anything a source proposes that the method forbids |
| Screens people work in (dashboards, admin, tables, settings) | The app-screen checklist | The screen's one question and face; every block's empty, zero, loading and error state; color only on data, status and the one primary action; the screenshot critique, three rounds at most | A marketing-page system's palette and type when a kit exists |
| Charts | The chart method (`references/accessibility-and-charts.md`) | Form first, color last; a palette validator; one axis; hover by default | State colors reused as series colors |
| What a screen says | `references/screens.md`, what a screen may claim | Sentences only as true as what the renderer is handed; one function for every summary of a state | |
| Before it ships | `references/screens.md`, what to verify visually, then the audit | Every width, state, theme and role; the accessibility quick pass; the scored audit, hardening and polish | A native-app pre-delivery checklist for web work; commands that write their own design documents; redesign through an audit tool |
| The owner judges the look | `references/review.md` | Measured claims, before and after specimens in real tokens, fixes split from the owner's calls | Opinions without numbers |
| A page published for a person to read, not a product screen | The platform's page-design guidance | Its page contract and both themes | |

An artifact that mocks a product screen still loads and composes the product's kit and satisfies the method.

## Where sources disagree, and the side this skill takes

| Question | They say | This skill |
|---|---|---|
| Glass | A catalog recommends it for software products; two others ban it | No |
| Color in the chrome | One: on data and status, never a saturated sidebar; another's app mode allows a colored rail | Neutral chrome; the accent acts (method) |
| Truncation | All three offer an ellipsis or line clamp | Refused: text a person typed wraps, and the kit test refuses truncation |
| Dark neutrals | One: true neutral; another: always tinted | The kit decides, measured with `scripts/color.py`, recorded in the kit README |
| Fonts | One flags the most common sans families; another defaults to one | The kit decides; choose deliberately |
| Illustration | One wants it in empty states; another bans it | The owner decides from specimens in the kit; real illustration or none |
| Step numbers | One bans index numbers | Allowed for a real sequence or rank, never decoration |
| Loading | One allows shimmer; another does not | Placeholders at real size with no layout shift (all agree); shimmer is taste and honors reduced motion if used |
| Widths | Each names its own widths | The product's capture and assertion widths (`references/screens.md`); theirs are advice |
| Severity | Three different scales | P0 to P3 for design findings (`references/audit-and-hardening.md`); code keeps the review's own |
| Weight as emphasis | Used for hierarchy | Hierarchy yes, never a second signal for state (record the owner's preference) |

## What to keep out of a product when adopting outside tooling

- **Hooks and installers that write into the repository or the agent's settings.** Edit and stop hooks can run independently of tool approval, and a launcher may download a binary on first use. That is the owner's call on each machine, never a repository default.
- **A second design system:** files such as a persisted master design document, a root design file, a per-tool configuration folder, or a copied token vocabulary. Take a useful choice into the kit and stop there.
- **Network and telemetry:** a design-roll service called on every new design, telemetry on unless opted out, a live mode that runs a script in a shell.
- **Plugins that install every skill in their repository,** including ones that write brand documents, download stock images, call external image generators or ship unrelated scripts. Use only the one skill needed.
- **Configuration that starts services at an unpinned version** (browser automation or inspector servers): a catalog lookup needs none of them.
- **Generated palettes in raw hex** and generic product profiles: a profile can map a whole category to a style the method bans or default an assistant product to one violet. Treat a palette as a candidate to measure, never a decision.
- **Truncation recipes,** an allowance for a colored rail or header, and monospace worn as a costume. The method refuses them.
- **Rules scoped to native mobile apps** applied to web work.

Without any of these tools, design from the method, the direction brief and the checklists: they are the audit.

## How a product gets guidance

- Enable a direction brief in the product's committed settings only if it loads without an install step; do not register a third-party marketplace for every checkout.
- Install third-party collections per machine from their own instructions and use them when present; do not vendor them into the repository.
- Chart and page-design guidance that ships with the assistant needs no install; a builder outside that assistant never sees it, so write the chart rules the product needs into the kit README.

## How you can tell it worked

- Every outside suggestion on a screen traces to a token or primitive in the kit README, not to a one-off style.
- No tooling files or hooks from outside sources were added to the repository without the owner's decision.
- A disagreement between sources was settled by this table or by a recorded owner decision.
