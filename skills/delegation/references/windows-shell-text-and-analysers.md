# Windows shell: encoding, line endings, passing text and command analysers

Purpose: How Windows tooling silently damages text, and how to pass text and avoid permission prompts from command analysers.

Use it when output comes back garbled, a diff is clean but tests fail, or ordinary commands stop for approval. Shell and path traps are in `references/windows-shell.md`.

## Encoding and line endings

1. Never edit a UTF-8 file through Windows PowerShell 5.1's file-read cmdlet. It decodes with the ANSI code page, so a read-replace-write pipeline gives every section sign a stray character and turns every em dash into three garbage characters; the encoding flag on the write only makes it look safe, because the damage is on the read. The write also adds a byte-order mark and trailing CRLF.
   - Edit with the agent's own editing tool, and pass command-line text as a file (a body-file option, or a file-reference form that reads bytes).
   - Detect damage with `python -I scripts/check_text.py <files>`, which flags mojibake, BOM, CRLF and invalid UTF-8.
   - Restore the last good version from version control and redo the edit. Do not reverse double encoding: the code page's 0x80 to 0x9F range does not round-trip, so reversal loses characters.
2. Configure Python's piped text as UTF-8 explicitly. Otherwise pipes use a locale code page (a Central or Western European one). Set `PYTHONUTF8=1`, or reconfigure stdout and stderr and decode stdin as UTF-8 bytes in piped scripts.
3. A tool or delegate can rewrite line endings behind a clean diff. An auto-conversion setting can normalize on commit while leaving the working tree wrong even though the attributes file specifies LF, so source-anchored tests fail in a file the batch never touched and mislead a delegate into blaming the checkout. Check tracked working copies with the version-control listing that shows end-of-line info and grep for working-tree CRLF; use `check_text.py` for untracked files (a plain grep for carriage returns is unreliable under Git Bash); fix with `check_text.py --fix-crlf <files>`, which changes nothing else.

## Text and commit messages passed to a command

- Write command text to a file and pass it by path: a commit file option, a body-file option for code-host commands, or a field reference to a file. The shell expands nothing in the file and an analyser has nothing to infer.
- Write text containing backslashes with the file tool. Run scripts by path and pass other text by path. Skip heredocs even with a quoted delimiter, because a Windows bash tool can strip an escape. A quoted-delimiter heredoc is acceptable where your version accepts it, but older analysers read heredocs as obfuscation and prompted; retest on your version.
- Never use `-m` with backticks, and never use text that came through PowerShell 5.1's file-read cmdlet.

## Command analysers and permission prompts

Make every path, directory and write target literal in the command so the analyser never has to infer anything. If an ordinary command stops for manual approval, try the harmless probe `cd <dir> && sed -n '1,5p' <file>`; if it still reproduces, apply the workarounds below and retest on every tool upgrade, dropping the ones whose cause is gone.

| Avoid | Prefer |
|---|---|
| `cd <dir> && <cmd>` | absolute paths, or the tool's directory flag |
| variables holding a path and used in a redirect | the literal path inline |
| a loop writing numbered log files | the loop inside a script invoked by its literal path |
| parentheses or equals signs inside quoted prose | plain words |
| a heredoc fed to a command | the text in a file passed by path |
| backslashed paths | forward slashes |
| one command naming many paths or exceeding about ten thousand characters | several calls; long briefs in a file |
| `grep`, `cat`, `ls` through the shell | the agent's own search and read tools |

Keep independent steps in separate calls; use a semicolon instead of `&&` when steps are independent, since every extra `&&`, pipe, glob and quoted regex raised the odds of a prompt. Use directory flags for commands that resolve configuration from the working directory (a package manager's prefix option, version control's `-C`, a node run by absolute script path, a working-directory flag on delegate CLIs): a standalone `cd` out of the session's project root is bounced on the next call. A script is fine for moving a loop out of the command, but never use one to hide a safety-relevant flag; it stays on disk and gets read.

Auto-mode rules, which are not Windows-specific: an auto-mode setting may be read only from user-level settings, never from a project's checked-in settings, so a repository cannot grant itself rules. When extending an auto-mode array include the built-in defaults marker, otherwise the array replaces the built-in list and silently drops protections such as force-push and production-deploy blocks. Read the effective denial reason from the tool's recently-denied view, since the agent may see only "blocked by classifier".

## How you can tell it worked

- `check_text.py` over the changed files reports no mojibake, no byte-order mark and no unintended CRLF.
- Commit and body text is passed by file, not through backticks or a heredoc.
- Commands name every path literally and use directory flags instead of a standalone cd.
