# Budget model

Purpose: build an approved budget that can later be tracked line by line. The output is the first version of the register.

Use it when: a charter is being written, a phase starts, or a request for funds needs a structure.

## Steps

1. **Fix the frame.** Currency, period, total ceiling and who approves.
2. **List categories.** Pick the ones that apply; do not add empty ones.

| Category | Typical content |
|---|---|
| People | Internal effort at a stated rate, contractors |
| Services | External specialists, reviews, audits |
| Software and infrastructure | Licenses, hosting, environments, usage-based fees |
| Hardware and equipment | Devices, test equipment |
| Training and enablement | Courses, onboarding material |
| Legal and compliance | Reviews, certifications |
| Marketing and launch | Communication, events, materials |
| Other | Travel, miscellaneous; keep small |

3. **Split by phase.** Use the phases of the plan (for example plan, build, test, launch, operate). Each item belongs to one phase so spend can be compared with progress.
4. **Estimate each item.** Write the basis (quantity x rate, quote, past project). An item without a basis is a guess; mark it.
5. **Add contingency.** A separate line, not spread inside items. Starting points: 5-10% when the work is well known, 15-20% when it is new, more when unknown dependencies remain. State the rule for releasing it.
6. **Separate one-time from recurring.** Recurring costs continue after closure and belong to the operating budget (`/pm:measure-operate`).
7. **Approve.** The approver and date go in the review log of the register. After approval the Planned column changes only through change control.

## Rules for changes

| Change | Who approves | Record |
|---|---|---|
| Move amount between items inside a category | Project lead | Review log |
| Move between categories or phases | Budget approver | Review log and decision |
| Use contingency | Budget approver | Decision |
| Raise the total | Sponsor | Decision and updated charter |

## How you can tell it worked

- Every item has a category, a phase, a basis for the estimate and an owner.
- Contingency is its own line with a written release rule.
- The approver and date are in the register.
- Recurring costs after closure are listed separately.
