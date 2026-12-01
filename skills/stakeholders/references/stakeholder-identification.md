# Stakeholder identification

Purpose: build a complete list of the people and groups who influence or are affected by an initiative, including the ones usually missed, before you classify them.

Use it when: starting an initiative, before drawing the grid in `references/stakeholder-map.md`, or when a surprise reaction suggests someone was left out.

## Step 1: Sweep by category

| Category | Examples |
|---|---|
| Decision makers | Sponsor, budget owner, approvers, steering group |
| Delivery | Product, design, engineering, data, quality, operations |
| Users | Each user group by area or role, including administrators |
| Affected non-users | People whose work, data or reporting changes when the product changes |
| Internal suppliers | Teams that provide data, access, infrastructure, environments or approvals |
| Control functions | Legal, security, privacy, finance, compliance, audit |
| Go-to-market | Marketing, sales, customer success, support, training, documentation |
| External | Customers, partners, vendors, regulators |
| Adjacent | Teams with overlapping products or shared dependencies |
| Often missed | On-call staff, support desks, documentation owners, procurement, people who maintain what you replace |

## Step 2: Ask these questions

- Who decides, who approves, who can veto?
- Who pays, who benefits, who loses something?
- Who must do something differently after launch?
- Who supplies something we depend on (`/pm:dependencies`)?
- Who will be asked about this and does not know yet?
- Who was involved in a previous attempt and may hold opinions about it?
- Who is not in the room but speaks for a group that is?

## Step 3: Check with evidence

For each candidate record how you know they matter: a decision they made, a document they own, a meeting they attended, a request they sent. If you only infer it, mark it as an assumption and verify with someone close to them. Ask existing stakeholders, "Who else should we talk to?" and note who gets named more than once.

## Step 4: Record

| Stakeholder or group | Role or area | Why they matter | How we know | Contact owner on our side | Status (confirmed, to verify) |
|---|---|---|---|---|---|

Use roles and teams in shared documents; keep personal names in the working copy only when needed. Handle sensitive notes (political dynamics, performance of individuals) outside shared documents.

## Step 5: Refresh

Identification is not one-off. Revisit at each phase change, after a reorganization, when a new dependency appears, and after any escalation that involved someone unexpected.

## Common gaps

- Users represented only by their manager.
- Support and documentation learning about a change after launch.
- The team that owns the data source, discovered when access is refused.
- A control function engaged at the end instead of at design time.
- A resistant stakeholder kept off the map because the topic is uncomfortable.

## How you can tell it worked

- Every category above was checked and either has entries or an explicit "none".
- Each entry says how we know the person or group matters.
- Control functions and downstream teams were included before design closed.
- The list was refreshed at the last phase change.
