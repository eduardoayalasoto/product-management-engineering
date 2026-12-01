# Voice and tone guide: how it is used

Purpose: define the role of `.pm/voice.md` after the interview, so every text the plugin produces follows the declared voice.

Use it when: any skill is about to produce text, two voices seem to conflict, or the guide may be out of date.

## Rules of use

1. Before writing text for a person, read `.pm/voice.md` (path in profile key `paths.voice`). If it does not exist, run `references/voice-and-tone-interview.md` or say the voice is undeclared and use neutral plain language.
2. Choose the section by audience, not by file type: internal team, product, or stakeholders. A report for executives uses the stakeholder section even if written in a document.
3. Use the locale declared for that audience (profile key `languages`).
4. Every skill that produces text applies it: `/pm:stakeholders` (reports, requests, escalations), `/pm:cadence` (ceremony notes), `/pm:ui-design` (product copy), `/pm:go-to-market` (launch text), `/pm:risks` and `/pm:records` (register entries), `/pm:writing` (edits).
5. Facts, certainty and commitments never change to fit a voice; only wording does.

## Resolving conflicts

| Conflict | Resolution |
|---|---|
| Guide section vs a skill's default | The guide wins |
| Two audiences in one text | Write for the decision maker; add an attachment for the other |
| Guide vs the client's own rules | The client's rules win for text sent to them; note it in the guide |
| Guide silent on a case | Use the nearest declared rule and add the case at the next update |

## Updating the guide

- Add a rule or example whenever a text is corrected for tone twice.
- Record each change with date and approver in the change log at the bottom of the guide.
- Re-run the interview when the audience, product stage, language or approver changes, or after a sensitive event (escalation, new client). A partial run of one batch is enough for one audience.
- Keep it short: if it grows beyond three pages, move examples to an appendix.

## How you can tell it worked

- Texts from different skills and authors read as one voice per audience.
- Each correction of tone becomes a guide update, not a repeated edit.
- The guide has a recent date and an approver.
