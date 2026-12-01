# Flow: pre-mortem (what could go wrong before it does)

Purpose: imagine the launch has already failed, work backwards to the causes, sort them into real risks, overblown fears and unspoken problems, and produce a go or no-go checklist.
Use it when: a plan, requirements document or launch is about 80% complete (early enough to change course, late enough to have substance), or just before a launch date.

## Steps

1. **Accept the plan** in any form: requirements document, feature spec, launch plan, brief or a verbal description. More detail gives sharper risks. (`/pm:risks`)
2. **Generate failure causes** by category: technical (performance, scale, integrations, data), user (adoption barriers, usability, unmet expectations), business (revenue impact, competitive response, timing), operational (support load, documentation gaps, training), dependencies (third parties, cross-team handoffs, regulatory; track in `/pm:dependencies`). Push past the obvious: the most dangerous risks are the ones nobody mentions.
3. **Classify each:**
   - **Tigers:** real risks that could cause failure. Severity: launch-blocking (mitigate now), fast-follow (address within the first sprint after launch), track (monitor, do not delay).
   - **Paper tigers:** feel scary but are manageable; explain why and what would turn them into real tigers.
   - **Elephants:** risks the team knows and avoids discussing (political, organizational, uncomfortable); frame constructively with conversation starters. These are the highest-value output.
4. **Write the report:** date and status (draft or reviewed); counts (tigers split by severity, paper tigers, elephants); launch-blocking table (number, risk, likelihood, impact, mitigation, owner, deadline); fast-follow table (risk, likelihood, impact, planned response, owner); track list with trigger conditions; paper tigers with reasoning; elephants; the go or no-go checklist: all launch-blocking tigers mitigated; fast-follow plan documented and assigned; monitoring for tracked tigers; rollback plan defined; support briefed.
5. **Register and escalate:** write each real risk as cause, event and effect, score it, and add it to the register with an owner and a review date (`/pm:risks`). Draft an escalation if a blocker lacks an owner. Mitigations must be specific and assignable, never "be careful".
6. **Offer next:** update the requirements document with mitigations, create test scenarios for the riskiest areas (`references/workflow-write-stories.md`), draft a launch checklist (`/pm:quality-launch`), run an adversarial review of the load-bearing assumptions (`references/workflow-write-prd.md`, part 2).

If the exercise finds too many launch-blocking tigers, recommend delaying or phasing the launch.

## Pre-mortem versus red team

The pre-mortem narrates failure after the fact and surfaces risks and silences. The red team attacks live assumptions and hands you the cheapest test for each. Use both on high-stakes bets.

## How you can tell it worked

- Each tiger is classified by severity, and each launch-blocking one has a specific mitigation, an owner role and a date.
- At least one elephant was surfaced or the report states why none was found.
- The go or no-go checklist exists, and accepted risks are in the register with review dates.
