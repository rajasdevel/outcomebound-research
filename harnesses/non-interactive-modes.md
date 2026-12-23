---
last_checked: 2026-10-19
volatility: VOLATILE (flags, output fields and exit codes change between releases; Gemini CLI availability changed on 2026-06-18)
sources:
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/connectors.rs (read 2026-12-23)
  - https://github.com/anomalyco/opencode/blob/v2.6.7/packages/cli/src/run/noninteractive.ts (read 2026-12-23)
  - https://learn.chatgpt.com/docs/non-interactive-mode.md (read 2026-12-23)
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/config/src/config_toml.rs (read 2026-12-23)
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/config/mod.rs (read 2026-12-23)
  - https://github.com/openai/codex/releases/tag/rust-v0.180.0 (read 2026-12-23)
  - https://github.com/openai/codex/pull/68884 (read 2026-12-23)
  - https://github.com/openai/codex/pull/68935 (read 2026-12-23)
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/exec/src/lib.rs (read 2026-12-23)
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/exec/src/approval_warning.rs (read 2026-12-23)
  - https://github.com/anomalyco/opencode/releases/tag/v2.6.7 (read 2026-12-23)
  - https://github.com/anomalyco/opencode/pull/74358 (read 2026-12-23)
  - https://github.com/openai/codex/releases/tag/rust-v0.179.0 (read 2026-12-20)
  - https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/exec/src/approval_warning.rs (read 2026-12-04)
  - https://github.com/openai/codex/releases/tag/rust-v0.174.0 (read 2026-12-04)
  - https://github.com/anthropics/claude-code/releases/tag/v2.1.314 (read 2026-10-31)
  - https://github.com/anthropics/claude-code/releases/tag/v2.1.316 (read 2026-10-31)
  - https://raw.githubusercontent.com/anthropics/claude-code/v2.1.354/CHANGELOG.md (read 2026-12-22)
  - https://code.claude.com/docs/en/headless.md (read 2026-12-22)
  - https://code.claude.com/docs/en/cli-reference
  - https://learn.chatgpt.com/docs/non-interactive-mode
  - https://cursor.com/docs/cli/headless
  - https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/headless.md
  - https://geminicli.com/docs/cli/plan-mode/
  - https://opencode.ai/docs/permissions
---

# Non-interactive (print and headless) modes

**Codex 0.179.0 [as-of 2026-12-20].** A retry outside the sandbox now needs separate
approval. Read-only restrictions also apply to directories reached through symbolic links.
[Release notes](https://github.com/openai/codex/releases/tag/rust-v0.179.0) (L, read 2026-12-20). Runtime behavior is UNVERIFIED.

How five coding harnesses run once, with no person at the terminal: the command, the output, the
flags that limit what the run can do or load, and how a run ends. Every claim is L (the vendor's
documentation). Some claims were rechecked on 2026-11-03; their sections identify this partial check.
Other claims retain their earlier dates. "Silent" means the page read does not say. No harness
was run for this page, so no flag was tested.

## 1. At a glance

| Harness | Non-interactive command | Stdin | Output formats | Read-only or restricted option the docs name |
| --- | --- | --- | --- | --- |
| Claude Code | `claude -p "<prompt>"` | piped content is accepted | `text`, `json`, `stream-json` | `--permission-mode plan`; `--restricted`; `--tools` and `--disallowedTools` |
| Codex | `codex exec "<prompt>"` | `codex exec -` reads the whole prompt from stdin | final message on stdout; `--json` for JSON Lines | `--sandbox`; the guide gives a read-only sandbox as the default (see [§3](#default-reviewer-in-codex-01800-as-of-2026-12-23) for trusted projects) |
| Cursor CLI | `cursor-agent -p "<prompt>"` | silent | `text`, `json`, `stream-json` | print mode proposes changes unless `--force` is given |
| Gemini CLI | `gemini -p "<prompt>"` | a non-TTY run is headless; the page does not describe stdin | `text`, `json`, `stream-json` | `--approval-mode plan` |
| OpenCode | `opencode run` | silent | silent on this page | permission keys with `deny` |

## 2. Claude Code

(partly checked 2026-11-03)

Source: the [CLI reference](https://code.claude.com/docs/en/cli-reference).

- `-p` / `--print` prints the response and exits. `--output-format` takes `text`, `json` or
  `stream-json`; `--input-format` takes `text` or `stream-json`. With
  `--output-format json`, `--json-schema` (print mode only) puts output that matches a schema in the
  `structured_output` field. It does not enforce the `format` keyword, such as `"format": "email"`. A
  run that ends without valid output has no such field
  ([headless guide](https://code.claude.com/docs/en/headless.md), read 2026-12-22) [as-of 2026-12-22].
- `--bare` skips discovery of hooks, skills, custom commands, subagents, plugins, MCP servers,
  auto memory and `CLAUDE.md`; skills in directories passed with `--add-dir` still load
  [as-of 2026-11-03]. Bash, file read and file edit stay available. `--safe-mode`
  disables customisations but leaves authentication, model choice, built-in tools and permissions
  as normal. Managed policy still applies, including policy-configured hooks, status-line and
  file-suggestion commands. Managed plugins, skills, `CLAUDE.md` and policy-configured MCP servers
  do not load [as-of 2026-11-03].
- `--restricted` (version 2.1.248 or later) removes the tools that run commands or code, and
  WebFetch, unless `--tools` names them; confines the file tools to the working directories;
  loads only managed settings and `--settings`; refuses `bypassPermissions`; and refuses to create
  cloud sessions. The page describes it for an evaluation harness on a shared machine. The
  confinement had a gap before 2.1.316: a `--restricted` session uploaded files from outside the
  working directories when a Read allow rule covered them (2.1.316 release notes, L)
  [as-of 2026-10-31].
- `--permission-prompts none` (version 2.1.259 or later) denies permission prompts in print mode
  where nobody can answer; the default `host` sends them to the Agent SDK host or to the tool named
  by `--permission-prompt-tool`.
- Limits: `--max-turns` exits with an error at the limit (none by default); `--max-budget-usd` stops
  the run at an estimated spend, which can pass the cap and can differ from the bill.
- `--no-session-persistence` (print mode only) writes no session to disk.
- `claude auth status` exits 0 when signed in and 1 when not.
- **Release changes in 2.1.314 and 2.1.316 [as-of 2026-10-31].** These are release notes (L), not
  a runtime check. Before 2.1.314, `claude -p` exited 0 with no output when startup failed; it now
  prints the error and exits 1, so a script that reads only the exit code missed that failure on
  earlier versions (inference). Before 2.1.314, sandbox protections did not apply to a worktree that
  `claude -p --resume` or `--continue` entered. From 2.1.316, text output says why auto mode stopped
  a turn while a background agent was still running. The CLI reference was not re-read for these
  items.
- **Release changes in 2.1.354 [as-of 2026-12-22].** These are vendor texts (L), not a runtime check.
  - **False success.** In 2.1.353, a `--json-schema` run could report success when the content filter
    had stopped the reply. 2.1.354 fixes it. The [headless guide](https://code.claude.com/docs/en/headless.md) says that a run can end
    without the `structured_output` field and tells scripts to check for it first. [refresh-dec22-1]
  - **Named agent.** 2.1.354 fixes `--json-schema` returning no structured output when `--agent` names
    an agent that has a `tools` list. [refresh-dec22-2]
  - **Subagent hooks.** 2.1.353 let a `SubagentStop` hook block structured output and read it in
    `last_assistant_message`. 2.1.354 removes both. The note says to use a `PreToolUse` hook on
    `StructuredOutput` instead. [refresh-dec22-3]
  - **Paths that need approval.** A print run shows no prompt for `sandbox.filesystem.ask`, so access
    that the key blocks stays blocked. The key has exceptions: see
    [Sandbox and permissions](claude-code.md#9-sandbox-and-permissions). [refresh-dec22-4]

## 3. Codex

(partly checked 2026-11-03)

Source: the [non-interactive page](https://learn.chatgpt.com/docs/non-interactive-mode).

- `codex exec` sends progress to stderr and only the final message to stdout. A prompt argument
  with piped stdin treats the piped text as context.
- `--ephemeral` saves no session files; `--ignore-user-config` skips `$CODEX_HOME/config.toml`;
  `--ignore-rules` skips user and project execution-policy `.rules` files.
- `-o <path>` writes the final message to a file and still prints it. `--json` makes stdout a
  JSON Lines stream (event types include `thread.started`, `turn.completed` and `error`).
- The page names the default read-only sandbox and the values `workspace-write` and
  `danger-full-access`. It says `--full-auto` is no longer supported; `--approve-for-me`
  routes approval requests to automatic review with the workspace-write sandbox. A required
  enabled MCP server that fails to initialize makes `codex exec` exit with an error
  [as-of 2026-11-03].
- Authentication in CI: set `CODEX_API_KEY` for a single invocation. The page warns against a
  job-level variable in workflows that run repository code; ChatGPT-managed authentication is
  offered for trusted runners.

### Approval behavior in Codex 0.174.0 [as-of 2026-12-04]

The release notes say that `codex exec` uses the configured approval policy for a new
chat and inherits the saved policy and reviewer when it resumes or forks a chat. The
tagged implementation warns when the policy can require human approval and the
reviewer is the user. The warning says exec immediately rejects the approval requests
it receives in that case. Runtime behavior is UNVERIFIED. L [refresh-dec4-1].

### Default reviewer in Codex 0.180.0 [as-of 2026-12-23]

With no configured reviewer, 0.180.0 can select automatic review for a `workspace-write` session. The
conditions are in [codex.md §17](codex.md#17-default-approval-reviewer-and-exec-flags-in-codex-cli-01800-as-of-2026-12-23).
L [refresh-dec23-1, refresh-dec23-2].

- **The effective permissions decide.** The [guide](https://learn.chatgpt.com/docs/non-interactive-mode)
  says that `codex exec` runs in a read-only sandbox by default. In the tagged source, the starting
  values are different for a trusted project: `workspace-write` when neither a sandbox nor a
  permission profile is set, and `on-request` when no approval policy is set. The platform or managed
  requirements can then change them. A run whose effective permissions are read-only does not meet
  the conditions. [refresh-dec23-2]
- **A plain run can change (inference).** The tagged exec source sets no reviewer of its own and sends the
  resolved reviewer to the new thread. A new run in a trusted project can thus get automatic
  review with no `--sandbox` flag, and so can a run with `--sandbox workspace-write`. When a
  request goes to the user, exec rejects it immediately. When it goes to automatic review, a model
  can approve it. A script that relied on the rejection can set the thread reviewer to `user`, if
  managed requirements allow it. That setting does not cover a connected app or tool that has its own
  reviewer ([codex.md §17](codex.md#17-default-approval-reviewer-and-exec-flags-in-codex-cli-01800-as-of-2026-12-23)).
- **A flag for the reviewer.** `--approvals-reviewer` takes `user` or `auto-review` (also
  `auto_review`) on a local prompt, resume or fork. A resume saves the value for the thread. Cloud
  runs, remote sessions and `codex exec review` refuse the flag, and it cannot be combined with
  `--approve-for-me`. [refresh-dec23-6]

Runtime behavior is UNVERIFIED.

## 4. Cursor CLI

Source: the [headless page](https://cursor.com/docs/cli/headless).

- `-p` / `--print` runs non-interactively. The page says print mode alone proposes changes;
  `--force` (or `--yolo`) applies them without confirmation. It does not describe shell access.
- `--output-format` takes `text` (default; final answer only), `json` and `stream-json`;
  `--stream-partial-output` adds incremental deltas. The examples read the answer from `.result`;
  they give no full schema, no failure behaviour for `json`, no exit codes and no stdin.

## 5. Gemini CLI

(partly checked 2026-11-03)

Sources: the [headless page](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/headless.md)
and the [plan-mode page](https://geminicli.com/docs/cli/plan-mode/).

- Headless mode starts in a non-TTY environment or when a query is given with `-p` /
  `--prompt`. `--output-format json` returns one object with `response`, `stats` (token usage and
  API latency) and an optional `error`; `stream-json` returns JSON Lines with the event types
  `init`, `message`, `tool_use`, `tool_result`, `error` and `result`.
- Exit codes: `0` success; `1` general error or API failure; `42` input error (invalid prompt or
  arguments); `53` turn limit exceeded.
- `--approval-mode plan` is the documented read-only mode. Plan mode allows file reads, search,
  web search, `web_fetch` (with confirmation), two research subagents, read-only MCP tools
  (which require confirmation by default [as-of 2026-11-03]), and writes only to `.md` files in the plans folder. In scripts and CI the policy engine approves the
  `enter_plan_mode` and `exit_plan_mode` tools without a prompt, and when a plan is executed the
  CLI switches to YOLO mode, so plan mode is not a boundary for a whole headless run. User
  policies can change the built-in restrictions [as-of 2026-11-03].
  (Prompt-denial in headless runs is in [gemini-cli.md §7.1](gemini-cli.md#71-policy-files-and-headless-planning-as-of-2026-10-09).)
- **Availability.** The plan-mode page no longer states the earlier availability notice.
  Current availability by account tier was not independently verified [as-of 2026-11-03].

## 6. OpenCode

(partly checked 2026-11-03)

Source: the [permissions page](https://opencode.ai/docs/permissions).

- Permission keys: `read`, `edit` (covers edit, write and patch), `glob`, `grep`, `bash`, `task`,
  `todowrite` [as-of 2026-11-03], `skill`, `lsp`, `question`, `webfetch`, `websearch`,
  `external_directory`, `doom_loop`. Each takes
  `allow`, `ask` or `deny`. When several patterns match, the last one wins, so a catch-all goes
  first.
- Most keys default to `allow`; `doom_loop` and `external_directory` default to `ask`; `.env`
  files require approval for `read`, except `*.env.example` [as-of 2026-11-03].
- `--auto` approves what would otherwise ask; explicit denies still apply.
- Silent on this page: what `ask` does in a non-interactive run beyond `--auto`, and whether the
  keys cover MCP tools.
- **A run that did not end [as-of 2026-12-23].** Before 2.6.7, `opencode run` could wait forever after
  it printed the answer, if a queued item never started the session again. From 2.6.7, it
  first waits for the jobs that the run started, except persistent shells. When none of them runs, a
  tracked session has queued items and no tracked session is active, it waits up to 2 seconds for an
  execution to start or end. If one does, the normal wait continues. If none does, the run exits. This comes from
  the release note, the pull request and the tagged source (L); runtime behavior is UNVERIFIED.
  [refresh-dec23-17]

## Limits

- Pages were read through a fetch tool that summarises. Re-read the source before relying on a
  flag or code.
- Not read, so not recorded: how the Cursor CLI treats shell, MCP and web fetch in its `ask` and
  `plan` modes, OpenCode's flags and output format, and every harness's error text.

Sources for sections dated 2026-10-31 (L, vendor release notes; runtime behavior not tested):

- <https://github.com/anthropics/claude-code/releases/tag/v2.1.314> (published 2026-10-30), read
  2026-10-31.
- <https://github.com/anthropics/claude-code/releases/tag/v2.1.316> (published 2026-10-31), read
  2026-10-31.
