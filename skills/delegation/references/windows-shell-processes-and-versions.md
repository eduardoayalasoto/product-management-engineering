# Windows shell: processes, long paths, other tools' versions and re-verifying

Purpose: Stopping background processes, long paths, permissions and locks, the contract of someone else's command-line tool, and the retest table for version-specific facts.

Use it when a server will not stop, a delete or rename fails, a path is too long, or a tool behaves differently on the target machine.

## Background servers and processes

Stop a Windows background server by its process id or listening port. Stopping the task can end only its shell wrapper and leave the server running. Find the server process, stop it, and confirm the port is free before reporting it stopped. Check for leftover child processes and locked files (a held port or a locked log) before a rerun or a cleanup; permission errors on delete or rename often mean a process still holds the file.

## Long paths, permissions and locks

Windows' default path length limit (260 characters) breaks deeply nested dependency trees and generated folders; either keep the checkout near a drive root or enable long paths at the operating-system level and in version control's long-path setting, which needs administrator rights on the machine. Cloud-synced folders can replace internal version-control files with older copies, leaving the repository unrecognised; keep repositories outside synced folders. Tools that need administrator rights (container runtimes, system settings) are often unavailable on managed machines; check before a plan depends on one and prefer a user-level alternative. A file opened by another program (a spreadsheet, a PDF viewer) cannot be overwritten; close it or write a new file and say so.

## Works here, breaks there: someone else's CLI

When you shell out to another program, its version on the target machine is the contract. Local tests and review can pass against tools different from the target's.

1. Probe the target before building on a third-party binary, on the real machine, not the dev box (one command costs a minute). Prefer the oldest surface that answers the question, one every plausible version has. Branch on the exit code, never on stdout: an error can itself be JSON, and treating it as success can report a user called `{`. Encode the older contract in the test fake (reject a flag the way the old version does).
2. A new value on an existing message is not additive. A new message type is additive, since an old receiver does not recognise it and drops it; a new value on an existing field reaches the old handler's default branch. Read what it does with an unrecognised value (reject it, safe; map to a default; or half-handle it), and put the last two behind a capability flag as a new type would be.
3. The dev box's tools are part of what a review can see. Tell the reviewer when the target differs and reproduce the target's behaviour in the test (for example, a newer GNU `mv -n` exits 1 when it declines to overwrite, while the Git Bash one exits 0).

## Re-verify

Retest each version-specific fact before carrying it forward and replace any line whose behaviour changed, with its date. Delete a workaround whose cause is gone instead of keeping it beside the new fact.

| Fact | Retest |
|---|---|
| Analyser stops `cd && cmd`, heredocs or variables | in auto mode on your version, run `cd <dir> && sed -n '1,5p' <file>`, then a heredoc |
| Git Bash converts `/path` arguments | `python -I scripts/probe_argv.py /x` |
| PowerShell splits bare `-c.a.b=c` | `probe_argv.py -c.a.b=c` from each PowerShell |
| 5.1 file-read cmdlet reads ANSI, write adds a BOM | round-trip a UTF-8 file, then run `check_text.py` on it |
| Redirected native stderr is terminating under stop-on-error | a native call that warns on stderr, with stderr redirected |
| An empty environment variable is deleted | set it to `x`, then to empty, then test whether it exists |
| Python pipes use the ANSI code page | print `sys.stdout.encoding` through a pipe |
| A shell tool caps a call at ten minutes | read the tool's documentation or run a long sleep |
| `mv -n` exit code differs between GNU and Git Bash | run it where the target exists on each machine and read the exit code |

## How you can tell it worked

- A stopped server leaves its port free and no stray child process or locked file behind.
- Every version-specific fact has a date and a retest command.
- A third-party tool was probed on the target machine before anything was built on it.
