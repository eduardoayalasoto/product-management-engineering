# Product voice and UX copy

Purpose: declare how the product itself speaks: labels, buttons, errors, empty states, notifications, onboarding and help text.

Use it when: filling the product section of `.pm/voice.md`, writing interface text, or reviewing copy in `/pm:ui-design`.

## Dimensions to declare

| Dimension | Decide |
|---|---|
| Reader | Role, expertise, mood when the text appears (calm, rushed, blocked) |
| Person | "you" for the user, "we" only when a team truly acts, otherwise name the system |
| Register and warmth | Plain and helpful; formal for regulated products |
| Humour | Never in errors and permissions; optional in empty states and success |
| Rhythm | Buttons: verb, 1 to 3 words. Labels: noun, 1 to 3 words. Errors: two short sentences |
| Vocabulary | One word per concept, taken from the glossary; banned synonyms |
| Numbers, dates, units | Format per locale; units always shown; acronyms spelled out or avoided |
| Bad news | What happened, why if known, what to do next; never blame the user |
| Asking | Say why the input is needed |
| Emoji, exclamation, caps | Rules; default none |
| Channels | UI, notification, email, help article: what changes between them |

## Patterns

| Element | Rule | Example |
|---|---|---|
| Button | Verb plus object | "Save changes" |
| Error | Cause, then fix | "The file is larger than 50 MB. Choose a smaller file." |
| Empty state | What belongs here, then the action | "No reports yet. Create the first one." |
| Notification | What changed, for whom, when | "Your export finished at 14:05." |
| Onboarding | One step, one idea, skippable | "Pick the team you report to." |
| Confirmation | Name the consequence | "Delete 3 reports? This cannot be undone." |

## Accessibility of language

Short sentences, plain words, no idioms; link text that makes sense alone; error text that does not depend on colour or position; the same term everywhere so screen readers and translation stay consistent; no text inside images.

## Glossary consistency

Keep a glossary of the product's objects (term, definition, banned synonyms, translation). A new word in the UI is added to it first. Copy review checks every label against the glossary.

## Worked example (neutral, declared)

> Reader: operations analyst, often rushed. Person: "you". Register: plain, helpful. Humour: none. Errors: cause then fix, no blame. Terms: "report", never "dashboard" or "view". Dates: locale format.

Before: "Oops! Something went wrong with your request :("
After: "The report could not be saved because the name is already used. Rename it and try again."

## Rewrite exercises

1. Rewrite "Invalid input" as an error with cause and fix.
2. Turn "Are you sure?" into a confirmation that names the consequence.
3. Write an empty state for a list of reports and one for a search with no results.
4. Replace three synonyms of one concept with the glossary term.

## How you can tell it worked

- Any two screens use the same word for the same thing.
- Every error says what happened and what to do next.
- The rewrite exercises pass, and the copy reads correctly with a screen reader.
