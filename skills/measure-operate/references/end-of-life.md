# End of life: retiring a product or feature

Purpose: retire a product, feature or integration without surprising users, losing data or breaking promises, from the decision through to the final checks.

Use it when: a product or feature is being sunset, replaced or merged, or when a project closes and the thing it built will stop being operated. Closure of a project that continues to run is covered in the measure-operate skill.

## 1. Confirm the decision and its reasons

- Who decided, when, and on what evidence (usage, cost, strategy, risk). Record it in the decision log (`/pm:records`).
- What exactly is being retired: scope, users, data, integrations, contracts.
- The alternative users will move to, if any, and what they lose in the move.
- The target date, and why that date. Check commitments that constrain it: contracts, service levels, regulatory retention, billing periods, seasonal peaks.

## 2. Readiness assessment

| Area | Question |
|---|---|
| Users | Who uses it, how much, and what do they use it for? What workaround exists? |
| Dependencies | What depends on it (other products, reports, automations, partners)? (`/pm:dependencies`) |
| Data | What data does it hold, who owns it, what must be kept, exported, archived or deleted? |
| Access | What accounts, keys, permissions and integrations exist and must be closed? |
| Money | Subscriptions, licenses, hosting and support costs that stop; refunds or credits owed |
| Obligations | Contracts, legal and regulatory duties, retention periods, notice periods |
| Risks | What could go wrong during retirement? (`/pm:risks`) |

If the assessment shows a hard blocker (an unmet obligation, an unmigrated critical dependency), the date moves or the scope narrows.

## 3. Stakeholder sequence

Tell people in an order that avoids anyone learning from a rumor (`/pm:stakeholders`):

1. Decision makers and owners who must approve and own the plan.
2. Internal teams who will carry the work: support, sales, success, operations, finance, legal, security.
3. Key customers or partners who need personal contact and a migration path.
4. All users, through a formal notice.
5. Remaining audiences: public pages, documentation, listings, partners' channels.

For each audience record what they need to know, what they must do, the channel, the sender, and the date. Drafts wait for approval.

## 4. Internal enablement

Before the customer message goes out: brief support with the timeline, answers to likely questions and escalation paths; give sales and success the message and the migration offer; prepare documentation for the transition; agree who handles exceptions, extensions and complaints.

## 5. Customer message

Plain, early and specific. Include: what is changing, the retirement date and key interim dates, why (honestly, briefly), what users should do and by when, what alternative or migration help exists, how to export their data, what happens to data after the date, where to ask questions and how to get help. Do not promise what is not decided. Send a first notice with enough lead time for the audience, reminders at agreed points, and a final notice shortly before the date. Respect contractual notice periods.

## 6. Data and access handling

- Offer export in a usable format before access closes; confirm what is included.
- Apply retention rules: keep what must be kept, delete what must be deleted, archive the rest with a date and an owner.
- Plan deletion with a verification step and a record of what was deleted and when; keep it consistent with privacy commitments and customer contracts.
- Remove or rotate credentials, keys and service accounts; disable integrations; remove access for people and systems in stages (read-only first, then closed).
- Update monitoring and alerts so the retirement does not create false incidents, and remove what is no longer needed.

## 7. Sunset sequence

A typical order: announce; stop new sign-ups; stop new sales; freeze new features; offer migration; switch to read-only; final export window; shut down; keep a redirect or a clear closing page for a defined period; delete data per plan. Each step has a date, an owner and a check.

## 8. Sunset checks

- No active user remains on the retired path, or exceptions are recorded with date and owner.
- Dependent systems, reports and automations were migrated or consciously retired.
- Billing and subscriptions are stopped or settled.
- Data was exported, archived or deleted as planned, with a record.
- Credentials and integrations are closed; hosting and licenses are cancelled.
- Documentation, listings and public pages are updated or redirected; support has a closing script.
- Registers handed over or archived with a date (`/pm:records`); lessons recorded (`references/post-launch-review.md`).

## How you can tell it worked

- Every audience was informed in the planned order, with a recorded date.
- Users had a working export or migration path before access closed.
- Each item in the sunset checks is confirmed with evidence or recorded as an exception with an owner.
- Data and access handling is documented: what was kept, deleted or archived, and when.
