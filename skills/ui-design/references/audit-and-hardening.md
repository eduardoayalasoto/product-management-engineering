# Critique, audit, hardening and polish

The pre-release checks for new or materially changed journeys and kit changes: screenshot critique, scored audit with severities, hardening against hostile inputs and failures, and polish order.
Use it when the full visual checks are due (`references/review.md`).

## Screenshot critique (per screen, three rounds at most)

Capture at 1440, 768, 390. Answer in writing: Is the biggest thing the answer? Do edges line up? Is colour only on data, status and the one primary action? Do numbers add up and align? Do zeros and dashes read right? Do legend swatches match marks? Does the phone layout fold correctly? Fix the worst three, look again. If a problem shows in a screenshot, it is real, whatever the code says.

## Scored audit and severity

- Five dimensions, each 0-4: accessibility; performance; theming (hard-coded colours, broken dark mode); responsive (fixed widths, small targets, sideways scroll, text scaling); implementation integrity. Out of 20: 18+ excellent, 14+ good, 10+ acceptable, 6+ poor, below 6 critical.
- Each finding names severity, location, impact, the standard broken and the fix; never report an unverified finding.
- **P0** blocks the task: fix now. **P1** significant difficulty or breaks WCAG AA: fix before the review or release the audit ran for. **P2** an annoyance with a workaround: next pass. **P3** polish. Tie-break: would a person contact support about this? If yes, at least P1.
- Heuristic critique: Nielsen's ten heuristics, 0-4 each (most real interfaces land 20-32 of 40); at most four visible options at a decision point; walk the primary action as a power user, an accessibility user, a first-timer and a distracted mobile user. Cognitive-load failures: 0-1 low, 2-3 moderate, 4+ critical. Write the critique before reading any automated detector output.

## Harden and polish

- Test inputs: 100+ character names; empty and one-character text; emoji, right-to-left, CJK and accented text; huge numbers; 1,000+ items and 50+ options.
- Each API failure has its own state: 400 validation, 401 to sign-in, 403 permission, 404 not found, 429 rate limit, 500 generic with a way to get help. Leave 30-40% room for translated text; use locale-aware number, date and plural handling. Click submit ten times fast; keep typed input on error; one failed component never blocks the screen; zoom to 200%; an interrupted drag clears its state.
- Polish order: broken tasks and inaccessible paths; missing states; flow, responsive and kit drift; visual and motion inconsistencies; code cleanup. Classify each drift first (missing token, one-off, conceptual mismatch, local defect). Every control has default, hover, focus, active, disabled, loading, error and success behaviour. Promote reusable values to tokens; do not abstract one local exception. Read your own diff for churn.
- Refuse: nested cards, eyebrow labels, gradient text, coloured side borders over 1 px, decorative glass, sparklines standing in for content, emoji as icons, a modal for a task needing neither interruption nor protected focus. Fixed type scale, 150-250 ms transitions, overlays that escape clipping. "If the save button looks different in two places, one is wrong."
- Hand-checks: lines over about 80 characters, leading under 1.3, skipped heading levels, text under 12 px, wide tracking on body text, the same literal text three times in one card.

## How you can tell it worked

- A scored audit exists with severities and locations, and no P0 or P1 is open.
- Each screen passed the critique in three rounds or fewer.
- Every control has all eight behaviours defined, and each API failure class has its own state.
