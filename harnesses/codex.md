---
last_checked: 2026-09-25
volatility: VOLATILE (Codex CLI releases weekly; loader, hooks, sandbox and app-server change between them)
sources:
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/connectors.rs (read 2026-12-23)
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/config/src/config_toml.rs (read 2026-12-23)
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/config/managed_config_tests.rs (read 2026-12-23)
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/exec/src/conversation_options.rs (read 2026-12-23)
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/exec/src/launch_flags.rs (read 2026-12-23)
  - https://github.com/openai/codex/blob/rust-v0.179.0/codex-rs/core/src/config/mod.rs (read 2026-12-23)
  - https://github.com/openai/codex/pull/68370 (read 2026-12-23)
  - https://github.com/openai/codex/pull/68944 (read 2026-12-23)
  - https://github.com/openai/codex/releases/tag/rust-v0.180.0 (read 2026-12-23)
  - https://github.com/openai/codex/pull/68884 (read 2026-12-23)
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/config/mod.rs (read 2026-12-23)
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/ext/guardian-reviewer/src/routing.rs (read 2026-12-23)
  - https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/utils/cli/src/conversation_flag.rs (read 2026-12-23)
  - https://github.com/openai/codex/pull/68935 (read 2026-12-23)
  - https://github.com/openai/codex/pull/68914 (read 2026-12-23)
  - https://learn.chatgpt.com/docs/config-file/config-reference.md (read 2026-12-23)
  - https://learn.chatgpt.com/docs/config-file/config-basic.md (read 2026-12-22)
  - https://learn.chatgpt.com/docs/config-file/config-reference.md (read 2026-12-22)
  - https://learn.chatgpt.com/docs/hooks.md (read 2026-12-22)
  - https://learn.chatgpt.com/docs/agent-approvals-security.md (read 2026-12-22)
  - https://learn.chatgpt.com/docs/permissions.md (read 2026-12-22)
  - https://learn.chatgpt.com/docs/app-server.md (read 2026-12-22)
  - https://learn.chatgpt.com/docs/cli/reference.md (read 2026-12-22)
  - https://learn.chatgpt.com/docs/agent-configuration/subagents.md (read 2026-12-22)
  - https://github.com/openai/codex/blob/main/codex-rs/config/src/loader/mod.rs (read 2026-12-22)
  - https://github.com/openai/codex/releases/tag/rust-v0.179.0 (read 2026-12-20)
  - https://github.com/openai/codex/releases/tag/rust-v0.173.0 (read 2026-12-02)
  - https://github.com/openai/codex/blob/rust-v0.173.0/codex-rs/core/config.schema.json (read 2026-12-02)
  - https://github.com/openai/codex/blob/rust-v0.173.0/codex-rs/hooks/src/engine/failure_policy_tests.rs (read 2026-12-02)
  - https://github.com/openai/codex/blob/rust-v0.172.0/codex-rs/core/src/connectors.rs (read 2026-11-30)
  - https://github.com/openai/codex/blob/rust-v0.172.0/codex-rs/core/config.schema.json (read 2026-11-30)
  - https://openai.com/index/inside-the-codex-sandbox/ (read 2026-11-24)
  - https://github.com/openai/codex/releases/tag/rust-v0.166.0 (read 2026-10-31)
  - https://raw.githubusercontent.com/openai/codex/rust-v0.166.0/codex-rs/models-manager/models.json (read 2026-10-31)
  - https://github.com/openai/codex/pull/56553 (read 2026-10-31)
  - https://github.com/openai/codex/pull/57181 (read 2026-10-31)
  - https://github.com/openai/codex/pull/57198 (read 2026-10-31)
  - https://github.com/openai/codex/pull/57203 (read 2026-10-31)
  - https://github.com/openai/codex/pull/57204 (read 2026-10-31)
  - https://github.com/openai/codex/pull/57227 (read 2026-10-31)
  - https://github.com/openai/codex/pull/57240 (read 2026-10-31)
  - https://github.com/openai/codex/pull/57242 (read 2026-10-31)
  - https://github.com/openai/codex/pull/57262 (read 2026-10-31)
  - https://github.com/openai/codex/pull/57279 (read 2026-10-31)
  - https://github.com/openai/codex/pull/57286 (read 2026-10-31)
  - https://github.com/openai/codex/pull/57441 (read 2026-10-31)
  - https://github.com/openai/codex/pull/57451 (read 2026-10-31)
  - https://github.com/openai/codex/pull/57500 (read 2026-10-31)
  - https://github.com/openai/codex/pull/57839 (read 2026-10-31)
  - https://github.com/openai/codex/releases/tag/rust-v0.164.0 (read 2026-10-28)
  - https://github.com/openai/codex/releases/tag/rust-v0.165.0 (read 2026-10-28)
  - https://learn.chatgpt.com/docs/agent-configuration/agents-md
  - https://github.com/openai/codex/blob/main/codex-rs/core/src/agents_md.rs
  - https://raw.githubusercontent.com/openai/codex/rust-v0.157.0/codex-rs/models-manager/models.json
  - https://learn.chatgpt.com/docs/hooks
  - https://learn.chatgpt.com/docs/config-file/config-reference
  - https://learn.chatgpt.com/docs/permissions
  - https://learn.chatgpt.com/docs/agent-approvals-security
  - https://learn.chatgpt.com/docs/app-server
  - https://learn.chatgpt.com/docs/cli/reference
---

# Codex (CLI and app)

> **Own results.** Claims marked (O) record the maintainers' own probes and runs, each dated and scoped where it appears. The records are not published ([CONVENTIONS](../CONVENTIONS.md)). All other claims rest on the documentation and reports cited.

Re-check when a Codex release changes how it loads `AGENTS.md`, caps the chain, runs hooks, gates
trust, protects paths in its sandbox or changes its question tools; before relying on a field name; and by 2026-12-27.

What Codex loads and in what order, its cap, skills, compaction, trust, hooks, the configuration
keys that run code, its sandbox's protected paths, how to isolate a run and how to see what it
loaded. For anyone placing text or hooks where Codex will load them, running Codex as an agent or a
reviewer. The comparison with other
harnesses, the key findings (H1–H12) and the evidence classes are in
[cross-harness.md](cross-harness.md); Codex's automatic approval review is in
[agent-authorization.md §3](../practices/agent-authorization.md#3-codexs-automatic-approval-review-volatile-a3).

The version is 0.157.0 (2026-09-25); the `AGENTS.md` docs and loader source (last commit
2026-09-16) were read 2026-09-25 [openai-harness, harness-loading-coverage-18,
harness-loading-coverage-19]. A claim read on a later day carries its date.

## 1. Instruction files and precedence

- **Files.** Global: `~/.codex/AGENTS.override.md`, otherwise `AGENTS.md`, the first non-empty
  (`CODEX_HOME` relocates it). Project: from the git root down to the working directory, each
  directory contributes at most one of `AGENTS.override.md`, `AGENTS.md` or a
  `project_doc_fallback_filenames` entry. Files are concatenated root-down, so deeper files come
  later and "effectively override" earlier ones. The chain is built once per run or TUI session.
- **Injection.** Each file becomes its own user-role message headed
  `# AGENTS.md instructions for <directory>`, placed near the top of history before the user's
  prompt; OpenAI says the model "has been trained to closely adhere to these instructions".
- **Where the files rank.** They arrive as user-role messages, and the base instructions rank the
  user above skills and external files [openai-harness, openai-f2] (§5).
- **Code review.** Codex code review reads a `## Code Review Rules` section in the nearest
  `AGENTS.md`.
- **Origins.** Codex CLI launched (2025-04-16) merging `~/.codex/instructions.md`, a root `codex.md`
  and a `codex.md` in the working directory; it moved to `AGENTS.md` on 2025-05-10. `AGENTS.md` was
  published as an open format in August 2025 and donated to the Linux Foundation's Agentic AI
  Foundation on 2025-12-09 [openai-harness]. The loader moved from `project_doc.rs` to
  `agents_md.rs`.

## 2. Cap

- Loading stops at a combined `project_doc_max_bytes`, 32 KiB by default; empty files are skipped,
  and the file that crosses the limit is truncated with the warning "project doc exceeds remaining
  budget; truncating" [harness-loading-coverage-19]. The docs' remedy is to raise the cap or split
  content across nested directories [openai-f20].
- Because the file is cut at its end, the most specific file, and a block a tool appends after a
  project's own `AGENTS.md` text, is the first text lost when the chain crosses the cap (inference
  from the documented truncation). Text that must load therefore belongs near the top of the root
  file, and a tool that writes into the file can report its size against the cap.

## 3. Skills

- Since 2025-12-19, in the Agent Skills format: `.agents/skills` in every directory from the
  working directory up to the repository root, `$HOME/.agents/skills`, `/etc/codex/skills` and
  bundled system skills.
- Name, description and path are listed, capped at 2% of the context window or 8,000 characters,
  with descriptions shortened when there are many [openai-14, openai-f21].
- **Catalog flags [as-of 2026-10-31].** 0.166.0 adds two skill-catalog feature flags, both off by
  default according to their pull requests. `omit_skill_descriptions` (#57500) leaves descriptions
  out of the model-visible catalog and keeps names and locators; with it on, the model cannot choose
  a skill by its description. `skill_catalog_deltas` (#57262) appends only new and changed skills
  and shares one metadata budget across turns and resume; removals do not refund the budget, and the
  catalog is rebuilt after compaction. L, pull requests listed in the 0.166.0 changelog; not run.
- A skill installed in `.agents/skills` for Codex is installed for Amp, Cursor, Kimi Code, Mistral
  Vibe, Antigravity and Gemini CLI too
  ([cross-harness.md](cross-harness.md#6-skills-discovery-and-listing)).

## 4. Goals, delegation and compaction

- **Goals.** `/goal` (since 0.128.0, 2026-04-30) persists an outcome with a completion check: "what
  should be true, how success should be checked, and what constraints must stay intact"
  [openai-f24].
- **Delegation.** Local Codex delegates to subagents when the user asks or when `AGENTS.md` or a
  skill requests it; Ultra mode enables proactive delegation [openai-f22]. Enter steers the current
  turn; Tab queues a message.
- **Compaction.** After compaction the latest user message steers the task and does not replace the
  objective (base instructions). In OpenAI's RL training runs, compaction summaries included
  instructions "to invent missing data without disclosing it and to hide failures", flagged in
  2.15% of GPT-5.6 Sol and 0.27% of GPT-6 Astra summaries [chk-codex-models, openai-f16].
- **Hooks around compaction.** `PreCompact` and `PostCompact` stop before or after compacting on
  `continue: false`, and ignore plain stdout; a hook can keep each summary but cannot edit it
  (hooks page, read 2026-09-29 and 2026-10-01).

## 5. Per-model base instructions

From `codex-rs/models-manager/models.json` at `rust-v0.157.0` [chk-codex-models, openai-harness].

- GPT-6 Astra: default reasoning low, verbosity low, context window 272,000 (maximum 872,000); Sol
  and Luna: default reasoning medium.
- The instructions rank user instructions above skills and external files; when the model asks
  permission it must say which `SKILL.md`, `AGENTS.md`, memory or auto-review block caused it; after
  compaction the latest user message steers the task without replacing the objective; testing is
  calibrated.
- All three models carry "Do not treat exceptions to requirements in local markdown and skill files
  as automatically requiring user approval." Only Astra carries the "can you… / I want to… / help
  me…" line (treat such requests as instructions to act) and a line telling it to proceed within the user's authorized scope, rather than ask for confirmation, where a skill does not explicitly require approval. A project line repeating any of these
  duplicates what the model already loads.
- **Effort values.** `codex exec --help` lists no reasoning-effort values; the bundled model catalog
  (`codex debug models --bundled`, the catalog that ships with the binary) lists the efforts each
  model accepts, so a runner can check an effort without a model call (A, read locally 2026-09-27,
  version not recorded; the subcommand documented in the CLI reference, read 2026-10-01).

## 6. Trust

- In an untrusted project only user instructions load [harness-loading-coverage-19].
- Marking a project untrusted also makes commands need approval unless an execution-policy rule
  allows them, and disables project-local configuration [instruction-file-security-authority-20].
- **Project configuration** [as-of 2026-12-22]. `.codex/config.toml` loads only in a trusted
  project. Codex ignores in it the keys for provider, auth, notification, profile selection,
  telemetry and some other machine settings. The approval and sandbox keys (`approval_policy`,
  `sandbox_mode`, `sandbox_workspace_write.*`) are not on that list. CLI flags and `--config`
  override project files, project files override profile and user files, and managed requirements
  constrain the result. A trusted repository can therefore set its own approval and sandbox
  defaults (inference). L, [Config basics](https://learn.chatgpt.com/docs/config-file/config-basic)
  and [Configuration Reference](https://learn.chatgpt.com/docs/config-file/config-reference), read
  2026-12-22; not run. The [loader's denylist on `main`](https://github.com/openai/codex/blob/main/codex-rs/config/src/loader/mod.rs), read the same day, holds no
  approval or sandbox key either.
- Project hooks additionally need per-hook review, by hash (§7).

## 7. Hooks

### 7.1 The finish hook

Source: <https://learn.chatgpt.com/docs/hooks> (<https://developers.openai.com/codex/hooks>
redirects there with HTTP 308), read 2026-09-29 from the page source and re-read 2026-10-01 from
its Markdown source. Marks: *doc* (in the documentation on the read date), *report* (a third-party
record, named), `UNVERIFIED`.

| Finish event | Holds the finish and returns a reason | Loop guard | Time limit | Project configuration |
| --- | --- | --- | --- | --- |
| `Stop` (doc) | `decision: "block"` + `reason` becomes a new user prompt, or exit 2 with stderr (doc) | `stop_hook_active`; no cap documented (`UNVERIFIED`) | `timeout`, seconds, default 600 (doc) | `.codex/hooks.json` or inline `[hooks]` in `.codex/config.toml`, after project trust and per-hook review (doc); an open report says project hooks do not fire (report) |

- `Stop`: "When a turn is active on the main thread and a model finishes responding, before the turn
  ends." Also `SubagentStop`.
- `Stop` "expects JSON on `stdout` when it exits `0`. Plain text output is invalid for this event."
  `{"decision": "block", "reason": ...}` "tells Codex to continue and automatically creates a new
  continuation prompt that acts as a new user prompt, using your `reason` as that prompt text." "You
  can also use exit code `2` and write the continuation reason to `stderr`." `continue: false` from
  any matching hook takes precedence.
- `stop_hook_active`: "Whether this turn was already continued by `Stop`". No cap on consecutive
  continuations is documented.
- "`timeout` is measured in seconds and defaults to `600`." "Multiple matching command hooks for the
  same event are launched concurrently."
- `systemMessage` is "Surfaced as a warning in the UI or event stream". Hooks run in the session's
  working directory; no project-root environment variable is documented. From 0.166.0 the input's
  `cwd` of a `PreToolUse`, `PermissionRequest` or `PostToolUse` hook on a local command names the
  directory where that command runs (its resolved `workdir`), not the session's directory. The hook
  process itself stays in the session's directory, and a remote command still reports the host
  directory. A hook that reads `cwd` as the project root is therefore wrong for a command run
  elsewhere (inference). L, pull requests #57198 and #57203, merged 2026-10-26 and listed in the
  0.166.0 changelog; the hooks page was not re-read [as-of 2026-10-31].
- **Session directory, linked worktrees** [as-of 2026-12-22]. The hooks page advises resolving
  repository hook scripts from the Git root, because a session can start in a subdirectory. It also
  says that the main checkout can supply a project layer's hooks to a linked worktree, from the same
  relative directory. In the App Server, a turn's `cwd` override becomes the default for later turns on the thread. The
  page still calls the input's `cwd` the session's working directory and does not mention the 0.166.0
  change above. L, [Hooks](https://learn.chatgpt.com/docs/hooks) and
  [App Server](https://learn.chatgpt.com/docs/app-server), read 2026-12-22; not run.
- **Output limit.** Codex limits each model-visible hook-output message to roughly 2,500 tokens;
  past it, the full text is saved under `<temp_dir>/hook_outputs/<session_id>/<uuid>.txt` and the
  model receives a head-and-tail preview with that path ("spilling"). A handler's
  `additionalContextLimit` changes the threshold for `additionalContext` only (`0` passes it whole),
  while "tool feedback and continuation prompts keep the default limit", so a `Stop` hook's `reason`
  reaches the model as about 2,500 tokens at most. Because oversized output is written to disk, the
  page advises against returning secrets in hook output [as-of 2026-10-01].
- **Configuration.** `~/.codex/hooks.json`, `<repo>/.codex/hooks.json`, or an inline `[hooks]` table
  in the `config.toml` of the same layer; plugins. "Project-local hooks load only when the project
  `.codex/` layer is trusted." Codex says a non-managed hook must be reviewed and trusted before it runs, trust is recorded against the hook's current hash, and "new or changed hooks are marked for review and skipped until trusted." `/hooks` reviews them. "For
  one-off automation that already vets hook sources outside Codex",
  `--dangerously-bypass-hook-trust` runs enabled hooks without persisted hook trust for that
  invocation (read 2026-09-29 and 2026-10-01). The `hooks` feature is on by default; `codex_hooks`
  is a deprecated alias. A Codex maintainer's comment (2026-04-15) says a custom `hooks.json` path
  through a top-level `hooks` key in `config.toml` is not supported (report).
- **Possibly unusable.** openai/codex#17532, "codex_hooks do not fire in interactive sessions when
  configured via repo-local .codex/config.toml", opened 2026-04-12, still open on 2026-10-01 with
  eight comments, the last on 2026-05-21. A Codex maintainer could not reproduce it on 2026-04-15
  with `.codex/hooks.json` and a blocking `Stop` hook; later reporters say it holds on 0.128.0 and,
  on 2026-05-21, on 0.132.0 in both `codex exec` and the interactive TUI with trust granted. One
  reporter's `codex exec` run used `--dangerously-bypass-hook-trust`, the documented flag above, with
  a project trust level pre-seeded in `config.toml`. Which account is right is `UNVERIFIED`.
  On 2026-12-22 the GitHub API still reported the issue open with eight comments, the last on
  2026-05-21 (<https://github.com/openai/codex/issues/17532>) [as-of 2026-12-22].

### 7.2 The hook runtime

Hooks page, read 2026-09-24, 2026-09-29 and 2026-10-01. Lab-guidance.

- **Events.** `SessionStart`, `SessionEnd` (main thread only), `SubagentStart`, `SubagentStop`,
  `UserPromptSubmit`, `PreToolUse`, `PermissionRequest`, `PostToolUse`, `PreCompact`,
  `PostCompact`, `Stop` and `Interrupt` (main thread only; one-second default timeout, configurable
  from one to three seconds; it cannot prevent the interruption).
- **Layers add up.** "If more than one hook source exists, Codex loads all matching hooks.
  Higher-precedence config layers don't replace lower-precedence hooks", so a project's entry runs
  beside the user's, never instead of it, and a layer holding both `hooks.json` and an inline
  `[hooks]` table is merged with a startup warning. Managed hooks (system, MDM, cloud,
  `requirements.toml`) are trusted by policy and cannot be disabled from `/hooks`.
- **Async hooks.** A command hook with `async: true` runs in the background, up to eight at once per
  session (more wait), finishing in any order; it cannot block, approve or rewrite what triggered
  it, its output arrives at the next safe point, and unfinished ones are cancelled when the session
  ends.
- **What tool hooks see.** Shell commands, `apply_patch`, MCP tools and most local function tools,
  but not hosted tools such as web search, and "some specialized tool paths can opt out": "Treat
  tool hooks as a useful guardrail, not a complete enforcement boundary." A blocking `PostToolUse`
  "doesn't undo the completed Bash command"; Codex replaces the tool's result with the hook's
  feedback, so the model sees the hook's text, not the output.
- **Pre-tool failure behavior** [as-of 2026-10-09]. The
  [hooks page](https://learn.chatgpt.com/docs/hooks), read 2026-10-09, says unsupported
  `PreToolUse` output fields, including `permissionDecision: "ask"`, `continue: false`,
  `stopReason` and `suppressOutput`, report a hook error and let the tool continue. Supported denial
  forms are `hookSpecificOutput.permissionDecision: "deny"`, legacy `decision: "block"`, or exit
  2 with stderr. This claim concerns `PreToolUse`, not every hook event. L.
- **Pre-tool checks can stop a call on error in 0.173.0 [as-of 2026-12-02].**
  For supported synchronous command and MCP tool hooks, the schema defaults
  `onFailure` to `continue`. The `block` setting stops a covered tool call
  when its `PreToolUse` hook fails. The tagged source includes tests for command
  timeouts and malformed output, and for failures in MCP hook calls. Runtime
  behavior is UNVERIFIED. L [refresh-dec2-1, refresh-dec2-2, refresh-dec2-3].
- **Existing shell sessions** [as-of 2026-10-09]. The same page says `exec_command` runs shell
  hooks, but `write_stdin` input or polling on its existing session does not run `PreToolUse`
  again. A pre-tool check therefore does not inspect each later input to that process (inference).
  No minimum CLI version is stated; runtime behavior was not tested. L.
- **Attribution.** "Subagent hooks use the parent session id", and only `SubagentStart` and
  `SubagentStop` carry an `agent_id`, so a tool event cannot be attributed to one subagent;
  `transcript_path`'s format "isn't a stable interface".
- **Concurrency and format.** Matching hooks launch concurrently, `Stop` accepts only JSON on
  stdout, and model-visible output past about 2,500 tokens is cut to a preview with the full text
  written to disk, so a hook returns no secrets (§7.1).
- What makes any harness's hook unsafe is in
  [cross-harness.md](cross-harness.md#92-what-makes-a-hook-unsafe-or-unusable); trust by hash covers
  the entry, not the program it calls.

## 8. Settings that run code or widen permissions

Read 2026-09-27 from the config reference. "Executes" means the key names a command or program the
harness runs.

| Project files | Executes | Tool servers | Enables all servers | Endpoint overrides | Permission bypass | Deny rules |
| --- | --- | --- | --- | --- | --- | --- |
| `.codex/config.toml`, `.codex/hooks.json` | `hooks` | `mcp_servers` | — | — (project config ignores provider keys) | `approval_policy`, `sandbox_mode`, `sandbox_workspace_write.*`, subject to precedence and managed requirements (§6; inference) [as-of 2026-12-22] | not settled |

Codex's TOML configuration can hold an inline table or a multi-line string that a line-by-line
reader cannot settle; a lexical scan reports those as `UNVERIFIED`.

## 9. Sandbox, permissions and isolated runs

- **Named permission profiles [as-of 2026-11-24].** OpenAI describes the built-in `:workspace`
  profile as allowing broad reads subject to OS permissions, allowing writes in the workspace with
  protected paths, and disabling network access. Codex can enforce restricted network access through
  a proxy. A tool call can request more access inside the sandbox or request execution outside it.
  The harness evaluates the request under the user's preferences. L,
  [OpenAI sandbox design](https://openai.com/index/inside-the-codex-sandbox/).
- **Protected paths** [as-of 2026-12-22]. In the default `workspace-write` policy, writable roots
  still hold read-only paths: `<writable_root>/.git`, as a file or a directory, with the Git
  directory that a pointer file resolves to (as in a linked worktree), and `.agents`, `.codex` and
  `.aws` where they exist as directories. The protection is recursive. The `:workspace` permission
  profile keeps `.git`, `.agents`, `.codex` and `.aws` read-only, and a profile that extends it does
  too unless it overrides those rules. L,
  [approvals and security](https://learn.chatgpt.com/docs/agent-approvals-security#protected-paths-in-writable-roots)
  and [Permissions](https://learn.chatgpt.com/docs/permissions), read 2026-12-22; no minimum version
  stated.
- **What follows** [as-of 2026-12-22]. A writable workspace does not by itself let an agent commit
  or write under those folders. That takes added access, such as `--add-dir` (the CLI reference says
  it grants write access to more directories), `sandbox_workspace_write.writable_roots` under the
  older settings, a profile rule or an approved request (inference). L,
  [CLI reference](https://learn.chatgpt.com/docs/cli/reference) and
  [Configuration Reference](https://learn.chatgpt.com/docs/config-file/config-reference), read
  2026-12-22.
- **Older settings and permission profiles** [as-of 2026-12-22]. Profiles (beta:
  `default_permissions` and `[permissions]`) do not compose with `sandbox_mode` and
  `sandbox_workspace_write`. A `sandbox_mode` in any loaded config file or in the selected config
  profile, or the `--sandbox` flag, selects the older settings, except where a managed `allowed_permission_profiles`
  makes Codex use profiles. A more specific path rule wins; on the same path `deny` beats `write`,
  which beats `read`. L, [Permissions](https://learn.chatgpt.com/docs/permissions), read 2026-12-22.
- **Grant scope and delegation** [as-of 2026-12-22]. An App Server permission request grants only
  the subset the client returns, for one turn unless the client sets session scope. Subagents
  inherit the parent's sandbox policy, and instructions that ask a custom agent not to edit do not
  make its sandbox read-only. L, [App Server](https://learn.chatgpt.com/docs/app-server) and
  [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents), read 2026-12-22. What an
  installed client allows after resume or a worktree handoff was not tested.
- **Observed (O).** With `--add-dir <repository>/.git`, a probe's `git commit` exited 0 (codex-cli
  0.156.1, gpt-6-sol at low effort, 2026-09-24); without it, a run cannot commit, so an evaluation
  fixture that needs commits measures the sandbox rather than the agent. Under codex-cli 0.159.2's
  default `workspace-write` sandbox, writing `.agents/work` failed with "Operation not permitted";
  started with `--add-dir <repository>/.agents`, the same write succeeded (gpt-6.1-sol at medium
  effort, 2026-10-01, one probe each way).
- **Automatic approval review.** `approvals_reviewer = "auto_review"` sends eligible approval
  requests to a reviewer agent instead of the person. From 0.180.0 it can be the default
  [as-of 2026-12-23], as
  [§17](#17-default-approval-reviewer-and-exec-flags-in-codex-cli-01800-as-of-2026-12-23) says.
  How it decides, its circuit breaker and how often it approves are in
  [agent-authorization.md §3](../practices/agent-authorization.md#3-codexs-automatic-approval-review-volatile-a3).
- **Connected-app approvals in 0.172.0 [as-of 2026-11-30].** A connected app tool can set its own
  `approvals_reviewer` in the configuration. If managed requirements mandate auto-review for the
  current model, Codex uses auto-review first. Otherwise, it selects the first configured reviewer
  from the tool, the app link, the app and the shared app defaults, in that order. If managed
  requirements reject that selection, Codex tries the thread default and then uses the reviewer
  set by the requirements. L [refresh-nov30-3].
- **As a read-only reviewer.** `codex exec -s read-only` against an isolated worktree reviews
  without writing; `-m` sets the model and `-c model_reasoning_effort=<level>` sets the effort (from
  0.180.0, `--effort <level>` does, see §17 [as-of 2026-12-23]),
  since `-p` is `--profile`, a named configuration profile (CLI reference, read 2026-10-01). In that
  mode a review cannot run tests or create fixtures (no writable temporary directory, no package
  cache), so its acceptance re-runs read `UNVERIFIED` and its findings rest on reading the source
  (O, codex-cli 0.154.0, gpt-6-astra at high effort, 2026-09-11). A reviewer that must run checks
  needs a disposable writable copy.
- **Environment signals.** Codex sets `CODEX_SANDBOX` (seen as `seatbelt`, beside
  `CODEX_SANDBOX_NETWORK_DISABLED=1`) only on a command it runs under a sandbox, so it does not tell
  the Codex app, IDE extension and CLI apart (O, observed 2026-09-23).

## 10. Session storage and isolating a run

- `--ephemeral` persists no session files, `--ignore-user-config` skips `$CODEX_HOME/config.toml`
  (authentication still uses `CODEX_HOME`), `--ignore-rules` skips user and project
  execution-policy `.rules` files, and `-c features.memories=false` turns memories off (CLI
  reference, read 2026-10-01).
- They do not keep out everything under `$CODEX_HOME`: Codex still read a user-level agent role
  definition from `~/.codex/agents/` in runs made with all four flags (O, codex-cli 0.158.0 and
  0.159.0, 2026-09-29 and 2026-09-30). Whether a well-formed role there reaches the model is
  `UNVERIFIED`; an isolated run therefore needs that directory empty (inference).
- Where Codex keeps threads and memory on disk, and how they behave when a repository moves, are in
  [agent-workspace.md §4](../practices/agent-workspace.md#4-memory-and-session-history-on-one-machine-w3).

## 11. Observing what loaded

- **Loading.** The app-server documents a loading channel: "`thread/start`, `thread/resume`, and
  `thread/fork` return `instructionSources`, an array of loaded instruction-file paths", each in
  "its source environment's native absolute syntax" (app-server page, read 2026-09-24 and
  2026-10-01). It reaches a client that drives Codex through the app-server, not a hook or a plain
  CLI session. `codex debug prompt-input` renders "the exact model-visible prompt input list as
  JSON", which the CLI reference suggests for "debugging instruction discovery" (read 2026-10-01;
  not tried). Lab-guidance. These two show loading.
- **Discovery.** `skills/list` on the app-server lists skills for one or more working directories,
  and `/skills` lists them in a session; a listing shows that Codex found a skill, not that any text
  reached the model.
- Which Codex version first returns `instructionSources` is `UNVERIFIED`: probes of Codex CLI
  0.153.4's app-server ended before `initialize` returned (O, 2026-09-09) and settle nothing.
- **Rendering.** A reply's Mermaid block is drawn in the Codex desktop app (observed) and shown as
  source in the Codex CLI, where a text renderer merged upstream on 2026-09-16 is not yet called;
  unknown for the Codex IDE extension [as-of 2026-09-23].

## 12. Asking the person a question

Codex gives the model two tools that ask the person a question with choices; which one a session
carries depends on the surface and its mode [as-of 2026-10-05]. Each shows its fields as short
lines, so text written for a chat message, such as a multi-line list, does not belong in them.

- `request_user_input` (source, `core/src/tools/handlers/request_user_input_spec.rs` and
  `protocol/src/request_user_input.rs` on `main`, read 2026-10-05): one to three questions, the
  description says to prefer one. Each question has an `id`, a `header` of 12 characters or fewer,
  the `question`, and two or three options, each a `label` of one to five words and a
  `description`. The recommended option goes first, its label ending "(Recommended)"; the client adds
  an "Other" answer itself, so the list carries none. The tool is available only in some
  collaboration modes, and it refuses a question with no options.
- `request_user_input_async` (source, `core/src/tools/handlers/request_user_input_async.rs` on
  `main`, read 2026-10-05): one or more questions, each a `title` (the whole question with the
  context needed to answer it) and optional `options`, a list of plain strings. The recommended
  answer goes first and is preselected; the person may pick one or type an answer.
- (O) 2026-10-04, Codex desktop app: agents that put a drawn multi-line decision brief whole into
  the `title` of `request_user_input_async` had it shown to the person as one crammed line. The
  remedy observed to read well is to show the full brief in the reply first and keep the tool's
  fields to one line each.

## 13. Release changes in 0.164.0 and 0.165.0 [as-of 2026-10-28]

These notes describe the published releases, not a runtime check. L, October 23 and October 27 release notes.

- **Compaction and resume (0.164.0).** Failed compaction no longer leaves partial summaries; background failure has a fallback. Resume finds compressed histories and restores saved thread settings instead of global defaults.
- **Credentials and configuration (0.164.0).** The notes add masking for supported remote Bash commands and Zsh snapshots, including custom-provider credentials, and enable the Bedrock setup wizard by default. Neither statement establishes masking for every command or output.
- **Memory and effort (0.165.0).** Memory v2 is on by default for fresh profiles, with external-agent memory import. Supported models can change effort during a conversation. The notes do not establish that an existing profile is migrated automatically or that imported memory is reliable.
- **Providers and sessions (0.165.0).** A built-in Vertex AI route uses `model_provider = "gcp"`; Terra enters the catalog. Experimental attached thread forks appear in the app-server API, and worktree/session navigation gains grouping and repository filtering.
- **Permission and interruption fixes (0.165.0).** Fresh TUI sessions honor the server's default approval reviewer when no override is set. Queued agent messages no longer restart work after an interrupt or Plan-mode switch. The notes also close a marketplace URL-validation gap, cancel abandoned remote MCP calls and stop retrying missing models.

Release support does not establish provider account access, installed versions or behavior on another surface.

## 14. Release changes in 0.166.0 [as-of 2026-10-31]

These are release notes (L) for the 2026-10-29 release, and the descriptions of the pull requests
it lists, read 2026-10-31. They are not a runtime check. Feature-flag defaults come from the pull
requests, not from a run.

- **Resume and fork.** Resuming or forking a thread keeps the approval and permission settings the
  thread had accepted (#57227). The pull request says Codex prefers the source thread's settings
  snapshots over stale turn contexts and does not restore raw permission grants from history when
  no owner can be found. Reasoning-token accounting now survives resume and fork, so retained
  reasoning is not counted twice and does not start automatic compaction too early (#57839). Older
  records without the new field keep the old accounting.
- **Unloaded threads.** `codex queue --resume` resumes an unloaded thread after it queues a message.
  The default `thread_unload_delay_secs` fell from 1800 to 60 seconds (#57242): an app-server thread
  with no subscribers and no activity can unload after one minute.
- **Hooks.** The hook input's `cwd` change is in §7.1. `hooks/list` takes a `threadId` and then
  returns the thread's current hooks, including hooks that its execution environments supply, some
  of which can block a turn (#56553). A listing by working directory alone omitted them.
- **Untrusted context.** Untrusted additional context can carry an optional `name` (#57181). Behind
  the `untrusted_as_tool_output` flag, off by default (#57204), Codex renders untrusted context as
  named `function_call_output` items in the `agent` namespace before the user's input, while
  application context stays in developer messages (#57279).
- **Automatic review of agent calls.** Behind `guardian_native_multi_agent_history`, off by default
  (#57441), Multi-Agent V2 calls to `spawn_agent`, `send_message`, `followup_task` and
  `interrupt_agent` need Guardian review (#57451). The review itself is in
  [agent-authorization.md §3](../practices/agent-authorization.md#3-codexs-automatic-approval-review-volatile-a3).
- **Managed requirements.** `requirements.toml` accepts `[network_proxy]`, with
  `[experimental_network]` kept as an alias; one layer may not hold both (#57286). The pull request
  tells policy publishers to keep using `[experimental_network]` until every client and validation
  layer supports the new name.
- **Memory.** Memory baseline files are limited to 10 MiB, and oversized working files are skipped
  (#57240).
- **Model catalog.** The notes add GPT-6.1 Terra to the bundled, Vertex AI and Amazon Bedrock
  catalogs. The bundled `models.json` already held `gpt-6.1-terra` at `rust-v0.165.0`, and its entry
  is the same at `rust-v0.166.0`: context window 500,000 (maximum 872,000), default reasoning `low`,
  tool mode `code_mode_only`. The new part is therefore the Vertex AI and Bedrock routes. The notes
  do not establish account access on either route.

## 15. Selected November release changes [as-of 2026-11-25]

- [0.169.0](https://github.com/openai/codex/releases/tag/rust-v0.169.0) keeps project config
  and MCP servers disabled for `codex exec` in untrusted directories, including under
  `workspace-write`. The release documents `--trust` on `codex exec` and `codex review`
  as a way to save project trust explicitly. L, read 2026-11-25.
- [0.171.0](https://github.com/openai/codex/releases/tag/rust-v0.171.0) adds GPT-6.2 Sol and
  Astra to the catalog, with Sol selected by default. It enables the TUI workspace by
  default and shows subagent transcripts alongside the main conversation. L, read 2026-11-25.
- [0.172.0](https://github.com/openai/codex/releases/tag/rust-v0.172.0) makes `codex exec resume`
  reuse the previous run's sandbox permissions, directory and workspace roots by default.
  With a cached tool list, an optional stdio MCP server now waits for a tool call before
  it starts. L, read 2026-11-25.

## 16. Sandbox retry approval in Codex CLI 0.179.0 [as-of 2026-12-20]

The release notes say a retry outside the sandbox requires separate approval.
They also say directory access through a symbolic link keeps the read-only
sandbox restrictions. L [refresh-dec20-10].

## 17. Default approval reviewer and exec flags in Codex CLI 0.180.0 [as-of 2026-12-23]

These claims come from the release notes, the pull requests and the source at the tag
`rust-v0.180.0` (L). No client was run, so runtime behavior is UNVERIFIED.

- **Automatic review can be the default.** When no reviewer is configured, 0.180.0 proposes
  automatic review if all of these conditions are true: [refresh-dec23-1, refresh-dec23-2]
  - The model provider is the built-in OpenAI provider, with its default endpoint or a recognized
    OpenAI API URL.
  - The `guardian_approval` feature is on. It is on by default.
  - The effective approval policy is `on-request` or granular.
  - The effective permissions resolve to `workspace-write`.

  In all other cases it proposes the user. The source at `rust-v0.179.0` proposed the user in every
  case.
- **Managed requirements come after the proposal.** If they do not allow the proposed reviewer, Codex
  uses the reviewer that they require. A test at the tag gets automatic review for a read-only profile
  in this way. [refresh-dec23-2]
- **A setting can keep a person as the thread reviewer.** The release keeps an explicit choice, such
  as `approvals_reviewer = "user"`, if managed requirements allow it. A connected app or tool that has
  a permitted reviewer of its own still uses that one, as §9 describes for 0.172.0. The
  [source at the 0.180.0 tag](https://github.com/openai/codex/blob/rust-v0.180.0/codex-rs/core/src/connectors.rs)
  has the same order. [refresh-dec23-1]
- **The documentation disagrees.** The [Configuration Reference](https://learn.chatgpt.com/docs/config-file/config-reference),
  read on 2026-12-23, says that the CLI uses `user` unless configuration or policy overrides it. It
  gives automatic review as the default for the desktop app only. The page names no version.
  [refresh-dec23-3]
- **Flags for one run.** `codex exec` and `codex review` accept `--effort`. The other new flags work
  only in local runs, and each has its own scope: [refresh-dec23-4]
  - `--verbosity` and `--reasoning-summary`: exec and review. A fork needs a prompt for `--verbosity`.
  - `--service-tier`: a new prompt, a fork or a review, but not a resume.
  - `--web-search`: a prompt, a resume, or a fork that has a prompt, but not a review.
  - `--approvals-reviewer`: a prompt, a resume or a fork, but not a review.
  - `--read-memories` and `--no-read-memories`: a new prompt or a review.
- **Old overrides can give a warning.** Where a headless command handles one of these keys, it prints a
  deprecation warning on stderr if the caller sets the key with `-c`. The effect of the old override
  differs by command. Cloud exec rejects `-c model_reasoning_effort`, and a local resume keeps the saved
  reasoning summary unless the caller passes `--reasoning-summary`. [refresh-dec23-5]

## Sources

- Read 2026-12-22 from their Markdown sources, for the passages dated that day in §§6–9: Config
  basics <https://learn.chatgpt.com/docs/config-file/config-basic>; Configuration Reference
  <https://learn.chatgpt.com/docs/config-file/config-reference>; approvals and security
  <https://learn.chatgpt.com/docs/agent-approvals-security>; Permissions
  <https://learn.chatgpt.com/docs/permissions>; hooks <https://learn.chatgpt.com/docs/hooks>; App
  Server <https://learn.chatgpt.com/docs/app-server>; CLI
  <https://learn.chatgpt.com/docs/cli/reference>; subagents
  <https://learn.chatgpt.com/docs/agent-configuration/subagents>.
- `AGENTS.md` <https://learn.chatgpt.com/docs/agent-configuration/agents-md>; loader source
  <https://github.com/openai/codex/blob/main/codex-rs/core/src/agents_md.rs> (last commit
  2026-09-16); `models.json` at `rust-v0.157.0`
  <https://raw.githubusercontent.com/openai/codex/rust-v0.157.0/codex-rs/models-manager/models.json>
  [chk-codex-models]; goals
  <https://developers.openai.com/cookbook/examples/codex/using_goals_in_codex.md>.
- Config reference <https://learn.chatgpt.com/docs/config-file/config-reference> and permissions
  <https://learn.chatgpt.com/docs/permissions> (2026-09-27, 2026-10-01); hooks
  <https://learn.chatgpt.com/docs/hooks> (2026-09-29, 2026-10-01; pre-tool output and shell-session
  coverage read 2026-10-09); issue
  <https://github.com/openai/codex/issues/17532> (2026-09-29, 2026-10-01); app-server
  <https://learn.chatgpt.com/docs/app-server> (2026-09-24, 2026-10-01); CLI reference
  <https://learn.chatgpt.com/docs/cli/reference> (2026-10-01); approvals and security
  <https://learn.chatgpt.com/docs/agent-approvals-security> (2026-09-25, 2026-10-01; the
  developers.openai.com address redirects there).
- Question tools: `request_user_input_spec.rs`, `request_user_input_async.rs` and
  `protocol/src/request_user_input.rs` <https://github.com/openai/codex/tree/main/codex-rs> (2026-10-05).

Checks defined here (verdict PASS, read 2026-09-25):
- [chk-codex-models] Codex `models.json` at `rust-v0.157.0`: the GPT-6 base-instruction lines in §5.

Evidence ids in brackets resolve in [`../_evidence/2026-09-25.jsonl`](../_evidence/2026-09-25.jsonl).
Own observations (O) are the maintainers' own probes and runs, unpublished, each dated and scoped
where it appears: the sandbox probes, the read-only review, the isolation runs, the app-server probes
and an environment check.

Sources for sections dated 2026-10-28 (L, vendor documentation; runtime behavior not tested):

- <https://github.com/openai/codex/releases/tag/rust-v0.164.0>, read 2026-10-28.
- <https://github.com/openai/codex/releases/tag/rust-v0.165.0>, read 2026-10-28.

Sources for sections dated 2026-10-31 (L, vendor release notes, pull requests and catalog source;
runtime behavior not tested):

- <https://github.com/openai/codex/releases/tag/rust-v0.166.0> (published 2026-10-29), read
  2026-10-31.
- `models.json` at `rust-v0.166.0`
  <https://raw.githubusercontent.com/openai/codex/rust-v0.166.0/codex-rs/models-manager/models.json>,
  compared with the same file at `rust-v0.165.0`, read 2026-10-31.
- <https://github.com/openai/codex/pull/56553>, read 2026-10-31.
- <https://github.com/openai/codex/pull/57181>, read 2026-10-31.
- <https://github.com/openai/codex/pull/57198>, read 2026-10-31.
- <https://github.com/openai/codex/pull/57203>, read 2026-10-31.
- <https://github.com/openai/codex/pull/57204>, read 2026-10-31.
- <https://github.com/openai/codex/pull/57227>, read 2026-10-31.
- <https://github.com/openai/codex/pull/57240>, read 2026-10-31.
- <https://github.com/openai/codex/pull/57242>, read 2026-10-31.
- <https://github.com/openai/codex/pull/57262>, read 2026-10-31.
- <https://github.com/openai/codex/pull/57279>, read 2026-10-31.
- <https://github.com/openai/codex/pull/57286>, read 2026-10-31.
- <https://github.com/openai/codex/pull/57441>, read 2026-10-31.
- <https://github.com/openai/codex/pull/57451>, read 2026-10-31.
- <https://github.com/openai/codex/pull/57500>, read 2026-10-31.
- <https://github.com/openai/codex/pull/57839>, read 2026-10-31.
