# Budgets, prose versus code, and the working rules

Purpose: the budget discipline for instruction files, when a rule becomes a check, how to write a rule, the working rules every product file carries, and when a memory graduates.
Use it when: you set budgets, add a rule, or write the working-rules section of the entry file.

## Budgets: every file short enough to read in full

- **Each instruction and area file has a word budget, held by a check that runs.** Keep budgets in one root file mapping paths to word counts; the checker fails on an over-budget file or a key that matches no file. Start at the current count rounded up when a session can read the file in full; otherwise propose the cut and the resulting budget, and the owner decides.
- **One in, one out.** Every edit replaces or tightens before adding. Only the owner removes a rule's text: tighten wording without dropping a condition, exception or receipt; or move the rule to its fire point leaving a pointer; or add its test and propose removal. A move is not a removal.
- **Every added rule has a receipt:** date and what happened, or the owner's words and date; add a review month, and at release put each rule past its review month to the owner to keep or remove. Never retire a rule guarding secrets, production or an irreversible or outward-facing step for want of a new incident: those rules work by preventing incidents.
- **Budget each new area file the day it is made,** except data nobody is told to read in full.

## Prose versus code

Before encoding a rule, ask whether compliance depends on memory at the decisive moment. If yes, prose will lose; use a required argument, script, validation or test that runs. Writing a rule down feels like fixing the problem, which hides the reflex. Keep prose for taste and judgement, short and routed to. When the entry file states a rule held by code, it says what holds it ("the configuration schema runs at build; a test refuses currency literals"), so the sentence documents a guarantee instead of asking for one. A confirmed code defect is fixed in code, never answered with a convention for working around it. Forms a code path takes: a configuration check at build time; a source guard test; a test pinning a document to code (a privacy page checked against the providers the code reaches); a wrapper that refuses an empty review range; a required argument on a release script; a validator for the instructions themselves (every document reachable, every skill's frontmatter valid).

## Writing a rule

- **Cite the violation first.** A rule earns its place with evidence of a real failure; patterns from an outside style guide or linter are ideas, not rules.
- **Keep each receipt's date and what happened,** naming the product by kind. The reason is the sentence a later reader can check and find false.
- **Prefer replacing or generalizing a rule to adding one;** if the same check keeps firing, fix the principle upstream.
- **Codify only when "is X present? yes or no" gives a useful answer;** codifying judgement flattens it into checklist behaviour.
- **Date what a platform did or required** ("verified on", "observed") and correct its line when it changes; never leave old and new side by side.


## Working rules every product file carries

- **Read the instruction file before the first plan.** The plan is where an unread rule does its damage.
- **Apply defaults without a questionnaire.** Ask only when a default's builder is unavailable with no fallback, and get the owner's clear go each time before anything irreversible or outward-facing.
- **No play-by-play:** plan, build, summarize once; status lines only when blocked or when a run will take long.
- **Commit messages go through standard input or a file, never an inline quoted argument.** Backticks inside inline quotes are command substitution; the text vanishes silently (a commit once landed reading "... sends , so").
- **A fix that carries an exclusion says in its comment why the excluded case does not need it.**
- **A comment stating an invariant about a value protects only its file;** list every route that can receive the value and check each.
- **When a flag's meaning widens, rename it to what it does** and keep each call site's reason in a comment.
- **When the file is silent, apply skill defaults, then decide and report.**
- **Report a document's disagreement with code you did not change;** the owner picks which side moves.
- **Tests and document lines are part of the change, never a later step.** A bug fix lands with a regression test that failed before.
- **Read the exit code from the log, never the notification.**
- **An inherited report is a claim, not evidence:** rerun the gate before repeating a count.
- **The session that wrote the code never clears it;** get a fresh independent review before every deploying push.
- **If a delegation brief would be nearly as long as the diff, write the diff** (`/pm:delegation`).
- **Before handing the owner a task, do every part you can** and pass up only what needs a person (a dashboard-only click, money, taste).
- **A generated secret is generated and named in the summary,** never an empty placeholder.

## Memory to instructions

Promote a memory into the file (or the document its row opens) when it states a factual rule for every future task of a type, has been confirmed twice or survived a postmortem, and losing it would cause a repeatable mistake. Then delete the memory: two copies drift. Keep in memory: facts about the user's role, project-state facts that decay, pointers to external systems, tactical workarounds for ephemeral bugs.

## How you can tell it worked

- Every file has a budget and a check that runs.
- Each rule has a date and a reason, and rules that depend on memory are held by a check.
- A graduated memory was deleted, not left beside its rule.
