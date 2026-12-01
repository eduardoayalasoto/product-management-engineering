# Release notes

Purpose: turn tickets, specifications or internal changelogs into short notes written for the people who use the product.

Use it when: something shipped and users, customers or internal teams need to know what changed and what they must do.

## Step 1: Gather the raw material

Read every ticket, change log entry or description in scope. For each change, extract three facts:

- What changed (new capability, improvement, fix).
- Who it affects (which user segment or role).
- Why it matters to them (the benefit).

If a change has no user-visible effect, leave it out of the notes; keep it in the internal changelog.

## Step 2: Categorize

| Category | Contains |
|---|---|
| New | Capabilities that did not exist before |
| Improved | Better behavior of something that already existed |
| Fixed | Problems resolved, described as users experienced them |
| Breaking | Anything that requires user action: migrations, changed interfaces, removed options |
| Deprecated | Things scheduled to be retired, with the date and the alternative |

## Step 3: Write each entry

- Lead with the benefit, not the technical change.
- Plain language: no internal codenames, ticket numbers or component names.
- One to three sentences per entry.
- Include a visual only if one was provided.
- For a breaking change, say exactly what the user must do and by when.

Example transformations (illustrative):

| Technical | User-facing |
|---|---|
| Added a cache layer in front of the report queries | Reports now open noticeably faster, so you spend less time waiting. |
| Fixed a race condition when two people approve the same request | Fixed an issue where an approval could fail when two people acted at the same moment. |
| Removed legacy export format | The old export format is retired on [date]. Use the standard format; here is how to switch. |

## Step 4: Structure

```
# [Product] - [version or date]

## New
- **[Name]**: what it does and why it helps.

## Improved
- **[Area]**: what got better and how it helps.

## Fixed
- Fixed [problem in user terms].

## Breaking changes (if any)
- **Action required**: what to do, by when, where to get help.

## Deprecations (if any)
- [What], retired on [date]; use [alternative].
```

Omit empty sections.

## Step 5: Tone and format

Match the product's voice: professional for business users, friendly for consumers, precise for developers. Produce Markdown by default and convert to another format only when asked.

## Checks before sending

- Every entry traces to a real shipped change.
- Nothing unreleased is described in the present tense.
- No internal identifiers, no personal names.
- Breaking changes are at the top of the notes or flagged, not buried.
- A support contact or channel is named, and support has seen the notes first (`/pm:quality-launch`).
- The text is a draft until the owner approves it.

## How you can tell it worked

- Each entry says what changed for the user and what, if anything, they must do.
- The notes contain no internal ticket numbers or codenames.
- Every breaking change carries an action and a date.
- A person who was not on the team can read the notes and understand the impact.
