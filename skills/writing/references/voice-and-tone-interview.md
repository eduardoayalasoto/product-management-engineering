# Voice and tone interview

Purpose: find out, in a short conversation, how a project should sound to three audiences (the internal team, the people who use the product, and stakeholders), and turn the answers into the voice guide `.pm/voice.md`.

Use it when: `.pm/voice.md` does not exist, the product or audience changed, or the same text keeps being corrected for tone.

## Ground rules

- Run an opening batch plus three audience batches, at most four questions each. One batch per message. Skip what the conversation or existing documents already answer, and say what you inferred.
- Ask for examples, not adjectives. "Warm" means different things; a sentence the person likes does not.
- Unknown answers stay `[pending: confirm with <role>]`. Never invent a voice.
- Ask the person who owns the audience. A product owner answers for the product voice; whoever writes to executives answers for stakeholders.

## Opening batch: languages and approval

1. Which language and locale does each audience read (for example `en-US`, `es-MX`, `pt-BR`)? Internal, product, stakeholders.
2. Who approves wording for each audience, and how fast must a text go out?
3. Is there a glossary, style guide or brand rule already in force? Where?
4. Which channels carry text today (chat, email, documents, UI, reports, tickets)?

## Batch 1: internal team

1. What should this voice achieve (speed, trust, clarity, morale)? Who speaks to whom (lead to team, peer to peer, team to the product owner)?
2. Grammatical person and register: "we", "I", "you" or impersonal? Formal, neutral or casual? Is humour welcome, and where is it not?
3. Rhythm and shape: short messages or full context? Greeting and sign-off? Emoji and formatting allowed in chat, in documents?
4. Words to prefer and to avoid. How do you treat names of people, teams and clients, numbers and acronyms? How do you ask for something, and how do you deliver bad news to the team?

## Batch 2: the product itself

1. Who reads the product text (role, expertise, stress level when they read it)? What should they feel after reading an error or a success message?
2. Person and register: does the product say "you", "we", or nothing? Formal or friendly? Humour never, rarely, or allowed in low-stakes places?
3. Rhythm and vocabulary: sentence length for labels, buttons, errors and empty states; words the product always uses for its objects (the glossary), words it never uses; how numbers, dates, units and acronyms appear.
4. How does the product deliver bad news (a failed save, a blocked action), ask for something (permission, input) and handle emoji, exclamation marks and formatting? Which differences exist between the UI, notifications, emails and help text?

## Batch 3: stakeholders

1. Who are they (sponsor, executives, client, other teams) and what decision does each text support?
2. Person and register: "we" for team work and "I" for personal asks? Formal, or warm and professional? Is humour acceptable?
3. Shape: structure of a report or email, length, greeting and close; how to treat numbers (dates only, or figures too), names (roles instead of people, client names) and acronyms.
4. How do you deliver bad news (cause before impact, ask in the first lines), ask for a decision, and escalate? Channel differences: email, report, meeting, chat.

## Samples

Close the last batch with: "Paste one short text you like and one you dislike (any author, any topic) and say in one line why." Mine them for rhythm, person, vocabulary and warmth. Repeat per audience if the voices differ a lot.

## Listen for contradictions

| You hear | Probe |
|---|---|
| "Formal" and "like a friend" | Which wins when the news is bad? Offer two sample sentences |
| "Short" and "complete context" | Which channel gets which? Often chat is short, documents complete |
| "No jargon" and a list of mandatory acronyms | Define each on first use, or move it to the glossary |
| Product voice says "we" but the product is automated | Who is "we"? Prefer plain statements about the system |
| One voice for all audiences | Test one text against each audience; usually the register differs, the values do not |

## Propose and test a draft

1. Draft each section of the guide from the answers, using the person's own words for vocabulary.
2. Take two real texts per audience (one routine, one hard, such as bad news or an error). Rewrite each in the declared voice and show before and after.
3. Ask: "Would you send this?" Fix the rule that caused each "no", not just the sentence.
4. Stop when two rewrites in a row pass without edits.

## Write the answers into the guide

Create `.pm/voice.md` from `assets/voice-and-tone.md`. Fill every field, keep two to four before-and-after pairs per audience from the test step, and record the interview date and who approved it. Record the locales in the profile key `languages` (`/pm:profile-setup`). Then follow `references/voice-and-tone-guide.md` for how the guide is used.

## How you can tell it worked

- Every audience has a declared locale, person, register, warmth, humour rule, rhythm, vocabulary list and rules for numbers, names, acronyms, bad news and requests.
- Each section holds at least two before-and-after examples the owner approved.
- No field is filled with an adjective alone; each has an example or a rule someone could check.
