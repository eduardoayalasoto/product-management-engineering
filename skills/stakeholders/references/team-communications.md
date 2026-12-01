# Internal team communications: routing and shared rules

Purpose: pick the right format for an internal message, gather facts, and draft it so the reader gets the main point first.

Use it when: someone asks for any internal write-up (update, status, roundup, FAQ, announcement, incident note, leadership message). For the weekly report of a product use `references/executive-report.md`; for escalations and steering notes use `references/executive-communication.md`.

## Step 1: Route by type

Read the matching reference before writing anything.

| Type | Trigger phrases | Reference |
|---|---|---|
| Progress, plans, problems update | "3P", "weekly team update", "what did we ship" | `references/three-p-updates.md` |
| Newsletter | "newsletter", "roundup", "all-hands summary", "monthly update" | `references/internal-newsletter.md` |
| FAQ | "common questions", "what people are asking", "confusion around" | `references/faq-answers.md` |
| Anything else internal | announcement, incident note, leadership update, policy change | `references/general-communications.md` |

If the type is ambiguous, ask one clarifying question instead of guessing.

## Step 2: Gather inputs

- Use the connected sources (chat, mail, documents, calendar) to pull real data; prefer items with many reactions, replies or views, because they show what people care about.
- No sources connected: ask the user to paste bullet points or raw context. Formatting and sharpening is still valuable; mention which sources would improve the next draft.
- Meeting outcomes can feed updates: `/pm:cadence` extracts decisions and actions from transcripts.

## Step 3: Confirm scope

Team or group name, time period, audience, items to include or exclude. Ask "who will read this?" when it is not stated: the same facts read differently in a team update and a company-wide message.

## Step 4: Draft and present

Follow the format of the reference exactly and do not invent a new one. Present the draft and ask what to add, remove or reword. Sending or publishing waits for the user's approval.

## Shared style

- First person plural: the writer is part of the organization.
- Active voice; present tense for progress, future tense for plans. "Team X shipped the feature" credits the work; "the feature was shipped" hides it.
- Most important information first; headline, then three to five bullets.
- Every sentence carries information; cut filler and corporate-speak.
- Include metrics when the user or a source gave them. Never invent figures or accomplishments.
- Apply the project's voice rules from `/pm:stakeholders`: roles instead of names and acronyms explained on first use, unless the profile says otherwise.

## Anti-patterns

| Anti-pattern | Why it fails | Instead |
|---|---|---|
| Drafting before reading the format | The reader has to reformat it | Load the reference first |
| Invented metrics | Trust is lost on first discovery | Use only provided or retrieved data |
| Wall of text status | Leaders scan, key facts get buried | Headline plus three to five bullets |
| Sending without an audience check | Wrong level of detail | Confirm who reads it |

## How you can tell it worked

- The draft follows exactly one reference format.
- Every number and accomplishment traces to the user or a retrieved source.
- The first line tells the reader the main point.
- The audience and period were confirmed before drafting.
