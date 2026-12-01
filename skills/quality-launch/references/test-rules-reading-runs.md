# Test rules learned from defects: reading runs, assertions, fixtures, data

Purpose: each rule here exists because a green run lied once. This file groups the ones you meet while reading a red or flaky run, writing assertions, building fixtures and testing the data layer. The environment, server and browser rules are in `references/test-rules-environment.md`.

Use it when: a run is red, flaky or suspiciously green, you write an assertion or fixture, or you test data-layer denial.

## Reading a red run

- **The gate is the exit code, never the printed counts.** A run can print only green and still be red; a report that quotes counts without the exit code has established nothing. An unhandled rejection inside a fire-and-forget call escapes everywhere except the suite, so the catch on a new such call is not defensive noise.
- **A green run that flakes is not a pass.** Judge a suite on a series. A suite never green reports nothing and hides the next real red. Log a flake in the backlog the first time, naming the step; the second time its fix is due. Load from parallel work exposes a timing race, so a flake only under load is still a race.
- **A check nobody runs rots, and a check left red teaches everyone to stop reading.** When a check is obsolete, delete it in its own change with the reason.
- **A known false failure is fixed by the next release;** a backlog entry alone leaves the gate red at every release.
- **A failure whose duration equals its budget is a hang until shown otherwise.** Read the trace, the network and the whole log body before the failure list: a vendor's error page reaches the code under test as data, so the summary line never names it. Record a cause only when a mechanism explains both the hits and the misses; one correlation is not a receipt.
- **When many unrelated specs fail together, read one failure fully before the rest.** The count says how many journeys share a helper, not how much is broken.
- **A change that deliberately repaints owns every assertion that named the old paint.** Update each on purpose; when a control wears its surface's color, pin what still separates it (its edge contrast).
- **A failure byte-identical after a fix usually means a second copy of what you fixed.** Search for the assertion's words and the fixed value first.

## Writing assertions

- **A fallback in a test is a bug in disguise.** "Try the new way, else the old way" passes exactly when the thing under test is absent. Assert the one true path.
- **Do not assert a control that exists only in some states.** Move the coverage to a harness that has the state; a conditional reintroduces the fallback.
- **A suite that skips must skip loudly:** print why, exit 0 locally; where a require flag is set, the skip becomes a failure.
- **A pin must not pass against a dead branch.** A substring check is satisfied by code that can never run. Assert the whole condition, then apply the dead-branch mutation and watch the pin fail.
- **When a product implements the same surface twice on purpose, hold one table of the implementations** and extend it, rather than one assertion per host.
- **Drive the control a person sees, and wait for the navigation before inspecting where it lands.** A hidden native input behind a styled control, or a selector that still matches the page you are leaving, waits out the timeout and then blames the locator.
- **Find elements by stable identity, never a presentational attribute:** a data attribute or the role and visible name, not tooltip text a UX change may remove. When a change alters presentational attributes, search the drivers for them in the same change.
- **A test that renders a stand-in for a component cannot see the container the real one sits in.** When the claim is about layout or nesting, render the real one.

## Fixtures

- **Record a vendor response from the vendor's development instance;** never hand-write it in the code's expected shape. A handmade fixture agrees by construction.
- **A count pinned to what a fixture happens to produce tests the fixture, not the screen.** Assert the rows the test made, by name.
- **A fixture is a set of branch selections, not a label.** Sharpening one so an assertion can tell bug from fix also moves every other call in the test onto the branch the new value selects; re-read each call or it fails earlier on a refusal unrelated to the assertion.
- **A test must not need two clocks to agree.** A window computed on the machine and checked against timestamps the data store wrote passes or fails by their skew. Take both ends from one clock.
- **A regenerated fixture does not regenerate facts derived from the columns it leaves alone.** List the columns a reset does not write, ask which a screen does arithmetic on (elapsed time, age, "since"), and re-stamp those in the same reset; every assertion passes on this, only the running screen shows it.

## Irreversible identifiers

Take an irreversible identifier only after every fallible step has passed once on the same input. When the identifier cannot be returned, preflight with a placeholder and change only the identifier for the final run; a crash during that run still spends one.

## The data layer

- **A gateway rejection is not proof of data-store denial.** A missing public key skips loudly; a configured key rejected at the gateway fails. Admit the key before asserting the permission-denied code, and run privileged-key catalog assertions independently.
- **A refusal through a remote function call is asserted by status, error code and message together.** A call matching no function signature is answered before any privilege is checked, so a test expecting only "not found" passes against a schema without the function, and a denial probe sent with wrong argument names proves nothing about grants. Call with the real argument names and assert all three.
- **State the target; never inherit it.** The catalog suite's target comes from the connection the app uses. A pair of "link" and "target" flags is not a stated target when the tool's help does not say which wins; connect by explicit connection details and never link the tool.
- **On Windows, hand a command-line tool multi-line SQL through a temporary file,** not as an argument; the shell mangles it.

## How you can tell it worked

- Every reported run quotes an exit code read from the log, and every red run sits beside its green re-run.
- No assertion contains a try-then-fallback or a conditional on a state-dependent control.
- Fixtures were recorded from the real source and assertions name the rows the test made.
- A refusal test asserts status, code and message, and the catalog suite's first assertion proves the product's tables exist.
