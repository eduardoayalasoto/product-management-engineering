# Capability proposals: what to propose next, and when

Purpose: The default stages carry a product to its first release. From there the agent proposes a capability when its trigger fires and the owner says go. Email, scheduled jobs and an API for outside agents are rows, not stages.

Use it when you plan a phase or are asked "what is next": propose every row whose trigger has fired. Row detail is in `references/capability-proposals-operations-rows.md`, `references/capability-proposals-rows.md` and `references/capability-proposals-release-rows.md`.

## Rules

- Read the list whenever you plan a phase and propose every row whose trigger fired. "What is next" is answered from here and from the plan, not from memory.
- A prerequisite can fire during the first stages. Legal pages do not wait for release.
- A row is not a claim of implementation. Nothing is connected until a product builds it, and each product records what is actually connected as it builds. The error tracker stays named and unwired until its trigger fires.
- Name the owner's part up front, because most rows need an account, a dashboard setting or a decision only the owner can make. A proposal that hides it stalls halfway.
- Record now, automate later. What is cheap to store and impossible to recover goes in the first version: people's verdicts, what they did. The machinery that consumes it waits for its trigger.
- When the how below is not enough, read a product that already shipped the row and fold what it learned back into the skill that holds the how.

## What a proposal looks like

The first capability built this way was edge flood limits on a live question-and-answer product. The owner's ask was two sentences: a limit against abuse of about sixty requests a minute per IP, only for the API calls, and a plan covering what to implement, how to test it and acceptance criteria. The agent answered with a plan before writing code:

1. **What the ask means in this app.** There was no API prefix: every write was a server action sent as a POST to the current page. "The API calls" therefore became "limit POSTs, leave GETs alone"; moving actions under a prefix just to match would have been a rewrite for nothing.
2. **Where the owner's number is right and wrong.** Sixty a minute suits a host and not a hall: a hundred phones on one Wi-Fi network are one IP. Two rules, one per surface, each with its number.
3. **What to implement**, file by file, including what the user sees when a request is refused, not only the refusal.
4. **How to test it**, honestly: what a unit test pins, what cannot run locally (the host's edge does not exist in development, so the proof is the deploy log and a smoke test against the deployed site), and what is checked by hand on a phone.
5. **Acceptance criteria** a person can check.
6. **What needs a person**: the hosting plan (it bounds how many rules exist) and any number that is a judgement rather than a measurement. "If the first real room on a shared network trips it, change the number, not the design."

## Trigger table

| Capability | Propose it when |
|---|---|
| Uptime monitor and status page | once go-live's done-when holds; link the status page from the footer in its own change |
| Edge flood limits | the first deploy is done and a public write surface exists |
| Legal pages and consent at sign-up | before the first stranger is asked for anything (with the front door) |
| Share cards and icons | any public page that will be pasted into a chat; the front door is one |
| Behaviour analytics, cookieless | a landing page exists and the privacy page can promise it |
| Error tracking | the first real users, or the first server error nobody saw |
| Production branch and release procedure | the first release to a real audience |
| Hosted CI gate | at go-live, or when a second person pushes to the product branch, as its own change |
| Transactional email | a flow must reach someone outside the session |
| Deletion webhooks and personal data | before the first paying customer, or the first deletion request |
| Retention or purge job | the first promise about retention on a legal page |
| API tokens | the phase that gives an outside agent access |
| Remote MCP server with OAuth | an outside agent should act as a member and a pasted token is the friction, or a directory requires OAuth |
| Public companion repository | the first public page that needs a place to report a bug, or the MCP package |
| Realtime | when polling's delay is the complaint, not before |
| Validated evaluators | enough human labels on real outputs to measure agreement, and a decision rests on the judge |
| Embedded agent deployed | the first agent that must leave localhost |
| Proxy firewall and origin seal | blocked until a host that accepts a proxy is chosen |

Each row, in `references/capability-proposals-operations-rows.md`, `references/capability-proposals-rows.md` and `references/capability-proposals-release-rows.md`, gives what it is, when to propose it, the owner's part and where the how lives.

## How you can tell it worked

- Every proposal names its trigger, the owner's part and its test plan (including what cannot run locally) before any code.
- No row is described as built unless the product's integration notes say it is connected.
- Cheap-to-store, impossible-to-recover data (human verdicts, user actions) is recorded from the first version.
