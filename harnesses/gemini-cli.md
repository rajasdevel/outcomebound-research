---
last_checked: 2026-09-25
volatility: VOLATILE (Gemini CLI releases weekly; context loading, hooks and settings keys change between them)
sources:
  - https://github.com/google-gemini/gemini-cli/releases/tag/v0.72.0 (read 2026-12-03)
  - https://raw.githubusercontent.com/google-gemini/gemini-cli/v0.72.0/packages/a2a-server/README.md (read 2026-12-03)
  - https://github.com/google-gemini/gemini-cli/releases/tag/v0.66.0 (read 2026-10-28)
  - https://github.com/google-gemini/gemini-cli/releases/tag/v0.67.0-preview.0 (read 2026-10-31)
  - https://github.com/google-gemini/gemini-cli/pull/29833 (read 2026-10-31)
  - https://github.com/google-gemini/gemini-cli/pull/29858 (read 2026-10-31)
  - https://github.com/google-gemini/gemini-cli/pull/29899 (read 2026-10-31)
  - https://geminicli.com/docs/cli/gemini-md/
  - https://raw.githubusercontent.com/google-gemini/gemini-cli/main/packages/core/src/prompts/snippets.ts
  - https://geminicli.com/docs/reference/configuration
  - https://geminicli.com/docs/hooks/
  - https://geminicli.com/docs/hooks/reference/
  - https://geminicli.com/docs/reference/policy-engine/ (read 2026-10-09)
  - https://geminicli.com/docs/changelogs/latest/ (v0.63.0, read 2026-10-09)
  - https://github.com/google-gemini/gemini-cli/pull/29539 (read 2026-10-09)
---

# Gemini CLI

Re-check when a Gemini CLI release changes which context files it loads, how its system prompt
ranks them, its hooks or its settings keys; before relying on a field name; and by 2026-12-27.

What Gemini CLI loads and how its system prompt ranks it, its skills, its `AfterAgent` finish hook,
the settings keys that run code or widen permissions, and how to see what loaded. For anyone placing
text or hooks where Gemini CLI will load them. Antigravity, Google's consumer harness that inherited Gemini CLI's
skills, hooks, subagents and extensions, is in [others.md](others.md#antigravity-googles-consumer-harness).
The comparison with other harnesses, the key findings (H1–H12) and the evidence classes are in
[cross-harness.md](cross-harness.md).

Read at version 0.61.0 (2026-09-23). Since 2026-06-18 it serves only Code Assist Standard and
Enterprise users and paid API keys, consumers having moved to Antigravity. Docs read 2026-09-25,
the system prompt source last changed 2026-09-08; configuration read 2026-09-27, hooks 2026-09-29
[gemini-harness, harness-loading-coverage-20, gemini-f19]. A claim read later than `last_checked`
carries its date.

## 1. Instruction files and precedence

- **Files.** `GEMINI.md` by default. It concatenates the global `~/.gemini/GEMINI.md`, `GEMINI.md`
  in workspace directories and their parents, and "just-in-time" files found in a directory and its
  ancestors up to a trusted root when a tool touches that directory, and resends them with every
  prompt. L.
- **`AGENTS.md`** loads only when `settings.json` sets `context.fileName` (for example
  `["AGENTS.md","GEMINI.md"]`); otherwise an `@AGENTS.md` import in `GEMINI.md` reaches it.
  `@./path.md` imports. L.
- **Authority.** The system prompt wraps loaded files in `<loaded_context>` and calls them
  "foundational mandates" that take "absolute precedence over the general workflows and tool
  defaults", ranking sub-directories above the workspace root, extensions and global files; they do
  not override its core safety mandates [gemini-f19]. L.
- **Defaults the prompt sets.** "Assume all requests are Inquiries unless they contain an explicit
  instruction to perform a task", and its default workflow reproduces a bug with a test first
  unless project guidance overrides it. A project that wants either behaviour changed says so in a
  loaded file. L.

## 2. Caps

No enforced cap is documented.

## 3. Skills

`.gemini/skills` or its `.agents/skills` alias (which wins within the same tier), plus
`~/.gemini/skills` or `~/.agents/skills`. Only name and description load up front; the body loads
after `activate_skill` and the user's consent. A skill installed in `.agents/skills` for Codex is
therefore found by Gemini CLI too. L.

## 4. Compaction and sessions

Not read for this reference beyond the resend of loaded files with every prompt (§1).

## 5. Trust

Just-in-time files are read only up to a trusted root (§1); project hooks are fingerprinted and a
changed one is treated as new and untrusted (§6).

## 6. Hooks

Sources: <https://geminicli.com/docs/hooks/> and <https://geminicli.com/docs/hooks/reference/>, read
2026-09-29 from the page source. Marks: *doc*, *report*, `UNVERIFIED`, as in
[cross-harness.md](cross-harness.md#1-scope-method-and-evidence).

| Finish event | Holds the finish and returns a reason | Loop guard | Time limit | Project configuration |
| --- | --- | --- | --- | --- |
| `AfterAgent` (doc) | `decision: "deny"` + `reason`, or exit 2 with stderr (doc) | `stop_hook_active`; no cap documented (`UNVERIFIED`); a loop defect fixed 2026-03 (report) | `timeout`, milliseconds, default 60000 (doc) | `.gemini/settings.json`, fingerprinted, warned on change (doc) |

- `AfterAgent`: "When agent loop ends", impact "Retry / Halt"; "Fires once per turn after the model
  generates its final response."
- `decision: "deny"` rejects the response and forces a retry; `reason` is "Required if denied. This
  text is sent to the agent as a new prompt to request a correction." Exit code 2 "Rejects the
  response and triggers an automatic retry turn using `stderr` as the feedback prompt"; other
  non-zero exits warn and continue; `continue: false` stops the session without retrying.
- `stop_hook_active` "Indicates if this hook is already running as part of a retry sequence." No cap
  documented. google-gemini/gemini-cli#20426, "AfterAgent hooks endless loop in version 0.30.0",
  reported the flag staying false; closed 2026-03-06 by a fix (report).
- `timeout` in milliseconds, default 60000. `systemMessage` is "Displayed immediately to the user in
  the terminal" and does not reach the model. `GEMINI_PROJECT_DIR` is "The absolute path to the
  project root."
- **Trust.** "Hooks execute arbitrary code with your user privileges." "Project-level hooks are particularly risky when opening untrusted projects." Gemini CLI fingerprints project hooks, and a hook whose name or command changes, for example through `git pull`, is treated as a new, untrusted hook and the user is warned before it runs.
- What makes any harness's hook unsafe is in
  [cross-harness.md](cross-harness.md#92-what-makes-a-hook-unsafe-or-unusable).

## 7. Settings that run code or widen permissions

Configuration reference, read 2026-09-27. Files: `.gemini/settings.json` (project),
`~/.gemini/settings.json`, `/etc/gemini-cli/settings.json`, and extensions. "Executes" means the key
names a command or program the harness runs.

| Project files | Executes | Tool servers | Enables all servers | Endpoint overrides | Permission bypass | Deny rules |
| --- | --- | --- | --- | --- | --- | --- |
| `.gemini/settings.json` | `hooks` | `mcpServers` | — | environment variables, not settings | `general.defaultApprovalMode`, `tools.allowed`, `mcpServers.*.trust` | `tools.exclude` (deprecated; §7.1), `mcp.excluded` |

### 7.1 Policy files and headless planning [as-of 2026-10-09]

- The [policy-engine reference](https://geminicli.com/docs/reference/policy-engine/), read
  2026-10-09, says `ask_user` becomes `deny` in headless mode. It deprecates `tools.exclude` in
  favor of policy-engine deny rules. User policies load from `~/.gemini/policies/*.toml`; the
  workspace tier, `.gemini/policies`, is currently disabled and has no effect. The page gives no
  version boundary for that limitation. Runtime enforcement was not tested. L.
- The [v0.63.0 release notes](https://geminicli.com/docs/changelogs/latest/) (2026-10-06) include
  autonomous planning in headless runs. [PR 29539](https://github.com/google-gemini/gemini-cli/pull/29539)
  describes removing the interactive consultation and agreement step there, so the agent can draft
  a plan and proceed through `exit_plan_mode`. This changes planning flow; it does not establish
  permission bypass or successful task completion (inference). Both sources read 2026-10-09. L.

## 8. Observing what loaded, and surface signals

- `/memory show` and `/memory reload` inspect and refresh what loaded.
- Gemini CLI sets `GEMINI_CLI=1` in every command it runs (Gemini CLI's shell-tool documentation, read 2026-09-23).
- Whether a reply's Mermaid block is drawn is unknown [as-of 2026-09-23].

## 9. Release changes in 0.66.0 [as-of 2026-10-28]

The October 27 release reports that `getSafeGitEnv` disables interactive credential and SSH prompts for the Git subprocess environment it constructs, settings placeholders resolve after environment files load, and single-line `SKILL.md` descriptions have stronger frontmatter parsing. It also changes scheduler tool-call grouping and fixes Windows diff-command quoting. These are vendor-reported fixes; local settings expansion, skill discovery and subprocess behavior were not tested. L, <https://github.com/google-gemini/gemini-cli/releases/tag/v0.66.0>, read 2026-10-28.

## 10. Preview release 0.67.0-preview.0 [as-of 2026-10-31]

`v0.67.0-preview.0`, published 2026-10-27, is a preview release, not a stable one; the stable
release of the same day is 0.66.0 (§9). These notes describe the release notes and the pull
requests they link, not a runtime check. L, read 2026-10-31.

- **Context files.** In IDE mode, an open `GEMINI.md` and the IDE and Gemini settings files
  (`.vscode/settings.json`, VS Code user settings, `.gemini/settings.json`) are no longer sent as
  the active open file. The pull request says such files leaked editor-extension rules into
  responses (#29848).
- **Subagents.** With the workspace set to the home directory, the project and user agent folders
  are the same `~/.gemini/agents`. Gemini CLI loaded each agent twice and warned about duplicate
  names; it now loads them once (#29847).
- **Permissions.** Flags and paths that occur only in the output of the agent's own shell commands
  no longer count as untrusted input, and an approval now covers the same flags and root commands
  for the rest of the session. High-risk value flags, URLs, executable scripts and paths outside the
  workspace are still checked against shell output too, and the output of `curl`, `wget`, `gh` and
  `ssh` still counts as external. Flags from `web_fetch`, `web_search`, MCP or remote retrieval
  output still ask for confirmation (#29833). In ACP mode, permission requests now name the MCP server and
  tool (#29910).
- **Sandbox.** IDE integration now works when Gemini CLI runs in a container sandbox (Docker,
  Podman or gVisor `runsc`). The host launcher relays the IDE session into the container over
  `exec` standard input and output, and the pull request says the IDE's bearer token does not enter
  the sandbox (#29858).
- **Hooks.** `gemini hooks migrate --from-claude` now converts Claude Code hook timeouts from
  seconds to milliseconds. Before, a migrated 30-second timeout became 30 milliseconds (#29899).
- **Non-interactive mode.** Headless runs now bind `SIGINT` and `SIGTERM` to cancellation without a
  TTY, and stop tool execution after cancellation. Before, a run in CI or a container could still
  run delayed shell tool calls after a signal (#29849).
- **Settings.** The migration of deprecated settings keeps `${VAR}` placeholders (#29867).
- **Model catalog.** A new `gemini models` command and a `--list-models` flag list the available
  models, with `-o json` for a machine-readable list with context limits (#29880).

A preview can change before the stable 0.67.0 release. The installed version and runtime behavior
were not checked.

## 11. A2A server access in 0.72.0 [as-of 2026-12-03]

The release notes list bearer authentication and request validation for the A2A server.
The tagged README says every HTTP request requires a token.
`GEMINI_IPC_SECRET` takes precedence over `CODER_AGENT_AUTH_TOKEN`. The `Host` header must
name a loopback address. If the request has an `Origin` header, it must also be a loopback
origin. Runtime behavior is UNVERIFIED. L [refresh-dec3-15].

## Sources

- `GEMINI.md` <https://geminicli.com/docs/cli/gemini-md/> (page updated 2026-06-18, read
  2026-09-25); system prompt
  <https://raw.githubusercontent.com/google-gemini/gemini-cli/main/packages/core/src/prompts/snippets.ts>
  (last commit 2026-09-08).
- Configuration <https://geminicli.com/docs/reference/configuration> (2026-09-27).
- Policy engine <https://geminicli.com/docs/reference/policy-engine/>, v0.63.0 release notes
  <https://geminicli.com/docs/changelogs/latest/> and planning change
  <https://github.com/google-gemini/gemini-cli/pull/29539> (read 2026-10-09).
- Hooks <https://geminicli.com/docs/hooks/> and <https://geminicli.com/docs/hooks/reference/>
  (2026-09-29); issue <https://github.com/google-gemini/gemini-cli/issues/20426> (2026-09-29).

Evidence ids in brackets resolve in [`../_evidence/2026-09-25.jsonl`](../_evidence/2026-09-25.jsonl).

Sources for sections dated 2026-10-31 (L, vendor release notes and pull requests; runtime behavior not tested):

- <https://github.com/google-gemini/gemini-cli/releases/tag/v0.67.0-preview.0>, read 2026-10-31 (§10).
- Pull requests <https://github.com/google-gemini/gemini-cli/pull/29833>,
  <https://github.com/google-gemini/gemini-cli/pull/29847>,
  <https://github.com/google-gemini/gemini-cli/pull/29848>,
  <https://github.com/google-gemini/gemini-cli/pull/29849>,
  <https://github.com/google-gemini/gemini-cli/pull/29858>,
  <https://github.com/google-gemini/gemini-cli/pull/29880>,
  <https://github.com/google-gemini/gemini-cli/pull/29899> and
  <https://github.com/google-gemini/gemini-cli/pull/29910>, read 2026-10-31 (§10). Pull request
  29867 is cited from its title in the release notes only.
