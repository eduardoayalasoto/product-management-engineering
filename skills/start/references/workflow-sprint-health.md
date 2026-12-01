# Flow: sprint health check

Purpose: review a team's sprint health end to end: gather the records, score the sprint, forecast, read the retro follow-through and leave one to three actions. It follows the sprint flow and uses the Scrum skill's scripts.
Use it when: a sprint just closed, the team asks "are we getting better?", or delivery feels unpredictable and you want evidence before a retro or a status report.

## Steps

1. **Pick the scope.** Which team and sprints (the last six if available). Read the profile for sprint length and folders (`/pm:profile-setup`). If there is no sprint register yet, create one from `/pm:work-system-setup` and fill the closed sprints from the plan and the minutes before going on.
2. **Gather the records.** Sprint register (committed, completed, carried over, health), impediment register (raised, resolved, owner), last retro actions with their state, decisions that changed scope (`/pm:records`). Note team changes and holidays per sprint, because they reset baselines (`/pm:capacity-changes`).
3. **Build the input file.** Map the records to the JSON the scripts expect (`/pm:scrum`, scripts reference); use roles, not names. Mark any field you could not find; do not fill it by guess.
4. **Score health.** Run the sprint health scorer; read the overall score, the grade, the per-sprint trend and the intervention order. List the dimensions it could not score and why. (`/pm:scrum`)
5. **Forecast.** Run the velocity analyzer; read the trend, the volatility and the confidence bands; test the next milestone with its target option. If there are fewer than six sprints, say the bands are wide. (`/pm:scrum`, velocity forecasting reference; baseline metrics in `/pm:analytics`)
6. **Check follow-through.** Run the retro analyzer; compare completion of past actions, persistent themes and the maturity stage with what the team says. Treat keyword results as prompts, not findings. (`/pm:scrum`)
7. **Cross-check with risks and dependencies.** Impediments that recur or reach other teams become risks or dependency rows (`/pm:risks`, `/pm:dependencies`). Large scope change goes in the change register.
8. **Interpret with context.** Combine numbers with observation: stage of the team, safety, workload. When the data and the team disagree, ask before concluding. Safety and conflict tools: `/pm:scrum`.
9. **Decide the interventions.** Take the top dimension by lost weighted points and agree one to three actions, each with owner, date and success signal. Fewer if past actions were mostly not done. Put them in the plan or the task manager (`/pm:cadence`).
10. **Report.** Write the sprint report in the same structure each time, with the data behind each number and the traffic light and its criterion (`/pm:cadence`, `/pm:stakeholders` for external voice). Leave it as a draft for the accountable person to confirm. Record the sprint in the register (`/pm:records`).

## Output

- Health score with grade, per-dimension values and dimensions not scored.
- Forecast: range with confidence, target probability, number of sprints behind it.
- Retro follow-through: completion rate, persistent themes, maturity stage.
- Interventions: one to three, with owner, date and signal.
- Open risks, dependencies and scope changes raised.

## Watch for

- Using one good sprint as the baseline; use the three-sprint average.
- Treating velocity or the score as a target or comparing teams.
- Filling missing data to get a number.
- Presenting scores as a verdict on people.

## How you can tell it worked

- The report states the number of sprints used, the dimensions not scored and the data source for each figure.
- The forecast is a range with confidence levels, never a single total.
- One to three actions exist with owner, date and success signal, and they appear in the next sprint's plan.
- Risks, dependencies and scope changes found during the check are registered, not only mentioned.
