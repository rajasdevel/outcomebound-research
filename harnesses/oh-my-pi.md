---
last_checked: 2026-12-22
volatility: VOLATILE (the fork changes tools, integrations and defaults in frequent releases)
sources:
  - https://github.com/can1357/oh-my-pi/releases/tag/v19.9.1 (read 2027-01-01)
  - https://github.com/can1357/oh-my-pi/issues/25012 (read 2027-01-01)
  - https://github.com/can1357/oh-my-pi/blob/v19.9.1/packages/coding-agent/src/extensibility/tool-event-input.ts (read 2027-01-01)
  - https://github.com/can1357/oh-my-pi/releases/tag/v19.9.0 (read 2026-12-31)
  - https://github.com/can1357/oh-my-pi/releases/tag/v19.8.9 (read 2026-12-22)
  - https://raw.githubusercontent.com/can1357/oh-my-pi/v19.8.9/README.md (read 2026-12-22)
  - https://github.com/can1357/oh-my-pi/blob/v19.8.9/docs/agent-hub.md (read 2026-12-22)
  - https://github.com/can1357/oh-my-pi/blob/v19.8.9/docs/session-operations-export-share-fork-resume.md (read 2026-12-22)
---

# Oh My Pi: editing and IDE tools inside the loop

Oh My Pi (`omp`) is a fork of [Pi](pi.md) by Stencil Labs, with a Bun runtime and a Rust core. It
differs from Pi mainly in its edit protocol, code intelligence and programmable tool access. It is
a different project from Oh My OpenAgent.

All claims are lab guidance (L) from the
[v19.8.9 README](https://raw.githubusercontent.com/can1357/oh-my-pi/v19.8.9/README.md), released
2026-12-22 and read the same day, unless a line cites another file. Nothing was installed or run.

## Mechanisms that change the work

| Mechanism | What it does | Limit |
| --- | --- | --- |
| Hashline editing | The model points at content-hash anchors instead of retyping old text. A stale file rejects the patch; the tool list also names stale-anchor recovery | A valid anchor does not show a correct change (inference) |
| Structural edits | `ast_edit` stages a proposal; the agent then resolves it with a reason | The agent supplies the reason itself, so this is not a human gate (inference) |
| Language servers | Diagnostics and navigation reach the model. A rename runs `workspace/willRenameFiles` before a file moves | Coverage depends on the configured server |
| Debuggers (DAP) | The agent sets breakpoints, steps and inspects a running program | A debugger shows only the path that ran (inference) |
| Python and Bun kernels | Cells keep state and call the agent's own tools over a loopback bridge | This is not a documented security sandbox |
| Internal URLs | `pr://`, `issue://`, `skill://`, `ssh://` and others work in file-shaped tools | One syntax does not give equal permissions or effects (inference) |

## Delegation, control and inputs

- `task` starts subagents in parallel, optionally in isolated workspaces. Agent Hub shows their
  activity, usage and transcripts, and lets a person steer or kill them
  ([Agent Hub](https://github.com/can1357/oh-my-pi/blob/v19.8.9/docs/agent-hub.md), read 2026-12-22).
- An optional advisor model reads every turn on its own context and adds notes. It costs extra
  model calls (inference).
- Roles send normal turns, planning, subagents and advice to different models.
- Several tools are off by default behind settings, among them `github`, `checkpoint`, `rewind`
  and the memory tools. A feature in the README is not evidence that a session runs it.
- omp reads instruction files and skills of other harnesses from the repository, among them
  `AGENTS.md`, `CLAUDE.md`, `.claude/`, `.codex/` and `.agents/`.
- Opening a repository is meant to activate what the project ships: its configuration, code
  extensions and hooks, its tools, commands, skills and rules, and its MCP servers. `--no-tools`
  disables only built-in tools.
- Stream rules abort a response that matches a pattern, inject the rule and retry.
- `/fresh` resets the provider's stream state and keeps the local transcript
  ([session operations](https://github.com/can1357/oh-my-pi/blob/v19.8.9/docs/session-operations-export-share-fork-resume.md), read 2026-12-22).

## Media calls in 19.9.0 [as-of 2026-12-31]

[Version 19.9.0](https://github.com/can1357/oh-my-pi/releases/tag/v19.9.0) (2026-12-29) removes the
`generate_image` and `tts` tools. The agent now makes images and speech from code in an eval cell, with
`media.image.gen`, `media.image.edit` and `media.speech.speak`. Change approval rules for the old tools to
`media`. One setting, `media.enabled`, replaces `generate_image.enabled` and `speechgen.enabled`, with
`true` as the default. If one of the old settings was `false`,
set the new one to `false` (inference). L [refresh-dec31-20]

## File paths in edit hooks [as-of 2027-01-01]

A hook that allows or blocks edits by path needs [version 19.9.1](https://github.com/can1357/oh-my-pi/releases/tag/v19.9.1)
(2026-12-30) or later. Before it, `tool_call` and `tool_result` hooks got no `path` for an `edit` call in the default
`sloppy` format. Sometimes they got a line of the file text in its place. The person who
[reported it](https://github.com/can1357/oh-my-pi/issues/25012) had a path list that missed real files and refused
other edits. The release notes say that 19.9.1 corrects this. A hook does not always get both `path` and `paths`: that
depends on the edit format and the number of files, and the
[source](https://github.com/can1357/oh-my-pi/blob/v19.9.1/packages/coding-agent/src/extensibility/tool-event-input.ts)
has the rule. The destination of a hashline move is not in the list. L, A for the report [refresh-jan1-19]. Nothing was run.

## Limits and open questions

The README gives edit-success and token figures for particular older models. They are vendor
claims and are not repeated here. Runtime safety, restart recovery and task quality against other
harnesses are UNVERIFIED.
