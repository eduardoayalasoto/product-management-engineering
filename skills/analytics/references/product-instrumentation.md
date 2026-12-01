# Product instrumentation

How to measure what people did in a released product without analytics cookies, keep the setup honest and private, and let the agent read the data back. Use it when you add analytics, session recordings or heatmaps, or ask "what did users do".

Start the next round from what people did after release: clicks, stopping points, things nobody found. Date every vendor claim you rely on; vendors change without notice.

## The default, and the option

- **Default to a session-recording and heatmap tool run cookieless**: recordings of one page each, with the project's cookies switched off and storage consent denied from the page, so it sets no cookie and cannot follow a visitor between visits. Do not use it on a product aimed at minors where the vendor says it should not be used.
- **Get the owner's consent decision before enabling even a cookieless tag.** Regulators read the rule on terminal-equipment access as covering scripts that make the browser send information. The owner decides with counsel whether consent is required where the product is offered; never state it as settled (`/pm:legal-privacy`).
- **Add an event-analytics tool when a question needs events**: anonymous, cookieless landing-page funnels and counts within a day. Retention, per-account use and experiments need an identifier that lasts, which makes the data personal and undoes cookieless mode. Ask the owner separately before adding a persistent id or expanding past the landing page, and build and review each as its own change.
- Both can run. Start with the recording tool on the landing page and add events when a question names one.

## What binds

1. **Off without a project id.** An empty id means no script, no request and nothing to consent to. Development leaves it empty, so the owner's own testing never lands in the data.
2. **A cookieless tool has two halves, and only one is code.**
   - The owner switches the project's cookies off in the vendor dashboard and screenshots the setting.
   - The code defines the tool's queue and denies storage consent before the tag runs. Called before the queue exists, the denial throws and nothing notices.
   - Read pages, flows and stopping points, not visitors or pages per session: without cookies every page view is its own session and every visitor counts as new. Some vendors also apply consent mode by default to visitors from certain regions.
   - Test the denial and measure storage with the tag running: a unit test fails if "granted" appears anywhere or denial is not queued first; a browser test with a test project's id proves the script loaded (an unknown id loads nothing), then visits every tagged page and reads cookies, local and session storage and IndexedDB. The privacy policy promises both halves, and a person can flip the dashboard setting. Run the live test at each release that touches a tagged page or the tag.
3. **Add the policy sentence with the tag and gate its rendering** on the project id being set, so no deploy names a tool that does not load. A legal test pins both states.
4. **The content security policy admits the tool's origins only once it is wired.**
5. **Tag only the landing page, as a document of its own**, served outside the app's client-side router, because recording tools follow same-document history and record addresses and referrers.
   - Load the tag only when its inputs are safe: the root path, empty query and fragment, and an empty or origin-only referrer. Otherwise leave it off.
   - Open every exit as a full document load, with native links and forms. Send a strict-origin referrer policy across the site and verify the raw responses on the landing page and a page reached by an id.
   - Prove isolation with the tag running: a clean arrival starts it; query, fragment and unsafe-referrer cases leave it off; every same-origin link and form exits with a full load and no later request to the analytics host; check sign-out, Back and reload.
   - Tag another page only after the owner decides, with the tool's strictest masking, stated in the policy.
6. **The agent reads the data back itself**, through the vendor's read-only MCP or API, with a token the owner made. The token is an operator value, one per environment, never in the app's runtime.

## When the landing page shares the app's router

Use this only when the owner chooses it. Add the tag only to a document whose navigation history holds solely the landing page (check the browser's navigation entries for exactly one same-document entry, and add nothing where that API is missing). Landing links can carry ad click ids and an email platform's subscriber id, which are personal data: name every such parameter to the owner before the tag goes on, and have the vendor mask them or decide with counsel to record them. Never strip them in the browser, because the router writes the original address back. Make every way out a plain link, forbid the identity provider's client library on the page, keep the referrer policy site-wide, and test every departure and history path (Back, reload, a link to the root) for full loads and no analytics requests. Hold the ban with a source guard that fails on any such import around the landing page.

## Consent and proof

Prove the tag follows the consent choice (`/pm:legal-privacy` for banner, footer control and policy). A unit test fails if the tag can load before consent. A browser test proves scripts, requests and storage stay absent before acceptance and after refusal. When acceptance gates a cookieless tag, still queue storage denial first. For an event tool: enable cookieless mode in both code and project settings (without the setting, cookieless events are ignored), mask personal-data parameters including any the tool's own list lacks, start it only inside the same tagged component, and add a source guard against imports elsewhere. Let the owner choose the data region by where users are, and consider a reverse proxy through the product's own domain, which can capture more events; the policy then admits only that domain.

## Reading it back

Read the data, answer the question and weigh it against each hypothesis (`/pm:discovery`). Add the vendor's MCP server at user or local scope, never in a committed config, because the credential travels with it, and list the copy in the variables doc. Export limits can be tight (a few requests a day covering the last one to three days), so a weekly read is seven daily reads, each kept in notes as counts and paths with every id in an address replaced by a placeholder. Spend the allowance on the question asked, not on browsing. For event tools use the read-only mode.

## What the owner does by hand

1. Create a project for the production site, and a second solely for tests (its id only in the test environment).
2. Switch cookies off and screenshot the setting.
3. Resolve parameter masking before any shared-router setup.
4. Give the agent the production id only after the consent decision and isolation checks; development stays empty.
5. Generate the read-back token and add it in their own terminal, never pasted into a session or repository.
6. Decide consent, approve the policy line, and accept the applicable data processing agreement, data region and retention period where the vendor acts as a processor.

## How you can tell it worked

- Every tagged-page visit leaves no analytics cookie or stored browser id, and its recording appears in the dashboard.
- The agent answered a question about yesterday's visitors through its read connection without asking for a screenshot.
- The privacy page names the tool only when its project id is set.
