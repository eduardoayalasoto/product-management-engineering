# Summarize a meeting

Purpose: convert a transcript, recording summary or rough notes into structured minutes with decisions, owners and dates that someone who was absent can act on in under a minute.

Use it when: a meeting has happened and its outcome has to be shared, tracked or turned into tasks.

## Step 1: Accept the input in any form

Full transcript, rough notes, a tool-generated recap, or several of these together. If the input is sparse, work with it and list what is missing rather than filling gaps.

## Step 2: Read with these questions

- Who attended, and in what role?
- What was the agenda or main topic?
- What was decided? What was only discussed?
- What are the next steps, who owns each, by when?
- What is still open, and who can answer it?
- Where did people disagree or voice concern?

## Step 3: Extract

| Element | Rule |
|---|---|
| Participants | From introductions, speaker labels or mentions; roles instead of names unless the context needs names |
| Topics | Major threads, in the order they mattered |
| Decisions | Only explicit agreements; quote the wording when it matters |
| Action items | Task, owner, due date; if the owner or date was not stated, flag it, never invent it |
| Open questions | With the person or team who must answer |
| Key quotes | Only statements worth preserving verbatim |

Discussed is not decided. Keep the two separate.

## Step 4: Write the summary

```
## Meeting summary

**Date and time**: [date, start-end]
**Participants**: [roles]
**Type**: [planning, review, 1:1, stakeholder, working session]
**Topic**: [short title]

### Summary
[3-5 sentences: what was covered and concluded]

### Decisions
1. **[Decision]** - [context and reason]

### Action items
| # | Action | Owner | Due | Status |
|---|---|---|---|---|

### Discussion highlights
**[Topic]**: key points, differing views, conclusion.

### Open questions
- [Question] - needs input from [role or team]

### Next steps
- [What happens next]; next meeting: [date if stated]
```

## Step 5: Language and length

- Simple words; explain jargon or acronyms once.
- Objective: report what was said, not opinions about it. Use "we" to keep the team voice.
- Put decisions and actions before narrative.
- For a meeting over about an hour, add a three-line digest above the full summary.
- Large or mixed meetings: split the discussion by topic.

## Step 6: Save and follow up

Save as Markdown, named with date and topic. Then offer, without doing any of it unprompted:

- Send the notes to participants.
- Create tasks from the action items (each with its owner and date).
- Draft a stakeholder update based on the decisions (`/pm:stakeholders`).
- Register decisions in the decision log and new risks or dependencies in their registers (`/pm:records`, `/pm:risks`, `/pm:dependencies`).

Sending or publishing waits for the user's approval.

## Quality checks

- Every action item has an owner and date, or is flagged as missing one.
- Every decision is traceable to something said in the meeting.
- Anything not said is listed as an open question, not stated as fact.
- A person who missed the meeting can tell what changes for them.

## How you can tell it worked

- Decisions and actions appear before the narrative.
- No owner or date was invented; gaps are flagged.
- "Discussed" and "decided" are kept apart.
- The notes were saved and, where relevant, the follow-ups were proposed rather than sent.
