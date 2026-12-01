# Summarizing sources: single summaries, comparisons and citations

Purpose: digest papers, articles and reports you already hold into short, honest briefs, compare several sources, and list citations without inventing details.
Use it when: you must read more than you can quote, compare conflicting sources, or assemble a reference list. It works on supplied documents only; finding new sources is a separate task, and digesting what people said is `references/research-synthesis.md`.

## 1. Single source

**Pick the structure by source type**

| Type | Structure |
|---|---|
| Academic paper | Introduction, methods, results, analysis, discussion |
| Web article | Claim, evidence, implication |
| Technical or industry report | Summary, scope, key data, method, recommendations, relevance to you |
| Documentation | Reference summary: purpose, key objects, constraints, examples |

**Brief layout:** title, authors, date, source type; key thesis (one or two sentences); key findings (each with its evidence and where it sits in the source: section, page or quote); method (data, sample, approach); limitations; actionable takeaways; notable quotes with location.

**Never invent.** A missing author, date or sample size is written as "not stated". Every finding cites a location. Undated sources lose credibility points and are flagged.

## 2. Rate the source

| Dimension | High | Medium | Low |
|---|---|---|---|
| Credibility | Peer reviewed or established author | Reputable outlet, known author | Unknown author, no review |
| Evidence | Large sample, rigorous method | Moderate data, sound approach | Anecdote, opinion |
| Recency | Within 2 years | 2-5 years | Over 5 years; may be obsolete in a fast field |
| Objectivity | No conflicts, balanced | Minor affiliations disclosed | Funded by an interested party, one-sided |

Four highs: cite with confidence. Two or more mediums: cite with caveats. Two or more lows: verify independently before citing.

**Quality signals by type.** Papers: a reviewed venue, reproducible method, effect sizes and intervals, limitations stated, conflicts disclosed. Articles: an author with expertise, verifiable sources, several perspectives, a clear date. Reports: a clear data method, disclosed sample, recognized publisher. **Red flags:** no method section; claims without data; funding by someone who gains from the result; a "report" that is really a product advertisement; a single small unrepresentative sample; conclusions far beyond the data; sensational headline against a measured text; undisclosed sponsorship.

## 3. Compare two to five sources

Build one table: central thesis, method, key finding, sample or scope, credibility, recency, one column per source.

Then synthesize: where sources **agree** (stronger signal), where they **disagree** (name the strongest evidence on each side; investigate), what **none** addresses, and the weight of evidence. Brief layout: consensus findings, contested points, gaps, recommendation. A comparison needs at least two sources; with one, ask for another.

For five or more sources write a thematic review: one section per theme with the sources that address it, what they agree on, where they differ and how strong the evidence is; or organize by period (to show change) or by method (for method papers). Check that every source landed in a theme, gaps and contradictions are visible, and the state of knowledge is summarized with next questions.

## 4. Citations

Run `scripts/extract_citations.py` (`references/scripts.md`) on the text to list identifiers, web addresses, author-year mentions and numbered entries. Then:

1. Check the list against the document and add what the patterns missed.
2. Flag incomplete entries (year, author or title missing); never fill gaps from memory.
3. Classify each as primary (original data or research), secondary (reviews, analyses, commentary) or tertiary (textbooks, encyclopedias).
4. Format in the style the audience expects.

| Context | Style |
|---|---|
| Business, social sciences, internal reports | Author-date style (default) |
| Engineering and computing | Numbered style |
| Humanities | Note-bibliography or author-page style |
| General academic (UK) | Author-date variant |

Pattern for author-date: Author, A., and Author, B. (year). Title of article. Periodical, volume(issue), pages. In text: (Author and Author, year) or (Author et al., year) for three or more.

## 5. Check before delivering

1. Every finding cites a location in the source.
2. The citation count in your list equals the extractor's total, or the gap is explained.
3. Each source has the four-dimension rating, and weak sources are flagged.
4. A comparison has one row per dimension and one column per source.
5. Nothing is invented; missing metadata reads "not stated".

## How you can tell it worked

- Each brief cites where in the source every finding came from, and says "not stated" where data is absent.
- Every source carries a rating and weak sources are flagged, not silently used.
- Comparisons show agreement, disagreement and gaps separately.
