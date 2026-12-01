# Consent and cookie disclosure

How to handle cookies, tags and consent so the product and its pages agree. A drafting aid, not legal advice: what needs a banner depends on where the product is offered, so the owner decides with counsel.
Use it before adding a cookie, an analytics or advertising tag, a chat widget, or a sign-up flow.

## Essential versus non-essential

- **Essential:** sign-in, theme and security cookies that serve a function the person asked for.
- **Needs consent in many places:** analytics, advertising, most chat widgets and any tag that stores an identifier or reads one.
- **Analytics can run cookieless by default.** Whether a cookieless tag still needs a banner where the product is offered is for the owner and counsel to decide.

## Rules

1. **Get consent before loading a tag that requires it.** Load that tag, and any other non-essential resource, only after acceptance.
2. **Show a consent banner for any non-essential cookie or tag requiring consent.**
3. **Make refusal as easy as acceptance**, same prominence and same number of steps.
4. **Let visitors change their choice later** from the footer.
5. **Disclose each cookie in the change that adds it.** Name who sets it, its purpose and its lifetime in the policy.
6. **Prove nothing covered by consent loads before acceptance.** A browser test visits every public page with no choice made and reads cookies and storage; it fails on anything non-essential.
7. **No stored browser identifier before consent** unless it is essential and disclosed.
8. **A provider that is its own controller** is named as a recipient acting for itself; counsel decides how the product's role is described.
9. **Check vendor settings** for each analytics or tracking tool (retention, sharing, identifiers) and record them with the inventory (`/pm:analytics`).

## Sign-up consent

- A new account accepts the terms and the policy before the account exists, through the identity provider's own consent setting where one exists (switched on by the owner in its dashboard).
- Each legal page carries its last-updated date.
- On a phone, sign-up shows the acceptance before the action, and the test covers that path.

## Test checklist

| Check | Pass condition |
|---|---|
| Public pages, no choice made | Only essential cookies; no non-essential storage |
| After refusal | Same as above, and the choice is remembered |
| After acceptance | Only the disclosed tags load |
| Footer link to change choice | Present on every page |
| Policy cookie table | Matches the cookies found, by name, setter, purpose and lifetime |
| Sign-up | Cannot complete without accepting terms and policy |

## How you can tell it worked

- A browser test on every public page with no choice made finds only essential cookies and no stored identifier.
- The policy's cookie list matches the cookies observed after acceptance, with purpose and lifetime for each.
- Refusing takes no more steps than accepting, and the choice can be changed from the footer.
