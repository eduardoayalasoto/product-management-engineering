---
name: ui-design
description: "Use when a product's screens, mocks, prototypes or interface specs are being defined, built or judged: mapping user jobs to screens, setting a design system (tokens, primitives), specifying states and copy, reviewing a built UI with its owner, or running visual checks before a release. Gives the PM the rules a builder must follow, what a screen may claim, and a review procedure that turns taste into decisions with evidence."
---

# UI design

A PM does not draw the interface, but decides what each screen is for, what it may say, and whether the result is good enough to ship. This skill holds the rules a screen builder (human or AI agent) follows, how to specify a screen, and how to judge the result. Reading only part of the method leaves already-known mistakes open to repeat.

## What binds, in order

1. **Written rules live with the owner.** Record taste decisions and their precedence in the product's design notes. Put each visual question to the owner as specimens built in the product's real tokens, side by side, never described in words. `references/review.md` sorts a fix from an owner's call.
2. **Apply the method to every kit and screen.** Read `references/kit-method.md` and `references/controls-and-content.md`. A mock or prototype is high fidelity too: compose the product's kit instead of imitating it, and check a screenshot against the method before the owner sees it. A product departs from a rule only by the owner's decision, recorded with the reason.
3. **Keep the kit in three artifacts and compose every screen from it.** Tokens (every raw value: colour, type, space, radius, duration), primitives built from tokens only, and a kit README: the product's own design document with its direction, palette, type, layout and button roles, each with its reason, and every departure from the method. With no provided design system, start the kit at the design stage, before the first app screen. Screens compose the kit; a screen never invents a style.
4. **Take outside suggestions only through the kit.** Style guides, catalogues and generators advise; a suggestion reaches a screen only as a token or primitive, recorded in the README. Where an outside guide disagrees with the method, the method wins. `references/checklists.md` holds the checklists that work without installing anything.

## Before any screen: the jobs map

Map the user's jobs before drawing a screen. One row per job: **the job in the user's words → its screen → the screen's one question → its primary action.** Put the map in the proposal and in every brief that adds screens. A screen with no job is cut; a job with no screen is a gap.

- **Data rules stay out of the copy.** The brief lists them (how records are split, sampled, versioned or locked); a screen shows each only as an outcome in plain words ("12 items wait for your review"), never the table or the method's own vocabulary.
- **When replacing a tool the owner knows, start from its structure.** Generalize it and justify every departure in the kit README.
- **Example data fills every screen and every tab.** Show empty states on purpose beside it, so a click-through never meets an empty screen.

## Specifying a screen (what the PM writes)

| Field | Content |
|---|---|
| Job and one question | From the jobs map; the largest block answers the question |
| Primary action | At most one per group of actions |
| States | Loading, empty (first use, no results, filtered out, no permission), error, partial, success, for every block |
| Roles | What each role sees, including nobody signed in |
| Copy | Plain words of the trade; every sentence traceable to data the screen is given |
| Widths and themes | Phone floor, desktop, and each theme that exists |
| Accessibility | Keyboard order, focus, contrast floors, announced changes |

## Checks by stage

- **At the end of each stage**, look at running screens at phone and desktop widths and in both themes when two exist. The builder never substitutes for this exploratory look.
- **For routine edits**, check rendered screens, affected roles and states, accessibility, and any claim about data or payment against `references/screens.md`.
- **For new or materially changed journeys and kit changes**, run the newcomer walkthrough, the screenshot critique and the scored audit (`references/review.md`, `references/audit-and-hardening.md`). Fix P0 and P1 findings before the stage's review and owner preview. The owner judges the look at the preview.

## Owner preferences are written down, not assumed

Record your own standing preferences in the kit README or your working instructions, in your words, with the date. Until you do, a preference an example mentions is one person's taste, not a rule. Typical entries: whether weight (bold) may repeat a signal colour already gives; corner radius of buttons versus tags; the target feel for status products (calm and reassuring: a healthy screen says so in its own colour and nothing says "press" or "beware" louder).

## References

| File | Use it when |
|---|---|
| `references/kit-method.md` | writing or changing a kit; themes, the cascade, primitives, vendor-supplied surfaces |
| `references/controls-and-content.md` | colour and state, buttons and forms, text, layout and phone |
| `references/screens.md` | changing what a screen says; before a release |
| `references/review.md` | the owner judges the look; a release's visual pass |
| `references/checklists.md` | choosing direction and designing work screens, forms, navigation, charts and states without outside tools |
| `references/audit-and-hardening.md` | the screenshot critique, scored audit, hardening and polish before a release |
| `references/design-qa.md` | gating a built screen before it is called done: unfinished work, required states, measured accessibility checks and the sign-off |
| `references/design-tokens.md` | deriving colour ramps, type, space and motion tokens from one brand colour, contrast math, and fluid responsive values |
| `references/component-handoff.md` | levels, naming, documentation and release checks for components; handing tokens to builders; versioning changes |
| `references/usability-and-accessibility-practice.md` | device-neutral accessibility and ergonomics practice, and a 100-point audit scorecard |
| `references/qa-token-scripts.md` | running the finish lint, state matrix check, rendered audit, contrast check or token generator |
| `references/guidance-sources.md` | outside style guides, catalogs or audit tools propose something, sources disagree, or you decide whether to install design tooling |
| `references/accessibility-and-charts.md` | the quick accessibility pass, drawing a chart or KPI row, utility-class hygiene, retheming a product with hard-coded colors |
| `references/scripts.md` | measuring contrast and hue drift with `scripts/color.py` |

Related: `/pm:quality-launch` (release gate), `/pm:definition` (requirements a screen answers), `/pm:analytics` (charts and metrics shown on screens), `/pm:legal-privacy` (what a screen may promise about data).

## When something is learned

Record lessons true for any product in the team's shared guidance, with date and what happened, named by kind of product. Keep lessons true only for one product in its kit README. Hold a rule with a test where one can be written: a rule only in a report is gone by the next product.

## How you can tell it worked

- Every screen answers a mapped job, and every raw style value comes from the tokens.
- Changed screens passed the rendered check at phone and desktop width; new journeys passed the walkthrough and critique with no open P0 or P1.
- The owner approved the look from specimens, and each decision (including a no) has its reason recorded.
