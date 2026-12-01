# User story mapping

Purpose: lay out the user's journey as a two-dimensional map so the team sees the whole product, finds gaps, and slices releases that each deliver an end-to-end experience.
Use it when: a flat backlog hides the big picture, a first release must be cut, or a team needs a shared view of scope across roles and steps.

## Structure

| Layer | What it holds |
|---|---|
| Backbone (top row) | The big activities of the user, left to right in the order they happen (for example find, choose, pay, receive) |
| Steps | Under each activity, the steps that make it up, still in time order |
| Stories (columns) | Under each step, stories stacked by priority: top is must-have, lower is nicer |
| Release slices (horizontal lines) | A line across the whole map; everything above it ships together |

Read the map left to right for the narrative and top to bottom for priority.

## Procedure

1. **Frame:** one segment, one goal or job (`/pm:discovery`, jobs to be done). One map per goal.
2. **Tell the story:** each participant writes steps the user takes on cards; arrange in time order; merge duplicates; group into activities. Include other roles (admin, support) as lanes if they matter.
3. **Explore each step:** add variations, exceptions, alternatives and error paths as stories beneath it. Ask what could go wrong and who else is involved.
4. **Look for gaps:** a step with no stories, an activity with no owner, a hand-off with no story.
5. **Prioritize vertically** inside each step: the simplest version that lets the user get through the step goes on top.
6. **Slice releases horizontally.** Draw the first line so that it crosses every activity with the thinnest working path (a walking skeleton). Name each slice by the outcome it lets a user achieve and the learning it enables. Later slices add alternatives, comfort and scale.
7. **Check each slice:** can a real user complete the goal? Which metric moves? Which assumption does it test (`/pm:discovery`)?
8. **Turn the map into a backlog:** stories keep their position as ordering and carry the slice label; write acceptance criteria when a story is about to enter a sprint (`references/user-stories.md`, `references/backlog-refinement.md`).

## Output layout

```
Goal: <segment and goal>
Backbone: activity 1 | activity 2 | ...
Steps and stories:   (priority top to bottom)
Slice 1: <outcome> -> stories ...
Slice 2: <outcome> -> stories ...
Gaps and questions
```

Render as a table or a diagram; keep one line per card.

## Pitfalls

- Mapping features instead of user steps.
- A first slice that is only one layer (all database, no screen); cut thin vertical paths.
- Treating the map as final; update it after each release and interview.

## How you can tell it worked

- Slice 1 lets a user complete the goal end to end, however crudely.
- Every slice has a named outcome and a metric it should move.
- The map produced at least one story or question nobody had listed before.
