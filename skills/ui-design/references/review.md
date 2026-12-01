# Reviewing a built product's look

How to run the full visual checks and the owner's look review so the result is decisions, not opinions.
Use it when the owner judges the look ("okay but not stunning", a product they admire, a question about borders, buttons or colour), and before a release's visual pass.

## Full phase visual checks

Run the newcomer walkthrough, the rendered-screen pass (`references/screens.md`), the screenshot critique and the scored audit (`references/audit-and-hardening.md`). Critique at 1440, 768 and 390 px, three rounds at most.

### The newcomer walkthrough

Give a fresh reviewer (a new session with no context, or a person new to the domain) only the ordered screenshots and the user's job. Never give the brief or the code. Ask the same questions for every screen: what is it for, what would you press next, what is unclear? Fix any screen it cannot explain or next step it cannot find. Capture every route and dialog at 1280 and 390 px; crop pages taller than about 3,000 px into ordered parts without downscaling. Use development test sessions for sign-in.

## The owner's look review

- Every claim is measured.
- Every recommendation comes with a before/after built from the product's real tokens.
- Every change is sorted: **a fix** (an inconsistency, or a breach of the method or kit; gets built) or **the owner's call** (taste, or a change to a written rule; waits). That split lets an owner answer seven questions in one message instead of one conversation per adjective.

## First: does every builder load the method?

Check that every agent or person building screens works from the current method, not a stale pasted copy or a link nobody opens. A design README that says the method "applies unchanged" and points elsewhere is how a rule such as "Cancel is always the secondary" is still broken in five places. Sort what a stale copy says that the method does not (product lessons to the README, owner preferences to their notes, general lessons to the shared guidance), then delete the copy.

## The procedure

1. **Answer the owner's questions first, in their words.** Quote each. Give a one-sentence verdict, the evidence, and the change as location, before then after.
2. **Capture every main screen:** light and dark, 1440 and 390 px, healthy state and a problem state, plus close-ups of components in question. Data-dependent states come from the real components on a temporary local route with fake data. Never write to shared test accounts or the owner's workspaces to stage a screenshot.
3. **Measure, do not describe.** Sample pixels from the owner's reference screenshots; compute hue, chroma, lightness and contrast for every colour in question; when the admired product is open source, read its theme and component source for the exact recipe. The session presenting the review recomputes the headline numbers itself, whoever wrote the report.
4. **Count the colours of a healthy day.** List the most saturated things on the main screen when nothing is wrong and what each says. If the loudest say "press" and "beware", the product cannot feel reassuring, however good its parts. This one count often explains "okay but not stunning".
5. **Run every rule** in `references/kit-method.md` and `references/controls-and-content.md` against screenshots and code, and every check in `references/screens.md`. Past reviews caught: tints drifted off the accent's hue; the accent on the current nav item; alarm icons at zero; borderless Cancels; a left bar drawn as an inset shadow; flag emoji; monospace URLs; twelve boxes in three styles; summaries of one state computed in several places.
6. **Build a specimen for every recommendation:** before and after, side by side, in real token values, each scoped (own class prefix and variables) so a set assembles into one page. Share that page where the owner can open it on a phone. Specimens decide faster than prose.
7. **Sort fixes from owner's calls.** Test: does the change contradict something written, or is it taste? Either way, it is the owner's call. Give each a recommendation (do it, try it, don't) and what it goes against; ask for answers in one message, by number.
8. **Build the fixes and hold each rule with a test** where one can be written (a source scan, a pinned pair in the token test). A rule for this product goes in its README; a general one goes to the shared guidance with its date.
9. **Review the change independently**, like any code. Presentation changes misstate state: a new green mark beside an all-clear headline showed for an item not yet checked, and two more rounds found two more sentences disagreeing. When a change touches one sentence about state, audit every sentence on that screen about the same state.
10. **Record every owner decision, including a no, with its reason**, in the decision log and, for preferences, in the README or the owner's notes. A rejected recommendation without its reason comes back next review.

## The report

1. The short version: the diagnosis in a paragraph.
2. The owner's questions, each with verdict, evidence, change and specimen.
3. A comparison table: where the reference does better, where we do, what does not apply.
4. Further recommendations, ranked by impact on what the owner said, each with effort and risk to the written rules.
5. Owner decisions in one table: the change, what it conflicts with, the recommendation.
6. What could not be checked, and why.
7. Sources, marking which were verified first-hand.

Put specimens together in one rendered page and screenshots in a folder named `<screen>-<light|dark>-<desktop|phone>`.

## Delegating it

Use the strongest available reviewer: this is judgement work. Give it the owner's screenshots, the repository, the design README, the questions in the owner's words, a read-only running instance, and the no-writes rule for shared data. The coordinator verifies key numbers, builds the owner-facing page, delegates fixes as a separate build and runs the independent review on it.

## How you can tell it worked

- Every owner question has a quoted verdict with evidence and a before/after specimen.
- Each change is labelled fix or owner's call, and every owner decision has its reason recorded.
- The headline numbers were recomputed by the presenting session, not copied from the report.
