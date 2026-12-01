# Third-party surfaces, API contracts and link previews

Purpose: test what the product does not fully render itself the way the outside world sees it, never the way the source describes it. Three kinds: a vendor's components and responses inside the product, a contract another service defines, and what a crawler or link unfurler makes of a page without running it.

Use it when: you test sign-in or billing components you do not own, fake a vendor response, parse a contract, or ship pages that appear in link previews, search results or tabs.

## A vendor's elements

- **Measure a vendor's element keys, state classes and painted surfaces from the rendered page,** never infer them from types, documentation or names. Locators must account for live counts, actual tabs and readiness conditions. Composite transparency before comparing colors; resolve color through the browser; poll past transitions. Scope contrast floors to what you set, not a vendor's own muted text. "Certified and invisible" is not a fix: make sure the active affordance survives a repaint.
- **A vendor's response shape is whatever it actually sends,** captured from a real call, never the shape its types or documentation suggest. A drill on development with the vendor's real test flow (a test-card checkout, a real webhook) finds what a fake cannot, and the fake is then rebuilt from what the drill saw. (A test checkout showed the paid plan in billing while the workspace received the free plan's limits, because the vendor's subscription read carried only publicly visible features; every test had faked a fuller response.)
- **A vendor's visible wording is not in your tree, so it is not part of the contract.** Locate its controls by their element-key class, never by their words.
- **A wrong measurement reaches more than one file, and the copy outside the gate is the one that ships.** When a fact proves wrong, search the tree for what it authorized. Retargeting an assertion can repeat the mistake: check whether the color reaches text or fill and whether the pairing is already certified.
- **An absence is assertable only when the surface is independently proved present** (loaded root, cards, prices); otherwise it is vacuous. The same applies to any "nothing found" assertion, such as the catalog suite whose first assertion is that the product's tables exist.

## API contracts

- **Parse responses using exactly the bounds, formats and invariants the contract states.** Drop unknown fields, keep outgoing requests strict, and reject extra parser rules in review, especially when one invalid item makes a whole list unavailable.
- **Write one test that walks the contract file:** feed each field its boundary values, every enum value and every allowed format; use an emoji at the maximum string length where the contract permits it; add an extra field at every object level; decide how unknown enum values are handled (reject, show a generic label, hide the item). Several review rounds each finding a rule stricter than the contract ended when such a test existed, and a widened enum would otherwise have blanked a whole list.
- **A mock and a co-developed service run the same contract suite:** build the mock to the contract and run that suite against both the mock and the live development deployment, with fixtures each can reset. Update the mock in the same change as a new service rule or record the divergence.

## Link previews

- **The artifact nobody on the team looks at is the one a stranger sees first.** Crawlers use the first server response without scripts: assert the raw response body, never the rendered tree, which cannot tell served from hydrated. Sample content belongs only on pages plainly about the product; a resource's preview must not offer another resource's identifier.
- **Metadata merging can discard a segment's image.** In frameworks that merge page metadata shallowly onto a resolved object, a page declaring its own preview fields can drop the file-based image. Declare title and description per page, preview images per segment and global fields at the root, and add a source guard that fails on a page declaring the preview keys. Canonical addresses go on each indexed page, never on the root layout.
- **At a release that touched metadata,** read the preview image field off the raw production response of every public page.

## Icons

- **A success status with the right content type is not proof the artifact renders.** A standalone vector image is parsed as strict XML: a double hyphen inside a comment makes every browser refuse it while the server answers success. Parse what you serve the way the client will: fetch the icon the page links to and run a parser on the body, requiring no parse error.
- **Also require the conventional root icon address** (success status, an icon content type), because search engines, bookmark tools and unfurlers ask for it by convention. If the framework serves it only as a static file, keep a checked-in binary rendered from the source image by a small script and regenerate both whenever the mark changes.

## Generated images

A generated image draws its type from disk, never from the network. Image generators often cannot use the framework's font pipeline or decode compressed web fonts. Read the product's static font files from an installed, pinned package by explicit paths so the build traces exactly those files, cache the promise once per process, and pass the fonts to every generator. A font fetched while a preview is served is a network dependency on the request a crawler makes. A unit test makes the network call reject and asserts it is never called; a source test checks every image route passes the fonts.

## How you can tell it worked

- Fakes of vendor responses trace to a captured real response, and locators use element keys, not wording.
- One contract-walking test exists and the mock passes the same contract suite as the live deployment.
- Raw production responses were read for preview fields and the icon parses without error.
