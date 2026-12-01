# Captures and the exploratory pass

Purpose: keep the visual harness and the person who looks at it worth something. A capture is a picture a spec took of a screen; the exploratory pass is a person opening the running product and going looking. A release needs both, because each is blind to what the other sees.

Use it when: you set up or change captures, read a gallery, plan the pre-release look, or retire a suite. What to look for (widths, states, themes, roles, the 320 px floor, what a screen may claim) is in `/pm:ui-design`.

## Why both

- **A capture pass finds what no assertion can see, including a state nobody styled.** When a capture finds a defect, check whether a test is agreeing with it (a test pinned the primary fill on the disabled control whose missing style the capture exposed).
- **A capture pass is a checklist; a release also needs an exploratory one.** A fixed list cannot reach what it never names, and a capture is not a judgment. Before release, explore changed screens and affected shared surfaces, including third-party renders. Sweep the whole product at go-live or after broad interface changes. Use an account for each affected role in one organization (in the individual shape, one account per test user); an admin sweep never sees the second role's screens. Cover applicable lifecycle states, themes and widths, the signed-out surface where applicable, and feed discoveries back into the captures.

## The release set is a budget, not a matrix

- **Screens x widths x themes x states x roles multiplies until nobody can read the gallery, and a gallery nobody reads is not evidence.** Keep the release set to a fixed number of rows, each naming one width and one theme, crossed with nothing, split into standing and rotating rows. **Guard the count in the spec** so a new row must name the row it displaces. The full sweep is an instrument run on request, not a release step.
- **A row earns its place with new pixels, not a new assertion.** A page rendering many states at once needs one row; find duplicates by hashing the images, not by reading scenario names.
- **Say which cell you are not buying.** Write the uncovered cell and why it was cheapest to drop into the coverage map's gaps, as the first candidate for the next rotation.
- **A green capture run proves completion, not coverage.** Read the row names against what the release changed before calling the pass done (three rotating rows anchored on different cards of one page were the same picture while a whole editor had no row).

## Reading a capture

- **A capture proves a screen was seen, not that it matches the system.** A frame cannot say what its spacing was supposed to be, so a defect identical in every release reads as that screen's style. Look at it beside its siblings (the product's other forms, lists, dialogs): the comparison is the instrument. Fix a mismatch with the kit primitive that owns the pattern, never with a number invented for the screen.
- **A layout or performance finding is a hypothesis until measured on the running build, and the measurement settles it either way.** Stylesheet arithmetic can be right with a false conclusion (a flex item's automatic minimum is its content, so wide cells may shrink instead of overflow). Measure the copy, not the container, and compare it with what sits beside it, since matching box edges can be produced by the defect itself. For performance, measure both builds: the baseline from the previous version in its own worktree with its own install, one script against both, numbers written down before and after. The measurement can retire the fix you proposed.

## Where captures live

- **Artifacts a person is meant to look at never live inside a runner's output directory.** The runner empties it at the start of every run, even a run of one test. Put captures beside it: traces are scratch space, pictures are evidence.
- **A shell left standing inside that directory stops the runner clearing it** (Windows refuses to remove a process's working directory), and partial cleanup can mix two builds in one gallery. Reach in by path rather than changing into it.
- **Read the gallery the run generated, not the folder.** A directory that accumulates keeps an older image under a current row's name; list by time (newer than the run's start) and, when the gallery is the deliverable, re-run the whole suite, never a filter.

## Sweeps and the suite outside the gate

- **A sweep photographs only the states its script can reach,** and its action order can put one out of reach. When a change adds a state, check the sweep can still be in it.
- **A suite outside the gate rots silently, and "do not touch the tests" is how you break the camera.** A screen's captures are part of its surface: update the visual specs in the same stage, and run the visual suite at the end of every phase that changes a screen.
- **Retiring a suite orphans the coverage that lived only in it.** Before a suite stops running, list features whose only test at some layer was in it; move what matters into the gate and write the rest into the gaps.
- **Read the visual run's result from its log:** have the runner print its exit code as its last line (for example `VISUAL_EXIT=<code>`) with the image count, and record both in the coverage map beneath the gate runs.

## How you can tell it worked

- The capture spec guards its row count, and a hash check shows no two rows with the same pixels.
- A person opened every image of the release set and a changed screen's row exists.
- The coverage map lists the capture cells not bought, and the visual exit line with image count.
- No capture sits inside a runner output folder.
