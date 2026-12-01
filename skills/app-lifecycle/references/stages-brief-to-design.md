# Stages 0 to 2 in detail: brief, screen options, design

Purpose: The first three stages: a product section and brief with the shape declared, optional screen options, and the design kit and artboards.

Use it when you start a product or review one of its first three stages. Sample-data screens and setup are in `references/stages-sample-screens-and-setup.md`. Where an example names a product's nouns, read your own.

## 0. Brief (optional)

**Produces.** The product section of the agent instructions (short, because every session reads it) with the shape declared, plus the brief behind it: segments, value propositions, jobs to be done, use cases. Whatever the idea leaves open becomes an **open entry** in the decision log. No code, no design, no environment file.

**Done when.** The product section and the brief describe the product in words the owner agrees with, the shape is declared, and every open question is an open entry.

- Ask what you need first; then write, stop and list the open entries. The idea is a few sentences: who it is for, what they do with it, what they get.
- If the owner already accepted a proposal and said go on every suggestion, write instead and list what you decided as provisional entries for one read.
- Where the idea does not settle something, do not guess. A guess written into the brief reads as a decision; record an open entry with the options you see.
- Declare the shape (`references/product-shapes.md`). Segment, value-curve and value-proposition work (`/pm:strategy`, `/pm:definition`) can sharpen a draft; what it produces is a draft the owner confirms.
- The strategy stays a stub until the owner confirms one (`references/decision-log-and-strategy.md`).

Skip it when the product section and brief exist, or a workshop hands you the product. Templates: `references/product-section-and-brief.md`.

## 1. Screen options (optional)

**Produces.** Open product and UX options drawn on screens in one self-contained page, with picks recorded in the decision log.

**Done when.** Each covered decision has a pick; the product section and brief agree with the picks.

- Keep an options panel in the page: every open decision a screen can show, plus choices found while drawing it, each with a recommendation. The owner picks on the page or in chat; each pick goes into the page's file and the log in the same turn.
- Show the behaviour a screen hides. Where relevant, add an actor-permissions panel (who may do what, what is refused). For embedded agents show each agent's card and the screen its person clicks: what it reads, what it may do, what waits for a click, what is refused (`/pm:ai-in-product`).
- Screenshot and check the page under `/pm:ui-design` before the owner sees it. Record each pick with its options, reason and reopen trigger.
- Keep the screens high fidelity, using the kit's CSS or tokens, so the next stage builds the kit from the picks.

Skip it when an accepted proposal settled the options or no open choice needs a screen.

## 2. Design

**Produces.** The jobs map (each job in the user's words, its screen, that screen's one question and primary action); the kit (tokens, primitives, and a README saying what it holds and why); artboards for the first screens, kept in the repository. Either two directions to pick from or an existing design adopted. No code, database or environment file.

**Done when.** The owner picked or adopted a direction; the kit, README and artboards are in the repository; every agent that builds screens loads the `/pm:ui-design` method (no private copy in the repository); every raw value lives in the tokens and none in the kit's stylesheet, held by a token-name test before any app screen exists.

- Start from the jobs map; a screen with no job is cut. If the product replaces a known tool, start from that tool's structure.
- Only the owner can skip or defer design. A plan that runs setup first still keeps design before any app screen; record any exception and what brings design back. A skipped design stage with no return trigger produced layout bugs the owner found by clicking through.
- Design the first two screens with their empty states: the member's main screen (desktop) and the public's, if any (phone).
- Show two genuinely different directions as specimens on one page, each with what it optimizes and its trade-off. Stop; a single letter from the owner is enough.
- Decide theming with the direction: one palette or two token sets. The browser harness pins one color scheme and contrast floors are tested for every set.
- After the pick: build the kit, rebuild the two screens from it, keep the artboards, commit, stop again. Layout, copy, type, color and kit contents are the agent's to propose; use real copy, an icon set, phone first.
- To match something that exists, extract its colors, type, spacing, radii and motion as tokens and its layout as primitives, and say in the README what came from where. Where the source breaks a method rule (a contrast floor, a raw value), keep the rule and state what you changed.

## How you can tell it worked

- Each stage matches its produces and done-when lines with evidence, not a status line.
- No code, database or environment file exists before the design stage is done or its skip is recorded.
- The decision log shows a pick or an open entry for every question stages 0 and 1 raised.
