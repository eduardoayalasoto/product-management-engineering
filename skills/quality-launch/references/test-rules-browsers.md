# Test rules learned from defects: browsers, layout and same-origin checks

Purpose: the rules that stop a browser suite from passing against a layout it cannot see or a header set no real browser sends.

Use it when: you assert layout, measure a viewport, wait on a form or a list, or test a same-origin check. Server, environment and generated-file rules are in `references/test-rules-environment.md`.

## Browsers and layout

- **A DOM assertion cannot see a layout.** A dead responsive rule leaves "visible" green, a simulated DOM has no layout engine (its rectangles are zero), so claims about layout need geometry (same left edge, stacked order, scroll width equals client width) and a person looking.
- **A modal dialog is centered only by the browser's automatic margin, which a reset stylesheet zeroes, and it inherits text styles from where its button sits.** The kit's dialog primitive restores both and a unit test pins the declarations. A screen-reader-only element is absolutely positioned and escapes a table's scroll box unless the box is positioned. Check a new dialog or table at phone width by measuring the page's scroll width and the dialog's box, not by eye.
- **Read geometry in one layout:** collect every rectangle in one evaluation, retry the whole reading with polling, and sort by position rather than assuming document order is visual order.
- **A phone-sized screenshot is not a phone-sized viewport.** A desktop browser refuses windows below about 548 px: a window-size flag renders wider and crops. Set the viewport (runner option, protocol override or an iframe of exact width) and assert the scroll width against it.
- **A test that reloads on an optimistic state cancels the write it meant to check.** Wait for the server's response, not the pixels. A form field can exist before the thing behind it happened (a verification-code box renders while the code is still sent): wait for the call. After every navigation in the authenticated suite wait for the identity provider's client script before the first action.
- **Find a container that can hold its own kind by structure, not by descent.** Nest a second instance (a disclosure in a disclosure) and every helper that found the first by descent now matches two elements; strict mode then fails journeys unrelated to the change. Write the path out. A reading review cannot see this.
- **When a change alters what a polled list shows, search for the waits, not the actors:** every test with a long timeout on that list's rows, including tests that seed it directly.

## Same-origin checks

A same-origin check must survive the headers a real browser sends. A page with no-referrer policy, or a sandboxed frame, posts with an opaque origin even from a same-origin form, so an origin-equals-host check refuses every real user while a unit test with a tidy origin stays green. Read the fetch-metadata site header first (set whatever the referrer policy; cross-site for a form another site submits) and fall back to the origin header only when no fetch metadata is sent. Test with the header set captured from the deployed app: opaque origin with same-origin passes, opaque origin with cross-site is refused, origin decides alone only when the metadata header is absent.

## How you can tell it worked

- Layout claims have a geometry assertion and a captured image a person opened.
- Geometry was read in one layout and the viewport was set, not the window size.
- The same-origin check passes with the header set captured from the deployed app.
