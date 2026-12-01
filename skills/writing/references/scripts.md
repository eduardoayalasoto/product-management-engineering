# Scripts

Purpose: document the mechanical sweep for the final check. It is standard-library Python 3.9+, uses no network, never rewrites text and runs with `python -I scripts/sweep_tells.py --help`. Adapted from an MIT-licensed project; see NOTICE.md.

Use it when: you reach step 2 of the final checks in `/pm:writing`, the mechanical sweep, on any draft that came from or through a model, or when a reviewer says a text "sounds machine-written".

## sweep_tells.py

```
python -I scripts/sweep_tells.py FILE
python -I scripts/sweep_tells.py - < draft.txt
python -I scripts/sweep_tells.py FILE --json
```

It counts what eyes miss:

- long dashes and semicolons;
- stock vocabulary and phrases (the lists in `references/tells.md`), the marketing register, filler transitions at a sentence start;
- pause-and-point lines, restating and engagement closers, the "not just X but Y" contrast;
- filler hedges, op-ed attribution verbs, chat residue ("great question", "I hope this helps");
- bold-label starts and exclamation marks;
- the sentence-length band (the share of sentences within five words of the median, with advice to merge short ones or vary length when it is 70 percent or more) and the share of sentences opening with The, It, This, That or You (flagged at 40 percent).

## How to read it

- **It flags; it never rewrites.** A hit is a prompt to look, not a verdict. A single hit is weak evidence; several in one passage are the tell.
- **Leave a word alone** inside a quotation, a product name, or a passage that discusses the word.
- **Fix the strongest tells first** (`references/tells.md`), then rerun; counts that stay high after a rewrite mean the structure is still the draft's, so write again from the fact list rather than patching sentences.
- **Run it after the fact audit, not instead of it.** The sweep cannot see a changed number, a stronger certainty or a swapped actor.
- It also helps check text you did not write: it never claims anything about authorship, and no sweep makes text undetectable to a detector.

## How you can tell it worked

- `python -I scripts/sweep_tells.py --help` prints usage and exits 0.
- On a paragraph containing "Furthermore", a semicolon and "delve", the output lists each under its label; on clean prose it prints only the word count and the sentence statistics.
- After a rewrite, the flagged counts for dashes, stock words and filler transitions are zero or each hit is a deliberate quotation.
