# The agent card

Purpose: the template an owner agrees before an agent is built, and a filled example to copy the shape from.
Use it when: you draft, review or change the card of any embedded agent.

## Template

```md
### Agent card: <agent name>

Job: <one job>
Who talks to it and where: <roles and surface, including agents that call it>
What it sees: <what is in front of it before any tool call>

| Tool | Kind | What it does |
| --- | --- | --- |
| `<tool_name>` | <reads / shows / writes / proposes / asks / wrapper> | <effect and scope> |

Never: <actions or data outside its job>
Limits: <steps per run, money per run (per conversation where the runtime bills per conversation), runs per person per hour, specialist runs per message if several agents, kill switch>

| Enforced in code | Asked in the instructions | Left to the agent |
| --- | --- | --- |
| <rule and where it holds> | <instruction> | <choice> |
```

Rules for filling it:

- **One card per agent**, specialists included. A consultation tool is named `ask_<agent>` and its target has its own card; a specialist's card cannot list a consultation tool (no nesting).
- **Every tool listed, with its kind.** Tools a runtime adds (file reading, hosted search or code, external servers) are `wrapper` rows. A tool missing from the card is a power nobody agreed.
- **Inputs never name a person, account, customer, email or workspace.** Identity comes from the session.
- **Every number has a source or is marked "(assumption)".**
- **Sort each rule by what someone loses if the model ignores it.** Money, another person's data, something sent or deleted, spend without a limit: first column. An annoyance: second. Nothing lost: third. A rule listed in the wrong column is the common error: a line placed under "asked" that the owner expects to hold is not a safeguard.
- **For a proposal tool, say** who clicks, how long the confirm card lives, that it works once, and that only the same person can use it.

## Filled example (replace every row and number)

A support agent for a product with paid memberships.

### Agent card: support

Job: Answer billing questions for a membership product.
Who talks to it and where: Signed-in members in the account support chat.
What it sees: The chat so far, the caller's email and their current plan.

| Tool | Kind | What it does |
| --- | --- | --- |
| `list_invoices` | reads | Lists the caller's invoices. |
| `show_invoice` | shows | Draws an invoice row, after checking that it is the caller's. |
| `save_draft_note` | writes | Saves a private draft. Undo restores the previous version. |
| `propose_refund` | proposes | Proposes a full refund. The member clicks "Refund invoice". |
| `proposal_status` | reads | Reports what became of recent proposals in this chat. |
| `list_files`, `search_files`, `read_file` | wrapper | List, search and read policy files. |

Never: Change another member's records, access rights or payment details.
Limits: 8 steps per run (assumption), $0.20 per run (assumption), 6 runs per person per hour (assumption). No specialists. A server switch stops runs and refunds.

| Enforced in code | Asked in the instructions | Left to the agent |
| --- | --- | --- |
| Every read and write is scoped to the session. An invoice id is checked before its row is drawn. | Explain how to undo a saved draft. | Whether to use a list. |
| Only the member who asked can click, once, within 10 minutes (assumption). The click checks refund eligibility again. | Point to the button; never say the refund happened. | Which example explains the policy. |
| The route and the runner hold the limits. The click checks the kill switch too. | Ask which invoice, if there are several. | How to phrase a follow-up question. |

## Reading the card with the owner

Ask three things per row: is this power wanted, is the limit right, and is the rule in the right column? Where the owner says a line should be a guarantee, it moves to the first column and gets a test. Where the owner says a line is a style preference, it moves to the second. Record the owner's words and the date beside any change.

## How you can tell it worked

- Every tool in the route appears on the card and every card row exists in the route (a test compares them).
- Each limit has a number and a source or "(assumption)".
- A reader can say, for each rule, what is lost if the model ignores it, and which column holds it.
