# Running agents and scripts on a Windows machine

Purpose: Shell, path and quoting traps that make a command mean one thing on one machine and another on the next. The common root is the environment nobody measured. Encoding, command analysers and text passing continue in `references/windows-shell-text-and-analysers.md`; processes, long paths and tool versions in `references/windows-shell-processes-and-versions.md`.

Use it when a path is rewritten, a flag is split in two, a script works on one machine and breaks on another, or a delegated agent reports a failure you cannot reproduce.

## The rule behind all of it

When something works here and breaks there, suspect the environment you did not measure. A Windows agent runs through Git Bash, PowerShell or the classic command prompt. Each splits arguments, expands characters, converts paths and decodes text differently, so a command that is right in one can pass with a different meaning in another. Hold the invocation constant (shell, tool version, path spelling, line endings) before blaming configuration. Date every version-specific fact and retest it before relying on it.

## First, know which shell runs the command

- Many agent tools use Git Bash (an MSYS2 shell) when it is installed and fall back to PowerShell when it is not, and some let PowerShell become primary. Confirm which one your tool actually uses.
- Shell-form hooks and scripted commands may run through a different shell from the interactive one (PowerShell on some tools, a separate Windows-specific command field on others). Check each tool's documentation for the hook side (`references/guardrails.md`).
- Windows PowerShell 5.1 (`powershell.exe`) ships with Windows. PowerShell 7 (`pwsh`) is a separate install and often absent. An instruction that says `pwsh` fails where it is missing.
- Measure instead of reasoning: run `python -I scripts/probe_argv.py <the same arguments>` in the same shell. It prints exactly what the program received, its working directory and the encodings of its pipes (`references/scripts.md`).

## Paths

1. Use forward slashes in anything a bash shell reads. Backslash is an escape there. `C:/tools/python.exe` works on Windows. Backslashes also confuse some command analysers and cause needless permission prompts.
2. Uppercase the drive letter for any tool that takes its root from the working directory. A lowercase drive can make a test runner find no tests, report zero and exit 1. Keep the command shape constant when comparing runs; changed shapes can masquerade as a worker-count cliff or a broken suite.
3. Prevent Git Bash from rewriting leading-slash arguments passed to native programs. It rewrites any argument starting with `/` into a Windows path first, so a code-host API call for `/repos/owner/name` arrives as a path under the Git install directory, and `--flag=/etc/x` arrives with the same prefix. Drop the leading slash, or set `MSYS_NO_PATHCONV=1` for that one command.
4. Convert Git Bash's `/c/x` spelling before Windows programs open it: it is `C:/x` to Windows. Hook-input file paths may arrive with backslashes even under Git Bash; normalize before comparing.
5. A generated file written with the host's separators must not be tracked. Untrack it rather than commit one OS's copy; a generated manifest with native separators can contain escapes the other platform's compiler rejects. The mistake is tracking the generated file at all.
6. A junction makes a delete reach somewhere else. Installing dependencies with a prefix option from a different checkout can create a package-folder junction into that checkout, and then a recursive delete of the folder, or a forced worktree removal, goes through it and deletes the original. Run installs with the target as the process's working directory. Before deleting, list the dependency folder for junctions and remove the junction itself first (removing the link does not follow it). Then remove the worktree without the force flag.

## Arguments and quoting

1. Backticks inside a double-quoted commit message are command substitution. The backticked word executes and is replaced by its output, usually nothing, with no warning. Pass text by file (see the section on text passed to a command).
2. PowerShell splits a bare token like `-c.section.key=value` into two arguments (reproduced on 5.1). Quote it, and pin the quoted spelling with a test. A matrix of runs can half-break and look finished; check the assets, not the run. A flag never passed before has never been tested.
3. Judge native PowerShell calls by the exit-code variable, with stderr non-fatal around them. Under the stop-on-error preference, 5.1 turns redirected native stderr into a terminating error: an exit-0 program writing one warning, called with stderr redirected into the output stream, ended the script.
4. In PowerShell an environment variable set to an empty string is deleted, so a loader that fills missing variables from a file fills it back in, and a supposedly database-free run reaches the configured database. Bash passes an empty value instead. Set a single space when the code trims values to absent, or pass an explicit flag. When an attempt may have touched a real system, say so in the hand-off.
5. Launch long PowerShell scripts from the bash tool with a long timeout, using the non-interactive form (`powershell.exe -NoProfile -ExecutionPolicy Bypass -File <script>`). A PowerShell tool may cap one call at ten minutes, which can kill a release between a tag and its installers; the bash-launched form carried sixteen-minute runs.

## How you can tell it worked

- `probe_argv.py` run in the shell that really executes the command shows the program received the arguments and paths you meant (`references/scripts.md`).
- Paths in bash-read commands use forward slashes and leading-slash arguments survive intact.
- No dependency folder is deleted through a junction.
