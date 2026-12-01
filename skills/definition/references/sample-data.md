# Sample data (dummy datasets)

Purpose: generate realistic fake data for development, tests, demos and prototypes, with a script so it can be regenerated with different parameters.
Use it when: a team needs data before real data exists, test scenarios need rows (`references/test-scenarios.md`), or a demo must tell a story. Never include real personal data.

## Procedure

1. **Define the dataset.** Entities (users, orders, events, products); columns with types and constraints; row count (default 100); relationships between tables; distributions ("80% on the free plan"); realism constraints (unique emails, chronological dates).
2. **Choose the output:** CSV (works everywhere), JSON (API tests, front end), SQL inserts (populate a test database) or a generator script (reproducible, adjustable).
3. **Generate with a script.** Write a program that builds the data, run it and produce the file. Use realistic values, not random strings: plausible names, valid email format, believable dates.
4. **Respect rules:** unique identifiers; foreign-key consistency; chronological order; business constraints; specified distributions; realistic cardinality (1,000 users do not live in 1,000 cities); realistic price distributions rather than uniform random.
5. **Validate:** counts, uniqueness, null rules, constraint compliance, distribution within tolerance. Report what was checked.
6. **Deliver** with the schema, a five-row sample, files and a quick-start note.

## Script skeleton (language-neutral)

```
config: row count, output name, random seed
column generators: id (prefix + zero-padded counter), name, email, timestamp, category (weighted choice), amount (skewed distribution)
generate(): loop rows, apply constraints between columns (for example category X only with rating 1-3)
save(): write CSV header and rows, or JSON, or SQL inserts
main: generate, save, print how many records were written
```

Use a fixed seed so runs are repeatable; expose row count and distributions as parameters.

## Delivery layout

```
Generated dataset: <description>. Rows, columns, format
Schema: column | type | constraints | distribution
Sample: first 5 rows
Files: data file and generator script
```

## Example specification (shape only)

Customer feedback: id, customer name, email, date within the last 90 days, rating 1-5, category (bug, feature request, complaint, praise), text, product line. Constraints: ratings skewed (40% five-star, 30% four, 20% three, 10% one or two); bugs only with ratings 1-3; feature requests only with ratings 3-5; email domains realistic.

## Good practice

- Make demo data tell a story: a seasonal trend, a retention problem, a power-user segment.
- Offer follow-ups: more columns, a bigger set, related tables (orders for these users), analysis queries.
- Keep data and script in the project's test-data location; do not mix with production.

## How you can tell it worked

- The data loads without errors and passes the stated constraints.
- Running the script again with the same seed gives the same file.
- No value corresponds to a real person.
