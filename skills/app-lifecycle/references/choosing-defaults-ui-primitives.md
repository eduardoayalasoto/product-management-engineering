# Choosing defaults: dialogs, popovers and theme

Purpose: Two default choices about the browser surface: one native top-layer primitive for dialogs and popovers, and a theme read from a first-party cookie on the server.

Use it when you build a dialog, popover or theme switch, or want to deviate from those defaults. The first half of the defaults and the rules for reopening are in `references/choosing-defaults.md`.

## One native top-layer primitive for dialogs and popovers

Use the platform's dialog opened modally, and the platform's auto popover. Destructive actions confirm first, and a dialog whose server action is in flight refuses every dismissal.

- Name the refusal for what it does (undismissable), not for one reason: a secret the server shows once refuses accidental dismissal (Escape, backdrop and a vendor's key handler), and each call site says its own reason in a comment.
- Every dialog has a close button in its head, disabled while a server action is in flight. For a shown-once secret not yet copied, the first press shows an inline warning that closing loses it; a second press discards it and closes. Test those paths as well as the accidental dismissals.
- "Close prevented" attributes only stop your own dialog while nothing else owns a layer above it. Opening modally moves the dialog into the top layer, not in the DOM tree, so a dialog rendered inside a vendor's overlay still sends every bubbling key through the vendor's handlers before your cancel handler runs. An open modal dialog therefore takes Escape on the window in the capture phase, ahead of any vendor listener on the document, and stops it there (immediate propagation); only an undismissable one also prevents the default, so a plain confirmation still closes while the vendor behind it does not.
- Test a refusal from the deepest place the component is really rendered, not in isolation. Kit mechanics (initial focus, margins and text styles a reset removes) belong to `/pm:ui-design`.

Reason: focus, Escape and inertness belong to the browser; a write that cannot be recalled must not look cancelled. Receipt: one Escape on a dialog holding an API token shown once, inside the provider's organization modal, closed the modal and destroyed the secret. Reopen: never.

## Theme is a first-party cookie read on the server

Two token sets under a theme attribute on the root element; color-scheme and theme color rendered rather than corrected after paint; the browser harness pins one color scheme and says why. A unit test parses the tokens file to enforce contrast floors for both sets (and, when an absent cookie follows the device, asserts the duplicated media-query block equals its explicit twin); a second test refuses any color literal in the kit's stylesheet.

Reason: no inline script, no hydration mismatch, no consent surface. Reopen: a product with one palette skips the second set, not the tests.

## How you can tell it worked

- An in-flight dialog refuses every dismissal and a shown-once secret warns before closing, tested from the deepest place the component renders.
- No color literal exists in the kit's stylesheet, and contrast floors are tested for every token set.
- The theme renders on the server with no inline script and no hydration mismatch.
