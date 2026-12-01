# Template governance

Operating model for a template library: who owns what, how a template is proposed, changed and retired, which usage thresholds trigger action, and the review calendar.

Use it when: the library passes about ten templates, templates drift from real practice, or you must decide whether to keep, rework or retire one. Design is in `references/template-design-patterns.md`.

## Roles

| Role | Count | Duties |
|---|---|---|
| Template owner | One per template | Review usage each quarter; retire templates with fewer than 5 uses in 90 days; answer change requests within 14 days; each quarter open three pages built from the template and check them against current practice; escalate to the committee when a change affects more than 50 users |
| Template steward | One per team or domain | Monthly usage count; flag templates where over 30% of users delete or heavily edit a section; collect and triage feedback, tagging requests "template-change" and linking the template |
| Template committee | Three to five people, when there are 20 or more templates | Meets quarterly (45 minutes); reviews proposals, resolves conflicts, flags duplicates; approves when the template serves more than one team and overlaps an existing one by no more than 60%; publishes a quarterly health page |

Assignment: engineering templates to the engineering lead with a senior engineer as steward; product templates to the head of product; meeting templates to the operations lead; project templates to the project office; people templates to the people lead; company-wide templates to the operations lead with the committee as steward.

## New template

1. Request: name, purpose, audience, why existing ones are not enough, draft, proposed owner.
2. Review: duplicate? scope right? design standards followed? needed by more than one team?
3. Pilot with a small group for two to four weeks; iterate.
4. Launch: publish, announce, add to the index, train if needed.
5. Monitor adoption in the first 30 days and adjust.

## Change

1. Anyone requests via a comment, a tagged item or a message to the owner.
2. Owner assesses impact on existing documents, alignment and effort.
3. Draft the change, review it with one or two frequent users, bump the version, write the changelog.
4. Announce.

| Impact | Examples | Decides | Notice |
|---|---|---|---|
| Low | Typos, clearer instructions, optional section | Owner | Changelog the same day |
| Medium | New required section, renamed variables, changed components | Owner plus one reviewer | Team channel, one week |
| High | Removing sections from widely used templates, merge or split, new standards | Committee | Message, meeting and migration guide, two to four weeks |

## Deprecation

Deprecate when a better template replaces it, the process is retired, there was no use in six months, or it duplicates another.

1. Owner proposes with a reason.
2. Announce 30 days ahead; mark it DEPRECATED at the top and point to the replacement.
3. Transition 30 days: still available, new work uses the replacement.
4. Archive: remove from the active list, keep for reference.
5. 90 days later confirm no use; add to the yearly cleanup if truly unused.

## Usage thresholds

| Metric | Healthy | Flagged | Retire |
|---|---|---|---|
| Pages or items created per month | Over 10 | 3 to 10 | Under 3 for two quarters |
| Distinct users per month | Over 5 | 2 to 5 | 0 or 1 for 90 days |
| Section deletion rate | Under 10% | 10 to 30% | Over 30% (template does not fit) |
| Days to first use of a new template | Under 7 | 7 to 30 | Over 30 (relaunch or rethink) |

Count usage by a label such as "template-<name>" on created pages: created in the last 30 days for monthly use; created 90 days ago but none since for stale ones. With plain files, count files that carry the template name in their header.

## Quality standards

Content, pass or fail:

- [ ] Every section has placeholder text that shows the expected content
- [ ] No section refers to a process, tool or team that no longer exists
- [ ] Every embedded filter returns results (test quarterly)
- [ ] Links resolve
- [ ] Renders on desktop and mobile preview

Failures: it says "update the board" when the team uses a different tool; it has a sign-off section for a role that does not exist; a placeholder says "add content here" with no guidance.

Structure:

- [ ] Header: owner, version, status (active, deprecated, draft), last-reviewed date
- [ ] Contents list with four or more sections
- [ ] Change history at the bottom
- [ ] Placeholders visually distinct

Maintenance triggers: not reviewed in 90 days, owner gets an item; three unresolved feedback items, escalate to the committee; broken block detected, owner notified the same day.

## Review calendar

| Cadence | Who | Does |
|---|---|---|
| Quarterly | Owner | Metrics, feedback, accuracy, links, version bump |
| Half-yearly | Committee | Full catalog, gaps, overlaps, standards compliance, plan |
| Yearly | Leadership, 60 minutes | Catalog stats; top five by adoption; bottom five (retire, rework, retrain); requested gaps; retro on the framework itself. Output: a health page within a week |

## Starting out

Begin with five to ten essentials (meeting notes, decision record, project plan, retro, status report), name owners, set basic standards, review after 90 days, and formalize governance once there are more than 20.

## How you can tell it worked

- Each template has a named owner, a version, a status and a last-reviewed date within the last 90 days.
- The latest usage numbers exist and every flagged or retire-range template has a decision.
- A deprecated template shows its notice and replacement.
