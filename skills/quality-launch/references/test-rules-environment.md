# Test rules learned from defects: servers, browsers, environment, generated files

Purpose: the rules that stop a suite from testing the wrong build, the wrong environment or a layout it cannot see. Each exists because a green run lied once. Windows-specific ones are marked.

Use it when: a browser suite behaves differently on another machine, an assertion disagrees with source you just edited, you stop a run midway, or you generate test files with tooling. Reading and assertion rules are in `references/test-rules-reading-runs.md`. Browser, layout and same-origin rules are in `references/test-rules-browsers.md`.

## Servers, builds and worktrees

- **Never reuse an existing server.** A reused server can be a build from before your change; a busy port should fail the run loudly. When an assertion disagrees with source you just edited, check what answers the port before changing code.
  - Stopping a shell does not stop the server. On Windows a stopped shell can leave a child process holding the port and serving the old build; find the process that owns the port and stop that one, never one you did not start.
  - A server started by hand is not the harness's server: copy its environment as well as its command (build-time values included) or let the runner start it.
- **Stopping a gate midway leaves orphans** (check scripts, a server, a headless browser tree) that break the next run in ways unrelated to the change. Find and stop what it started before re-running.
- **After merging a dependency update, reinstall locally;** a clean install elsewhere stays green while your local tree holds the old one.
- **Run browser suites one at a time.** The authenticated and visual suites share a server and test accounts, and each resets what those accounts own.
- **A builder sandboxed to a linked worktree may be unable to commit,** because the worktree's index lives in the main checkout's metadata. Allow that folder, or say in the brief that the session agent commits.
- **Never remove a worktree whose dependency folder is a link to another checkout.** A forced removal deletes through the link and empties the other checkout, killing any gate running from it. Delete the link itself first (on Windows, remove a junction with the directory-removal command, which leaves its target), then the worktree; or give the worktree its own install. While a tree is linked, run unit tests only and call that unit evidence, never browser or service evidence.
- **The typecheck covers the tests; keep the include broad.** Test runners transpile without typechecking, so narrowing the include lets test type errors pass indefinitely. Run with no incremental cache: a leftover cache reported zero errors while twenty-two existed. Keep one-off configs outside the include or delete them before the gate.
- **A fixture that listens on IPv4 only fails where the local name resolves to IPv6.** Bind both or connect to the explicit address.
- **A build can edit your configuration file silently,** adding its own type directories to the include list. Commit the globs once for the harness's own build directories; revert that hunk for a one-off build.
- **A build can stop once on a known advisory in the installed framework,** so a browser suite reports only that its server could not start. The fix is upgrading, at once when critical, never retrying past it.

## The harness's environment

- **A worker inherits the environment of the process that spawned it, and nothing after.** A token every worker needs is fetched in global setup, which runs before any worker exists.
- **An identity provider can put a screen in front of yours.** A sign-in that succeeds and a wait-for-address that times out anyway is the symptom of a harness that did not land the account past it.
- **A harness default decides what every test asserts.** A default color scheme can switch every suite's palette with no test edit; pin it and say why.
- **The developer's local environment file is a harness default too: pin every optional setting in the shared server module.** The server loads that file itself and never overwrites a key already set, an empty string included. Pin the off state as an empty string (the code must read it as unset), the on state as an obviously fake value sent to a deterministic stand-in, put a comment beside each pin saying which state it asserts and where the other is covered, and hold it with a unit test: every optional key is pinned or named in an exemption list with a reason. Unpinned, one assertion passes, fails, goes vacuous or becomes a live third-party check depending on whose machine runs it.
- **Everything else writing to the shared development environment is part of the harness:** a background worker, another session signed in as a test account. Scope development's workers away from the test accounts' workspaces and let nothing else use the accounts while a gate runs.
- **A new precondition breaks the harnesses hosted checks do not run.** When a change adds something a person must do before the product starts (stored consent, a connection), search every harness that launches a real instance and make each seed it (seeding models the person's action; skipping the assertion hides the next regression). Run those suites before the release script.
- **Test sign-in the way a new user meets it: with no credential on the machine.** A machine already signed in passes a broken sign-in.
- **Never test against production data or with production credentials.** Only the write-free smoke touches production, and no authenticated smoke ever uses a real user's credentials.

## Generated files

- **A test can arrive broken from the tooling that wrote it.** Each layer a generated file passes through (shell heredoc, interpreter string, file) handles escapes and encoding differently and can rewrite it silently (a backslash-b in a regex turned into a backspace byte). Generate through the fewest layers, prefer a pin whose natural form is positive (an equality that fails loudly on empty), and read the bytes produced, not the source meant.
- **Check a generated or vendored copy against its source by hash** in the build and the suite; hold a generated listing equal to its generator's output and fail on any dangling image reference.
- **Pass commit messages through standard input or a file, never as a quoted argument.** A backtick inside a quoted argument is command substitution: the word is silently replaced by its output, and the message cannot be fixed after publication without a rewrite.

## How you can tell it worked

- A busy port fails the run, and every optional setting is pinned or exempted with a reason in a unit test.
- Layout claims have a geometry assertion and a captured image a person opened.
- Browser suites ran one at a time, with no leftover process from an earlier stopped run.
- A generated test file was read byte-for-byte, not trusted from its source.
