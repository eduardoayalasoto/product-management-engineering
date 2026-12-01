# Adapter: Atlassian Jira and Confluence (optional)

A worked mapping from the plugin's generic operations to the tools of the Atlassian remote MCP server, for teams that run their tracker in Jira and their documentation in Confluence. This is the only file in the plugin that names a vendor, and the plugin works without it.

Use it when: your tracker is Jira, your documentation is Confluence, and you have connected the Atlassian remote MCP server (the server must be installed and signed in by you; the plugin does not ship or require it).

## How tools are addressed

- In Claude Code each tool appears as `mcp__<server key>__<toolName>`, for example `mcp__atlassian__createJiraIssue`. When the server loads through a plugin the prefix may be plugin-scoped; the final tool name is the same. Names are camelCase.
- Call `getAccessibleAtlassianResources` first: most tools need the `cloudId` it returns. `atlassianUserInfo` shows who is acting.
- Never invent a tool name. If the operation is not listed below, it is not available over MCP: give the manual path (admin console, product settings, or REST) and say so.
- Read any parameter not shown here from the tool's own schema at call time.
- Writes need the user's approval.

## Jira: operations

| Generic operation | Tool or path | Notes |
|---|---|---|
| Identify site and user | `getAccessibleAtlassianResources`, `atlassianUserInfo` | Do first |
| List projects | `getVisibleJiraProjects` | |
| List item types | `getJiraProjectIssueTypesMetadata` | |
| Required fields for a type | `getJiraIssueTypeMetaWithFields` | Call before create or edit |
| Create item | `createJiraIssue` (project key, type name, summary, other fields by schema) | |
| Read item | `getJiraIssue` | |
| Edit item | `editJiraIssue` | Fields payload by schema |
| Move item | `getTransitionsForJiraIssue`, then `transitionJiraIssue` with the id returned | A state is never set with an edit |
| Comment | `addCommentToJiraIssue` | |
| Record effort | `addWorklogToJiraIssue` | |
| Link items | `getIssueLinkTypes`, then `createIssueLink` | |
| Resolve a person | `lookupJiraAccountId` | Needed for owner fields |
| Query | `searchJiraIssuesUsingJql` | Translate the filter (table below) |
| Create project | Not over MCP: project creation screen, or `POST /rest/api/3/project` | |
| Create sprint, board | Not over MCP: board screen, or the agile REST path for sprints | |
| Save and share filter | Not over MCP: filter screen, or `POST /rest/api/3/filter` | |
| Fields, screens, forms | Not over MCP: admin settings, Issues section | |
| Workflow, permission, notification schemes | Not over MCP: admin settings | Design first with `skills/work-system-setup/scripts/workflow_validator.py` |
| Automation rules | Not over MCP: the automation screen | Recipes: `skills/work-system-setup/references/automation-recipes.md` |
| Bulk change | Not over MCP: bulk change screen, after a query preview | |

## Translating a filter to JQL

| Plugin filter | JQL |
|---|---|
| `owner` | `assignee` |
| `state` | `status` |
| `type = story` | `issuetype = Story` |
| `area` | `component` |
| `target_release` | `fixVersion` |
| `due` | `duedate` |
| `estimate` | the team's estimate field, often story points |
| `is empty` | `is EMPTY` |
| `current_user()` | `currentUser()` |
| `open_sprints()`, `closed_sprints()`, `future_sprints()` | `openSprints()`, `closedSprints()`, `futureSprints()` |
| `members_of("g")` | `membersOf("g")` |
| `start_of_week()` and the other date functions | `startOfWeek()` and the same camelCase names |
| `state changed to done during (a, b)` | `status changed to Done during (a, b)` |
| `label = blocked` | `labels = blocked` |

Quote status names that contain spaces.

## Confluence: operations

| Generic operation | Tool or path | Notes |
|---|---|---|
| List spaces | `getConfluenceSpaces` | |
| List pages | `getPagesInConfluenceSpace`, `getConfluencePageDescendants` | Use descendants to inspect a tree |
| Read page | `getConfluencePage` | Returns body and current version |
| Create page | `createConfluencePage` (space, title, body, optional parent) | Body must be storage-format XHTML or ADF, not wiki markup or Markdown |
| Create page from template | `createConfluencePage` with a body generated from your template | There is no template-object creation over MCP; the page serves as a copy-from model |
| Update page | `updateConfluencePage` with the current version plus one | Read first with `getConfluencePage` |
| Search | `searchConfluenceUsingCql` | Labels and recent-edit filters are possible in CQL |
| Comment | `createConfluenceFooterComment`, `createConfluenceInlineComment`; read with `getConfluencePageFooterComments`, `getConfluencePageInlineComments` | |
| Search across both products | `search`; fetch an entity with `fetch` | |
| Create or delete a space | Not over MCP: the space creation screen, or the spaces REST path | |
| Delete a page | Not over MCP | Archive instead (`skills/work-system-setup/references/doc-space-architecture.md`) |
| Label a page | Not over MCP: page screen, or the content label REST path | Apply `template`, `archived` and similar labels by hand |
| Set space permissions | Not over MCP: space settings, Permissions | |
| Template or blueprint objects | Not over MCP: space settings, Templates | |
| Archive a page | Update body with the archive note, then label and move by hand | |

CQL covers the plugin's label rules: pages in a space with label `meeting-notes`, labels `specification` and `approved` together, label `decision` modified in the last 30 days, label `template-<name>` created in the last 30 days (template usage).

## Reusable doc components in storage format

| Component | Confluence element |
|---|---|
| Table of contents | `toc` macro (levels, style) |
| Child-page list | `children` macro (depth, sort) |
| Embed a page | `include` macro |
| Metadata block and report | `details` and `detailssummary` macros |
| Info, warning, reminder, tip | `info`, `warning`, `note`, `tip` macros |
| Collapsible section | `expand` macro with a title |
| Status label | `status` macro (colour, title) |
| Item query and chart | `jira` and `jirachart` macros |
| Marked excerpt and include | `excerpt` and `excerpt-include` macros |
| Code block | `code` macro with a language |
| Anchor | `anchor` macro |
| Recently updated, content by label | `recently-updated`, `contentbylabel` macros |
| Template variable | `at:var` elements with a default value |

Macros are structured-macro elements with a name and parameter children. Generate the body from a Markdown template, then read the page back.

## Administration

Over MCP you can only read: `lookupJiraAccountId` to resolve a leaver, `searchJiraIssuesUsingJql` with the owner set to that account to find open items, `getVisibleJiraProjects` and `getConfluenceSpaces` as inventory for an access review. Everything else (invite and deactivate users, groups, product access, single sign-on and automatic provisioning, authentication policy, token controls, audit log export, app installation, data region, backups) is done in the organization admin console or its REST interface. Use `skills/work-system-setup/references/user-lifecycle.md` and `skills/work-system-setup/references/security-hardening.md` as the checklists; record each manual action in the access register.

## Caveats

- A write through MCP acts as the signed-in user with that user's permissions.
- Status changes are transitions with conditions and validators; an allowed list from one item may differ for another.
- Page updates fail or overwrite when the version number is stale; always read first.
- Assignee fields need an account id, not a name.
- Sprint and board objects, shared filters, schemes and automation need the product screens.

## How you can tell it worked

- Every plugin operation you use has a row here with either a tool name read from the live tool list or a manual path.
- A sample item is created, queried by a translated filter, moved with a listed transition and read back.
- A sample page is created from a template body, updated with the next version number and read back with its components intact.
