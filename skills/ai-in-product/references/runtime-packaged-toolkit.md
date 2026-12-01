# Operating a packaged agent toolkit

Purpose: what leaks into an engine-subprocess runtime by default and how to close each leak: skills, external servers, instructions, permissions, environment and hosting.

Use it when: the owner asked for a packaged toolkit, an agent needs a shell or the engine's file tools, or a product already runs one. The default and the shared contract are in `references/runtime-choice.md`.

## Packaged toolkit: close what leaks in

The engine walks up from its working folder collecting configuration folders and bundles skills of its own, so a default run sees more than the agent's directory.

- **Skills:** pass an exact allowlist of the agent's own skills on every call, never "all". The allowlist hides unlisted skills from the model's listing and from the skill tool, but their files stay on disk and are reachable through file and shell tools, which is why the path guard and the tool boundary matter.
- **External servers:** user-level registrations leak in, and the leak is large (a developer's connectors can add dozens of tools). Setting an empty server list means "no additional", an allowed-tools list is approval only, and only the strict-configuration option loads exactly the servers you pass inline. Because it disables every file-based source, the wrapper reads the agent's own server file and passes the servers inline, expanding secret placeholders from the app's environment and turning the per-server allowlist into fully named tools. A discovery script lists what each server offers without a model call.
- **Instructions:** the engine loads its own legacy instruction file name, not yours, so the wrapper reads the agent's instruction file itself and throws if missing, and the directory holds no other instruction file or the agent runs with two sets. Repository-root instruction files were measured not to leak on one SDK version; the live test is what notices if that returns.
- **Permissions and hooks:** set the non-interactive deny-by-default permission mode and restrict built-in tools to read, glob and grep. A pre-tool hook resolves every path argument (file path, path, glob and pattern fields) against the agent's directory and blocks anything outside it or any environment file, because a guard that blocked only parent references and the environment-file name let an absolute path through. The run's own caller tools are exempt: an input named path there belongs to the app, and the tool enforces its own access. A post-tool hook records each file read. The dev-time hook surface works as a production guardrail.
- **Environment:** the subprocess environment option replaces rather than merges; strip app secrets from it deliberately.
- **Hosting:** never serverless (size limits, run lengths, no process spawning at the edge). A product whose site deploys serverless needs a second, long-lived host, settled before a deploy. Expect a few seconds of cold start, one engine per active conversation (measured at fifteen to twenty concurrent turns on a small box; beyond that pool warm sessions), and use the telemetry export for observability.

## How you can tell it worked

- A live run shows the toolkit exposing only the agent's own skills, servers and tools, with no developer connector present.
- A path outside the agent's directory is blocked by the hook, absolute paths included.
- The deployment runs on a long-lived host, never a serverless function.
