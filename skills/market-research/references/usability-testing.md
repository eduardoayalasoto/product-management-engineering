# Usability testing

Purpose: plan, run and report tests in which people attempt real tasks with a design, so you find what blocks them and how badly.
Use it when: a prototype or live flow needs checking before or after release, or you must choose between two designs. Interviews about needs belong to `/pm:discovery`; the scored design review of a finished screen belongs to `/pm:ui-design`.

## 1. Pick the method

| Method | When | Participants | Time each | Output |
|---|---|---|---|---|
| Moderated remote | Deep insight, complex flows | 5-8 | 45-60 min | Rich qualitative |
| Unmoderated remote | Quick checks of simple tasks | 10-20 | 15-20 min | Rates and recordings |
| In person | Physical products, context matters | 5-10 | 60-90 min | Very rich qualitative |
| Quick street test | Fast feedback on one idea | 3-5 | 5-10 min | Rapid impressions |
| Split test | Comparing two live designs | 100+ | Varies | Statistics (`/pm:analytics`) |

**How many:** five people find roughly three quarters of the problems; use five to find the big issues, about three to confirm a fix, eight to ten per design for a comparison, and twenty or more for quantitative claims. Run several small rounds rather than one large one.

## 2. Plan

Turn vague goals into testable questions: "is it easy" becomes "can people finish checkout in under three minutes"; "do they like it" becomes "which of two designs do they choose for this task"; "does it make sense" becomes "can they find the settings without hints".

**Test plan:** project and date; research questions (three at most); who (the user type, number, how recruited, thank-you); method and session length; tasks with success criteria; targets (completion rate, time on task, error rate, satisfaction); schedule for pilot, sessions, analysis and report.

**Pilot first:** run one or two sessions with colleagues. Check that tasks are understood unaided, the session fits its slot, recording captures screen and voice, and the questions make sense.

**Consent and data:** get consent for taking part and recording, keep recordings secure, and follow the retention rules (`/pm:legal-privacy`).

## 3. Design the tasks

Formula: **scenario, goal, success criterion.** Example: "You are planning a trip next month. Book a hotel for three nights within your budget. You are done when you see the confirmation page."

| Poor task | Why | Better |
|---|---|---|
| "Find the settings" | Leads the person | "Change your notification preferences" |
| "Use the dashboard" | Vague | "Find how many sales you made last month" |
| "Click the blue button" | Prescribes | "Submit your order" |
| "Do you like this?" | Opinion | "Rate how easy that was, 1 to 5" |

Order: warm-up (easy), core flow, secondary flow, edge case (for example a failed payment), free exploration. Types: exploration (first impressions), specific (core function), comparison (which menu would you use), stress (what if it fails).

## 4. Moderate

- **Think aloud:** "As you work, please say what you are looking at, thinking and trying to do. We are testing the design, not you." Prompts when silent: what are you thinking, what do you expect to happen, what are you looking for, tell me more.
- **Situations:** asked for help, "what would you do if I were not here"; stuck, "what are your options" and wait about 30 seconds before any hint; apologizing, "you are doing fine, the design is on trial"; off task, "interesting, let us come back to the task"; criticizing, "tell me more" without defending.
- **Neutral wording:** ask "how was that" not "was that confusing"; "what do you think you should do" not "the search is here"; "what happened there" not "did you notice the tooltip".
- **After each task:** how difficult was it (1-5), what, if anything, was confusing, what would you change. **At the end:** what stood out, best and worst part, would you use it and why.

## 5. Analyse

**Severity:** 4 critical (prevents the task), 3 major (serious difficulty, nearly gives up), 2 minor (hesitation, recovers alone), 1 cosmetic (noticed, no effect). **Priority = frequency x severity**, where frequency is participants affected out of participants.

Signals: completion under 80%, time over twice the expected, error rate over 20%, satisfaction under 3 of 5; the same confusion in three or more people; workarounds; requests made mid-task. Common targets: completion above 80%, time within twice expected, errors under 15%, task satisfaction above 4 of 5, a standard usability questionnaire score above 68.

**Issue record:** id, severity, frequency, task, time in session, what happened (factual), quote, hypothesis for why, recommendation, who is affected.

## 6. Report

Summary: who took part and how, the tasks, three key findings with impact, results against targets, three top recommendations. Per finding: title, severity, frequency, tasks affected, what happened, evidence (participant ids and quotes, time in recording), impact, recommendation. Per task: completion, time, errors, satisfaction against target.

## 7. Session checklist

Before: plan final, tasks piloted, recording tested, consent form ready, prototype reachable, note template ready. During: consent, think-aloud explained, recording on, one task at a time, ratings after each, debrief, thanks. After: notes organized, recording saved, first impressions written, issues logged.

## How you can tell it worked

- Every task is a scenario with a success criterion, was piloted, and contains no instruction that names the control to use.
- Each finding carries a severity, a participant count and evidence.
- The report states results against the targets set in the plan and ends in prioritized recommendations.
