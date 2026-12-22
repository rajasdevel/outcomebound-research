---
last_checked: 2026-12-22
volatility: VOLATILE (tool approval defaults, plugin execution, trust and the client rollout change between releases)
sources:
  - https://github.com/cline/cline (read 2026-12-22)
  - https://raw.githubusercontent.com/cline/cline/main/LICENSE (read 2026-12-22)
  - https://raw.githubusercontent.com/cline/cline/main/CHANGELOG.md (read 2026-12-22)
  - https://raw.githubusercontent.com/cline/cline/main/sdk/CHANGELOG.md (read 2026-12-22)
  - https://raw.githubusercontent.com/cline/cline/main/sdk/ARCHITECTURE.md (read 2026-12-22)
  - https://raw.githubusercontent.com/cline/cline/main/sdk/README.md (read 2026-12-22)
  - https://raw.githubusercontent.com/cline/cline/main/sdk/packages/agents/src/agent-runtime.ts (read 2026-12-22)
  - https://docs.cline.bot/sdk/architecture/hub-spoke (read 2026-12-22)
  - https://docs.cline.bot/sdk/reference/agent (read 2026-12-22)
  - https://docs.cline.bot/sdk/guides/permission-handling (read 2026-12-22)
  - https://docs.cline.bot/customization/cline-rules (read 2026-12-22)
  - https://docs.cline.bot/customization/skills (read 2026-12-22)
  - https://docs.cline.bot/core-workflows/plan-and-act (read 2026-12-22)
  - https://docs.cline.bot/core-workflows/checkpoints (read 2026-12-22)
  - https://docs.cline.bot/features/auto-compact (read 2026-12-22)
---

# Cline: SDK runtime, hub and control

Cline is now two things: a coding assistant for editors and the terminal, and a TypeScript SDK that
its clients share. This page covers the runtime, control and state. For the instruction files that
Cline loads, see also [Other coding harnesses](others.md#cline).

All claims are lab guidance (L): Cline's documentation, source and changelogs, read 2026-12-22 at
the URLs above. Source links to `main` can be ahead of a release. Nothing was installed or run.

## 1. Scope and versions

- The repository offers an SDK, IDE extensions, a CLI and a desktop app, under Apache-2.0
  ([repository](https://github.com/cline/cline)). The licence of the repository does not show that
  every client's source is public.
- The extension changelog records an SDK runtime in 4.0.0 and a rollback in 4.0.1 to the 3.89.2
  extension code. Version 4.1.0 then shipped one package with both the old and the SDK extension.
  It activates one for each window through a staged rollout. Later entries still name a legacy
  bundle. A version number therefore does not show which implementation a window runs
  ([changelog](https://raw.githubusercontent.com/cline/cline/main/CHANGELOG.md)).
- The newest entries read were extension 4.1.30 and SDK 0.2.3.

## 2. The loop

- `AgentRuntime` holds messages and run state in memory. Its API has `run`, `continue`, `abort`,
  `subscribe`, `snapshot` and `restore`. `restore` replaces the history and resets run state, and
  keeps tools, hooks, model, identity and subscribers
  ([Agent reference](https://docs.cline.bot/sdk/reference/agent)). Session persistence is in the
  core package, not in this loop.
- Tool calls run one after another by default. Adjacent calls that are marked parallel can run
  together. A tool with `lifecycle.completesRun` can end the run when it succeeds
  ([runtime source](https://raw.githubusercontent.com/cline/cline/main/sdk/packages/agents/src/agent-runtime.ts)).

## 3. Approval, trust and plugins

- **SDK default.** A tool that has no `toolPolicies` entry is enabled and auto-approved. A policy
  can disable a tool or require approval
  ([permission guide](https://docs.cline.bot/sdk/guides/permission-handling)). An application that
  embeds the SDK therefore does not ask before a tool runs unless it says so. Do not carry an
  editor's approval behaviour over to an embedded agent (inference).
- **Plan and Act.** Plan mode cannot change files or run commands. Act mode can, and it keeps the
  conversation. Each mode can use its own model
  ([Plan and Act](https://docs.cline.bot/core-workflows/plan-and-act)). This is a product mode, not
  a sandbox.
- **Folder trust.** The notes of extension 4.1.29 (2026-12-16) say that it asks before it starts in a
  folder that is not trusted, for each folder of a multi-root window, and does not load hooks from an
  untrusted one. The reason they give is that a folder's rules, skills, hooks and plugins load without a
  further step ([changelog](https://raw.githubusercontent.com/cline/cline/main/CHANGELOG.md)). The notes do not say
  whether both extension bundles behave alike. SDK 0.2.3 adds a trusted-folder list; trust applies to the
  exact folder, not to its children, and folders inside Cline's own directories are always trusted ([SDK
  changelog](https://raw.githubusercontent.com/cline/cline/main/sdk/CHANGELOG.md)).
- **Plugins.** SDK 0.0.94 removed in-process plugin execution and its silent fallback. Plugins run
  in worker threads (the default) or in an opt-in subprocess mode (`CLINE_PLUGIN_MODE=sandbox`)
  ([SDK changelog](https://raw.githubusercontent.com/cline/cline/main/sdk/CHANGELOG.md)). The [plugin
  reference](https://docs.cline.bot/sdk/plugins) calls the worker crash isolation and not a security boundary: it shares the
  memory limit, environment and native addons of the host. The subprocess mode does not apply the
  per-session plugin policy and does not report plugin status, so it can load a plugin that a session
  left out (inference). Without the runtime bootstrap, both modes refuse to load plugins. Tool approval
  is a separate control.
- **Agent Plugins.** The hub host discovers packages under `~/.agents/plugins/` automatically. It
  does not scan a workspace's `.agents/plugins` directory by default
  ([SDK README](https://raw.githubusercontent.com/cline/cline/main/sdk/README.md)).

## 4. Hub, sessions and recovery

The SDK has local, hub and remote runtime hosts
([architecture](https://raw.githubusercontent.com/cline/cline/main/sdk/ARCHITECTURE.md)). A hub is
one daemon on a machine that coordinates sessions, events and approvals. It does not run the agent
loop. Worker processes do, and a session continues when a client disconnects. The hub keeps a SQLite
index and a folder for each session
([hub design](https://docs.cline.bot/sdk/architecture/hub-spoke)).

| Mechanism | Documented behaviour | Limit |
| --- | --- | --- |
| Rules | Workspace and global rules combine; workspace rules win a conflict. A `paths` condition limits a rule to matching work ([rules](https://docs.cline.bot/customization/cline-rules)) | A rule is model context, not enforcement |
| Skills | Name and description load first; the body loads when the model picks the skill ([skills](https://docs.cline.bot/customization/skills)) | Selection is model behaviour |
| Compaction | Auto Compact summarizes history near the context limit. A note gives rule-based truncation to other models but does not name the supported ones ([Auto Compact](https://docs.cline.bot/features/auto-compact)) | The page says context is never truly lost because of checkpoints; retention was not measured |
| Checkpoints | A shadow Git repository records project files after each tool use. Restore files, the task, or both ([checkpoints](https://docs.cline.bot/core-workflows/checkpoints)) | A file snapshot does not undo a remote call or a sent message (inference) |

## Limits and open questions

The implementation that a given installation runs, parity between clients, recovery after a crash,
sandbox coverage and task quality are UNVERIFIED. Check again when the approval default, plugin
execution, folder trust or the extension rollout changes.
