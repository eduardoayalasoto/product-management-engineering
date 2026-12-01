# Colour, controls, text and layout

The rules every screen satisfies once the kit exists: how colour carries state, what each control means, how text behaves and how layouts hold on a phone.
Use it when building any screen, writing a brief for one, or reviewing a screenshot.

## Colour and state

- **State is form as well as text; colour is never the only carrier.** A status is a word plus a shape, a chip or a changed edge.
- **The accent acts; state colours report; a healthy screen says so in its own colour.** The accent marks what a person can press or has chosen in the content; where they are in the navigation is drawn neutral. A count of zero wears no alarm colour. Before calling a design done, list the most saturated things on the main screen when nothing is wrong and what each says: if they say "press" and "beware", the product cannot feel reassuring. What is neither an action nor a state wears neither: an informational callout is neutral, and the logo is the logo everywhere, never greyed or tinted to show a state.
- **Action and state never share a colour.** On a product that reports health, green answers the product's own question: a green button says "fine" where it means "press". Pick the accent from a hue no state uses.
- **Tints keep their base hue, measured.** Compute the hue of every wash, tint and dark-mode variant of the accent (perceptual colour space, hue angle); one more than about 8 degrees off its base reads as a different colour.
- **Before saturating a state colour, measure what colour-blind people keep.** A chart that separates healthy from warning by hue alone loses the difference for red-green colour blindness; lightness carries it. Compare the lightness contrast of the pair before making a bar "greener".
- **Every summary of one state comes from one function.** Headline, icon, counts, sidebar and row badges restate the same state; computed separately they disagree on one screen. "Never checked" and "checked, no verdict yet" are different words. An all-clear is a claim about every item: each checked and healthy, and paused is paused, never counted as up.

## Controls

- **Each button variant means one thing and keeps it.** The README names the variants; they rank importance: the action a group exists for (at most one per group), a secondary action that does something, and a quiet variant held to an allow-list. Cancel is always the secondary: a quiet Cancel reads as loose text beside boxed buttons. A destructive variant is the secondary's twin in the danger colour, and a destructive confirmation is never the primary. Every enabled variant answers hover with a token tint.
- **A button never changes variant because it is disabled.** The disabled style already makes it look unavailable; swapping to a lighter variant makes the unavailable control look more clickable than the available one. Variant rules are never scoped to the screen root, because a custom page inside a vendor modal renders outside it.
- **The quiet variant creeps; hold it to an allow-list.** Icon-only buttons with an accessible name, and toggles in a panel's own head. A test scans every use in source. Text navigation is a link in the kit's link style or the primary or secondary variant.
- **A plan-gated control is something to press**, so its mark wears the accent, never a warning colour. Pressed, it opens one offer with the plan's own numbers and one way on, landing on a page that opens with the plan and its button, not usage. A limit nothing lifts is a disabled control with the sentence saying why.
- **A choice whose options need explaining is a list, not a segment.** A segmented control fits when option names are the whole story (Light / Dark). Otherwise each option is a label holding a native radio, a name and a sentence, in a fieldset whose legend names the choice; the sentence is announced through the described-by relation, and anything longer goes in a native disclosure, never a tooltip (no touch equivalent). The picked option shows a full border and a filled radio or check, never the primary fill and never a left bar: a left bar means "you are here" or "how bad". Never draw a bar as an inset shadow on a rounded box: it bends at corners and vanishes in forced-colours mode; a severity bar is a clipped pseudo-element.
- **Emulate forced colours** on every selected, current and focused state. Shadows are dropped and backgrounds come from the system; borders, outlines and native controls survive.
- **An icon-only control holds an icon and nothing else.** A fixed 44px square; a visible label put in it prints across its neighbours. A labelled control sizes to its word.
- **Icons within one menu or segmented control are distinct.** Two options with the same icon read as one choice, and a review that judges each row alone passes them. A test fails when two rows carry the same icon markup.
- **A setting keeps its native input**, styled, with a 44px hit area.
- **A secret that is not a password is not a password field.** Password type invites the browser to generate a password. An API key goes in a plain text field with autocomplete and spellcheck off, and once saved is shown masked by the server (last four characters), never put back in the field.
- **The focus ring is set once at the screen root and never removed.** Ambient motion honours the reduced-motion preference with a static fallback.

## Text and content

- **Numbers and addresses are tokens, never prose:** no wrapping, no inherited text transform. An empty state borrows the typography of the populated one, never its rank, count or badge.
- **Text a person typed wraps completely, including a word with no spaces.** The screen root sets inherited overflow-wrap outside any media query; grid and flex text tracks can shrink; no ellipsis, line clamp or hidden tail stands in for the text. No-wrap is allowed only on machine text (fixed action labels, generated counts and dates, the tokens above), each a named selector with its reason. A test walks every declaration, requires the root rule and refuses truncation. The browser check measures the wrapped lines of the longest permitted input.
- **Monospace is for code.** A URL, host name or email address in an input is not code. Keep mono for what a person would paste into a terminal or config.
- **Structure encodes something true.** Number a list only when it is ranked or a real sequence.
- **Flags are images, never emoji**, and mark a real place only.

## Layout and the phone

- **Phone-first for anything public.** 44px targets, the primary action above the fold, the longest permitted input wrapping inside its column, and a maximum width on every screen so nothing runs edge to edge on a wide display. State the supported floor in the README (320px is the accessibility reflow floor) and assert it; never hide horizontal overflow to pass the assertion. Check read text as rendered, not as source.
- **On a phone, the long column gives way, never the state.** A state word never breaks across lines; the column holding a typed address takes the squeeze. Counts go into one strip, not a 2 x 2 grid of large numbers, and a short page does not stretch fixed chrome to fill the screen.
- **A shell's "auto 1fr" rows give the flexible row to whatever comes second.** A second bar takes that row and stretches; nest the bar inside the content row.
- **"Are the borders clear?" is usually about depth and grouping.** Measure the hairline before darkening it. Count containers and surface styles: mixed tiles, cards and panels read as clutter. One stat strip beats five tiles; one panel of rows beats three cards; settings read best as label-left, control-right rows.

## How you can tell it worked

- The loudest colours on a healthy main screen say neither "press" nor "beware", and a zero count wears no alarm colour.
- No disabled control changes variant; no text control wears the quiet variant outside the allow-list.
- A 300-character unbroken input on the busiest text surface wraps inside its column at the phone floor with no horizontal scroll.
