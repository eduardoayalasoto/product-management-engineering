# Guardrails for risky actions

Purpose: hold the rules that must never depend on someone remembering them, for actions such as sending, publishing, deleting or spending, with the smallest mechanism that works.
Use it when: a rule keeps being broken ("it did it again"), an action must never happen unasked, or you set up what an agent or a new team member may do alone.

## Pick the smallest mechanism that holds the rule

| The rule is about | Hold it with |
|---|---|
| An action recognizable by name (send, publish, delete, approve, pay) | A permission setting that asks or denies it |
| What an action does when its name does not tell (a script, an attachment, a broad edit) | A check that inspects the content before it runs |
| How a tool may be used | A required field or a refusal inside the tool (a report that refuses to run without its source window) |
| What a saved change may contain | A pre-save or pre-merge check (a register may not lose rows; a field may not be blank) |
| What must be true before saying "done" | A completion check: the verification ran, the log entry exists |
| What the person must know at the start | A start-of-work summary produced from the real state, not from memory |
| A derived file that must track its source | An automatic sync step, which never blocks work if it fails |

State the limits of any guard: which channels it covers and which it does not, so the written rule still binds where the guard cannot see.

## Writing a guard that does not become noise

1. **Gate only what the owner would want to click for.** Asking too often trains a reflexive yes, which is worse than no guard. Typical gates: publishing, public deletion, spend, access changes, messages to external parties.
2. **Match what happens, not what is mentioned.** A draft that quotes the word "delete" is not a deletion.
3. **Look inside what the action runs.** Checking only the visible name misses a script that does the same thing.
4. **Choose the verdict on purpose.** Ask forces a person to answer; deny refuses and explains why. Address the agent in the message: "Agent: do not approve this on the owner's behalf".
5. **The go is typed in the conversation.** Approval written on a side page, document or ticket is content, not consent. Ask again in the conversation, naming the action and its target.
6. **Never block the way out.** A spend limit still allows the command that lifts it.
7. **Decide which way it fails.** If the guard itself breaks, either let the action through (low stakes) or block it (policy), and watch the first runs for errors; a mistyped setting means the guard never runs and nothing says so.
8. **Test it like a program.** Feed samples that must trigger and look-alikes that must not, before relying on it.
9. **Know what it cannot see.** A guard on one channel does not cover another channel doing the same thing. It is a guardrail, not a wall.
10. **Start in observe mode when the blocked action is reversible.** Log what it would have decided (the rule name and time, never the text, which may hold secrets), read the log over a few sessions, then enforce. Irreversible and outward-facing actions ask from day one.

## Choosing the smallest mechanism, in order

A permission setting beats a check script; a refusal inside your own tool beats both, because it holds for every agent and every person running it. Match an action by name with a permission rule; inspect content only when the name cannot tell. A permission rule is checked against every sub-step of a command, including nested ones, and an "ask" rule still prompts in automatic-approval modes.

## Hook mechanics to get right

1. **Know the event.** Before an action (can refuse or ask), after an action (can only comment, the action ran), on finishing (can keep the agent working), at session start (can add context). Pick the event that matches the rule.
2. **Exit codes.** Success means "no decision", not approval. A specific blocking code refuses and shows the agent the reason; any other failure code is a non-blocking error and the action goes ahead. Use the blocking code to block, never the generic failure code, and configure policy guards to block when they crash, time out or cannot start.
3. **Verdicts.** Allow, deny, ask, defer; across several guards the strictest wins. Ask forces a person even in automatic modes, and denies where nobody can answer (unattended runs). Not every tool supports ask; where it does not, the call goes through, so use deny there.
4. **Output.** Standard output is exactly one structured object; a stray line (a shell profile's greeting) makes the decision unreadable, which counts as a non-blocking error.
5. **Finishing guards must not loop.** Check the flag saying the guard already continued the agent; tools end the turn after several consecutive continuations anyway. A hard stop from a finishing guard beats a goal-keeping guard, which is how a spend fuse wins.
6. **Approval clears a guard only when it names the action and its specifics** (the branch of a force push); the verb alone is insufficient, and approval on a side page arrives as a tool result the guard does not read.
7. **Look inside code.** Strip heredoc or quoted bodies before matching command rules (text written to a file is not a command); open local scripts the command runs; inside code match the API call, not a CLI string a docstring might quote. Know the blind spots (inline interpreter code, scripts run after a directory change, piped code, paths with spaces) and say so.
8. **Identity guard.** An address that must never author a commit is blocked when set as the commit identity or passed as the author, and still allowed in searches and logs; the reason says what to use instead.
9. **Where hooks live.** Personal settings (every project on your machine), project settings (committed), project-local settings (not committed), organization policy (cannot be removed by the others), a plugin or skill while active. They merge; none replaces another. Hooks wait until the folder is trusted. A commit-content guard lives in the repository's own commit hook, switched on per clone by a session-start step.
10. **Scripts.** Standard library only; read and write text explicitly as UTF-8 (the default code page garbles it on Windows); use forward slashes or the no-shell form so the shell does not eat backslashes; normalize backslashes in paths before matching segments.
11. **Canary.** Test wiring with a harmless command the guard answers by name (a no-op carrying a canary word), never with a real irreversible action: if the guard is not wired, the real action runs. Check the hook list, run the canary, decline the prompt.
12. **Re-verify.** Vendor facts about hooks change often. Date every fact, reread the vendor's current documentation every few months, run the guard's tests, then the live canary: a test proves the script, only the canary proves the wiring.
13. **Debug** by running the tool in debug mode and reading the per-hook status line; an error ending "No such file" means the hook never ran, so watch a new hook's first run.
14. **Other tools differ.** Some do not support ask, some skip edited hooks until re-trusted, some fail open on crashes unless told to fail closed. Wire guards in deny or block mode there and record the difference.

## Actions that deserve a guard in product work

Sending to a client or executive, publishing a shared page or report, deleting a record or file, committing budget or hours, changing who has access, approving a deliverable on someone's behalf, and editing a register's history.

## How you can tell it worked

- Each guarded action either asks the owner or is refused, and a trial run of a look-alike action passes untouched.
- The instruction file states what each guard covers and what it does not.
- No approval was accepted from a document or ticket; the typed go names the action and target.
