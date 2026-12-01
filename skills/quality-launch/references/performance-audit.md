# Performance audit (static)

Purpose: find what will not scale as data and traffic grow, by reading code and queries. Work built against sample data often works on sample data only. Rank fixes by effort and impact.

Use it when: a release proposes a performance pass, lists or dashboards feel slow, or tables are about to grow by an order of magnitude. Scope and rules shared with the security audit are in `references/static-audit.md`. This is a static review, not a load test.

## 1. Repeated queries and request waterfalls

Find queries or fetches repeated per row and independent calls awaited one after another. Review loops and per-item rendering paths: a list view may run one query for the list and one more for each item. Flag sequential chains that could be batched, joined or run in parallel, and unbounded reads (no limit or pagination) that feed paginated screens. Recommend the specific join, batch query or parallelization that removes the loop.

## 2. Over-fetching in views

Find fields and loads that list or dashboard views never use: wide "select everything" queries, missing pagination, absent lazy loading, redundant loads. Suggest the minimal field set per component or route. Identify database fields the front end never reads.

## 3. Missing or inefficient indexes

For queries, filters and remote calls used in production views, check sort, filter and join conditions on large tables and hot endpoints. Give the specific index definition (columns, order), not "add an index".

## 4. Caching opportunities

Find frequently called paths returning static or rarely changing data and say where front-end or back-end caching helps. Propose a cache only with its invalidation rule; caching without one risks a correctness bug.

## 5. Refute before reporting

Keep a finding only with evidence at a specific location, after trying to disprove it:

- Before flagging an unused field, search for dynamic access that consumes it invisibly: computed keys, object spreads into components, serializers, export paths.
- Before flagging a missing index, check the schema and migrations; primary and unique keys are already indexed.
- Before proposing a cache, cite why the path is hot (rendered on every page load, called in a loop, hit by bots). Caching a cold path adds risk for nothing.

## Universal checks (any kind of software)

- **Repeated work:** scanning, parsing, serialization or I/O performed again where one pass or reuse would do.
- **Growth relationships:** how resource use scales with input size, concurrency and elapsed time. Superlinear growth is the finding, not the constant factor.
- **Retention:** queues, buffers and caches without a bound, eviction or backpressure.
- **Copying and conversion** between representations on a hot path.
- **Serialization and contention:** lock scope and duration, single chokepoints, work held inside a critical section.
- **Amplification:** retries, polling and fan-out that multiply one request into many, checked under failure, not success.

A performance finding needs all three: a reachable workload (input size, rate or concurrency the system will actually meet), a resource cost or growth relationship, and a material consequence (latency users feel, a cost paid, a limit hit, a failure). Without a workload, a nested loop or a missing cache is an observation, not a defect. A loop over a collection with a hard bound of four is not a finding. Label each result as measured or deduced; never invent a timing.

## Finding format

```
[View, route or table]:
  Finding: what is slow or wasteful
  Evidence: location - the query, loop or fetch
  Recommendation: join or batch, field set, index definition, cache with invalidation
  Effort: Low | Medium | High
  Priority: Low | Medium | High
  Expected effect: directional (payload size, query count, load time)
```

Rank by impact per effort: one missing index on a hot table usually beats ten micro-optimizations. End with what is already efficient and what needs runtime profiling to confirm. Do not flag theoretical inefficiency with no growth path.

## How you can tell it worked

- Every finding cites the query, loop or fetch at a current location and a reachable workload.
- Every proposed index was checked against the existing schema.
- Every cache comes with its invalidation rule and evidence the path is hot.
- The report ends with what is efficient and what needs profiling.
