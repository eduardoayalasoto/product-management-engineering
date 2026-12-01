# Survey design

Purpose: take a survey from the decision it informs to the analysis plan, or review an existing survey against clear rules.
Use it when: you need to know how common something is across a population, measure satisfaction over time, or test a pricing or concept question. Send a survey only when you know which decision it informs.

## Is it a survey at all?

| You need | Use |
|---|---|
| Why people do something, in their words | Interviews with a handful of people (`/pm:discovery`) |
| How common something is across a population | A survey (this method) |
| What a group in a room thinks right now | A live poll; report it as the room's view, not a sample |
| Whether people can use something | A usability test |

Surveys people answer in their own time use a form tool or an in-product prompt; use whichever your organization already supports.

## Kinds of product survey
- **Market research**: data from the market, not only customers (for example a price sensitivity survey); usually follows interviews.
- **Product analytics**: standard measures asked the same way over time (CSAT, effort score, NPS).
- **Product validation**: testing a prototype or flow.
Most surveys mix closed questions (counts) with a few open ones (reasons).

## Before writing a question
1. Write the decision, then the research questions. Every survey question maps to a research question, or it goes.
2. Choose who answers from the goal, not from who is easy to reach. Surveying only last month's active users leaves out those who left (coverage error).
3. Interview a few people first for market research surveys: you learn their words and the options you would miss.
4. Pilot with a small group: will they finish, understand, and are they the right people.

## Writing questions
1. Go from broad to specific: category before product, product before feature.
2. Keep each question short and plain; cut introductions nobody reads.
3. Write as people talk ("Where do you live?").
4. Ask what people did, not what they think they do: "How many times did you post in the last 7 days? 0 / 1-2 / 3-4 / 5 or more", not "How often do you post? Regularly / Sometimes".
5. Do not lead: "Did this article help you solve your problem?", not "How helpful was this article...?".
6. Give each opt-out its own option: "None", "Other", "Prefer not to answer".
7. Put the qualifier first: "During your last shopping session, how easy was it to find what you wanted?"
8. Order options on purpose: alphabetical for brands, chronological for steps, random for unrelated items, reverse a scale for half the respondents where possible.
9. Use five-point scales by default; up to about seven can discriminate slightly better at more effort. Keep established scales as validated (for example 0-10 for NPS).
10. Make numeric options complete: digits, start at 0, no gaps or overlaps, cover the largest answer; break ranges at round numbers.
11. Use a grid only if every row takes the same options.
12. Avoid negations: "The interface is confusing", not "isn't intuitive".

## Getting answers
Response depends on perceived effort, reward, trust, relevance, audience, channel, design and timing. Keep it short (many product surveys are one to three questions; longer ones under about 5 to 10 minutes). Send from a person, not a no-reply address. Send one or two reminders. Do not interrupt a task in progress. Quality beats count.

## Pitfalls
- **Non-response error**: only delighted and furious people answer; improve the reward and contact a few non-responders.
- **Low-quality answers**: identical answers across a grid, impossibly fast completion, empty answers ("ok", "n/a"), odd numbers of picks. Add two or three quality checks to a short questionnaire and ten or more to a long one; expect a small share of poor completes (about 5%) as an expectation, not a quota. Flag responses that fail several checks, review them, exclude on stated criteria, and report how many were excluded and why.
- **One-number reports**: cut by plan, market, tenure or region before concluding.

## Templates
- **Effort**: "When using [product or feature] to [task], how much effort did you personally have to put in?" Very low / Low / Moderate / High / Very high.
- **Satisfaction**: "Overall, how satisfied are you with [product or feature]?" Very satisfied / Somewhat satisfied / Neither / Somewhat dissatisfied / Very dissatisfied / Not applicable.
- **Recommendation**: "On a scale of 0 to 10, how likely are you to recommend [product] to a friend or colleague?" It measures attitude, not behaviour.
- **Job importance and satisfaction**: "When [job step], how important is it that you can [desired outcome]?" and "...how satisfied are you with your ability to [desired outcome]?", each on five points plus Not applicable.
- End with one optional open question: "Anything else you'd like to share?"

## Output
1. Decision and research questions. 2. Who is asked, how reached, coverage gaps. 3. Questions mapped to research questions. 4. Pilot plan and what would change the survey. 5. Analysis plan: segments, and coding of open answers (`references/sentiment-analysis.md`). When reviewing a survey: list each problem, the rule it breaks and a rewritten question.

## How you can tell it worked
- Every question maps to a research question and the decision, and a pilot ran before full send.
- The report states who was asked, how many answered, and coverage and non-response gaps beside results.
- Results are cut by segment, and excluded responses are counted with the criteria.
