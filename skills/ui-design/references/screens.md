# Screens: what they may say, and how to look at them

Two things nobody's assertion covers: whether a screen's sentences are true, and whether it looks right at every width, state and role.
Use it before changing what a screen says, and before a release's visual pass.

## What a screen may claim

- **A label guessed from a session hint may only choose between two names for the same link.** A public header may read a hint to say "Sign in" or "Dashboard"; the guess is never evidence of a session, never shows member data and never changes the destination.
- **An empty state that borrows a populated one inherits its claims.** Borrow typography, never rank, count or badge. A change that makes one surface honest is not finished until every surface saying the same thing has it: look across the gallery, not only the diff.
- **A screen may claim only what its own feed can see, and an imperative is a claim.** A filtered public feed cannot tell no activity from activity it withholds. Promise primacy ("be the first") only where the feed is unfiltered, and keep each claim in one object that every consumer imports; two copies drift.
- **A scope the person picks never hides an alarm outside it.** A view narrowed to one app, project or team names the scope in its heading; global status and every needs-attention count keep counting everything; the scoped screen says what needs attention outside its scope, with a way back to all of it.
- **A sentence about this workspace, plan or resource needs something to check it against.** Ask what the component would need as input to know the sentence is true; if the answer is "nothing, it is a string", it is a statement about the product and belongs where it is unconditionally true. When a release makes a setting the user's to change, search the copy for sentences that were true only because it was not.
- **Sell only what runs.** Every selling or promising surface uses one tested launch list, labels unbuilt items "Coming soon" and keeps them unavailable. Apply the paid-launch check in `/pm:quality-launch` before enabling billing or promoting.
- **A form fills in only what the person told it, or a stated default.** Everything else starts empty, with an example as placeholder. A guessed value that looks real is a claim about the person's own system. No example on a first-run screen names the author's own data; an address is a reserved example domain.
- **A control that screens one field has not screened the row it rides on.** A reader cannot see which fields of a row were judged. For any surface with moderation, classification or review, list every field it renders (attached names and labels included), ask which anything checks, and pin or fix the rest. Key the fix on the field, never on one mode of the control.
- **What a person reads is not the string the test read.** CSS changes rendered text through transforms and line breaking. Assert rendered text, and better, the address the screen actually displays.
- **A stated invariant with no test is a comment; a test that pins a rule has not pinned its call site; a test that pins a phrase has not pinned the claim.** When a component's contract changes, enumerating its callers is the work. Assert the claim, and pin the agreement when two documents carry it.
- **A rename does not make an absence fail; it makes it vacuous.** After any copy or control rename, search the old literal across all tests and re-point each hit at the constant the copy now lives in. Before deleting a failing pin, read what it holds up.
- **A correction can overshoot.** A statement worse than the truth is a different false statement. Check the replacement against the code with the suspicion given to the original.

## What to verify visually

- **Phone floor is 320px**, asserted by geometry, not a picture: at 320, 360 and 390 the page's scroll width equals its client width, stacked order holds, counts and primary controls stay visible. Targets are at least 44px, the primary action sits above the fold, the longest permitted input wraps inside its column (put a 300-character unbroken input on the busiest text surface), and the real keyboard does not cover the primary control.
- **Every lifecycle state and empty state**, in every theme, as every role in one organization and as nobody at all; third-party surfaces included.
- **Header and footer on every page type**, since no one screen's review owns them.
- **Contrast measured, not eyeballed.** Composite transparency onto the real surface first, and never trust a passing number without checking the thing is still visible.
- **Large displays:** any surface read from a distance at 1920px and wider; a page with no maximum width runs edge to edge at 3840.
- **Lists with 0, 1 and 40 rows.** Then an exploratory pass with no list at all.
- **Text and chart marks keep each block's inset floor** (the kit's inset token); no text overlaps text or marks; no text touches images; image geometry and fit preserve the intended content without unintended cropping. Geometry checks find problems that a passed look misses.
- **Custom pages inside vendor components** are measured against built-in pages at every width (see `references/kit-method.md`).

## How you can tell it worked

- Every sentence on a changed screen traces to data the screen is given, and the same state reads the same on every surface that mentions it.
- At 320, 360 and 390 px the page has no horizontal overflow, with the primary control visible.
- Each state, theme and role in the list above has a captured screen reviewed once.
