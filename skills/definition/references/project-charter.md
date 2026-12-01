# Project charter in definition

Purpose: show how the charter feeds the definition artifacts. The charter itself, its twelve sections, the approval block and the scope baseline live in `/pm:project-management` (charter and scope baseline). Do not keep a second section list here.

Use it when: a charter exists or is being written and you are turning its scope and success criteria into stories and a definition of done.

## What definition takes from the charter

| Charter content | Becomes in definition | Rule |
|---|---|---|
| Success criteria (metric, baseline, target, date) | The outcome each epic or story set is meant to move; the measurable part of the definition of done | A story that moves no success criterion is questioned before it is planned |
| In-scope items, each with an acceptance criterion | Epics and stories; the acceptance criterion becomes the story's acceptance criteria | One in-scope item can split into several stories, never into none |
| Out-of-scope list | The "not included" line of each epic and the reason a new request is refused or sent to change control | A request that matches an out-of-scope line goes to `/pm:capacity-changes`, not into the backlog |

## Process

1. Read the approved charter; if there is none, ask for it from `/pm:project-management` before defining.
2. List each success criterion and tag the epics that serve it.
3. Copy each in-scope acceptance criterion into the matching story and the shared definition of done.
4. Record the out-of-scope lines on the backlog as a refusal list.
5. When the charter version changes, re-check the tags and the refusal list.

## How you can tell it worked

- Every in-scope item of the charter maps to at least one epic or story.
- Every success criterion is served by a tagged epic, or is marked as not yet covered.
- The definition of done refers to the charter version it was built from.
- No backlog item matches an out-of-scope line without a change-control record.
