---
last_checked: 2026-12-22
volatility: VOLATILE (frequent releases change launch permissions, message delivery, restore and handoff)
sources:
  - https://github.com/mvschwarz/openrig/releases/tag/v0.8.1 (read 2026-12-22)
  - https://raw.githubusercontent.com/mvschwarz/openrig/v0.8.1/README.md (read 2026-12-22)
  - https://github.com/mvschwarz/openrig/blob/v0.8.1/ARCHITECTURE.md (read 2026-12-22)
  - https://github.com/mvschwarz/openrig/blob/v0.8.1/SECURITY.md (read 2026-12-22)
  - https://github.com/mvschwarz/openrig/blob/v0.8.1/docs/reference/agent-spec.md (read 2026-12-22)
  - https://github.com/mvschwarz/openrig/blob/v0.8.1/packages/daemon/src/domain/queue-repository.ts (read 2026-12-22)
  - https://openrig.dev/docs/messaging (read 2026-12-22)
  - https://openrig.dev/docs/coordination (read 2026-12-22)
  - https://openrig.dev/docs/continuity (read 2026-12-22)
  - https://openrig.dev/docs/workflows (read 2026-12-22)
  - https://openrig.dev/specs/edge-types (read 2026-12-22)
  - https://openrig.dev/blog/agent-civilizations (read 2026-12-22)
  - https://github.com/EliasOenal/OpenRig (read 2026-12-22)
---

# OpenRig: persistent seats around existing coding harnesses

[mvschwarz/openrig](https://github.com/mvschwarz/openrig) runs a team of coding agents from a
daemon on a person's machine, and can hand work to another host. It runs ordinary Claude Code and
Codex sessions inside tmux, runs Pi and Oh My Pi through RPC runners, and adds coordination around
them ([README](https://raw.githubusercontent.com/mvschwarz/openrig/v0.8.1/README.md)). It is not [EliasOenal/OpenRig](https://github.com/EliasOenal/OpenRig), a
multi-user agent runtime built on Firejail sandboxes and network segmentation.

L marks the maker's documentation and source, A one person's account. All sources were read on
2026-12-22; the latest release was
[v0.8.1](https://github.com/mvschwarz/openrig/releases/tag/v0.8.1), published 2026-12-20. The pages
on openrig.dev can describe another version. OpenRig was not installed or run.

## 1. What persists

Team state lives in a SQLite database that a local daemon owns. The `rig` CLI, a terminal UI and an
MCP server talk to it over local HTTP. The agents themselves are not modified (L,
[architecture](https://github.com/mvschwarz/openrig/blob/v0.8.1/ARCHITECTURE.md)). The daemon also
serves a web page, Studio. The older React web UI is in maintenance mode (L,
[README](https://raw.githubusercontent.com/mvschwarz/openrig/v0.8.1/README.md)).

A seat is a stable name, role and set of tasks. The native session that occupies it can be
replaced. The harness keeps its own model and tool loop, and OpenRig owns launch, routing and
recovery around it (inference).

## 2. Delivery, owned work and acceptance are separate

- `rig send` types a message into another agent's terminal. `--verify` checks only that the text
  reached the terminal. A normal send to an agent
  that waits at a permission prompt or menu is refused.
  By default, a send into a draft that a person is typing submits the combined text; a typing guard
  or a refuse setting prevents this (L, [messaging](https://openrig.dev/docs/messaging)).
- A queue task has one assigned agent and a history. It stays assigned through compaction, restart
  and a new occupant. Closing needs a reason. `handoff` closes one task and opens the next in one
  step. Closing records that the work was passed on; acceptance is recorded on the next task
  (L, [coordination](https://openrig.dev/docs/coordination)).
- In a workflow, finishing one step creates the task for the following one. The next agent still
  judges the work (L, [workflows](https://openrig.dev/docs/workflows)).

A handoff to another host has a limit that the source states. The successor's id is derived from
the source task, destination and host, so a retry to the same target converges. If the source is
not yet closed and a retry names another destination, the first successor can remain live
(L, [queue source](https://github.com/mvschwarz/openrig/blob/v0.8.1/packages/daemon/src/domain/queue-repository.ts),
`deriveCrossHostSuccessorId`). A handoff also does not make a file edit, a push or a remote call
atomic with it (inference).

## 3. Permissions and machine changes

Read the [README section on machine changes](https://raw.githubusercontent.com/mvschwarz/openrig/v0.8.1/README.md)
before an install (L, all items below):

- The kernel agents that OpenRig starts get broader permissions than a project team. On Codex they
  run unsandboxed and never ask (`-s danger-full-access -a never`). On Claude Code the defaults
  pre-approve file tools, web access and operating commands, and this covers reading files in the
  user's home directory. A permission policy, a seat setting or a Codex profile replaces the
  default. The `workshop` team, for example, also ships with broad access.
- A newly created Claude team starts in Claude Code's own auto mode when no policy of the rig or the
  member, no native rule of the member and no saved seat choice says otherwise. Auto mode can still ask,
  and user, project and managed settings still apply. If auto mode is not available, that launch falls back
  to the earlier defaults. Existing Claude seats outside the kernel without an explicit choice keep those
  defaults too, and so do Codex seats without a policy, a native selection or a named profile. For Claude the
  earlier default is `acceptEdits` with allowances for project reads, ordinary `rig` commands and common test
  commands; lifecycle commands such as `rig up` and `rig down` still ask
  ([RigSpec](https://github.com/mvschwarz/openrig/blob/v0.8.1/docs/reference/rig-spec.md#team-launch-defaults)).
- Setup and launch write trust settings and hooks for the providers and pre-trust the workspace.
  Pointing `OPENRIG_HOME` elsewhere still leaves the provider files shared.
- When Codex's `config.toml` cannot be read, the step that records workspace trust may handle it as
  an empty file and replace it. The JSON writers for Claude do not change a file that they cannot
  read. The README does not promise full preservation or rollback, and asks for a backup of the
  provider files first.

Edges between seats are not access control. Only `delegates_to` and `spawned_by` set launch order.
`delegates_to` also routes queue escalations, and `escalates_to` is the fallback route for them.
`can_observe`, `collaborates_with` and `escalates_to` do not affect launch order. Edges do not route
messages or control permissions, and the reference calls these unenforced capabilities aspirational
(L, [edge types](https://openrig.dev/specs/edge-types)).

The security policy says that OpenRig is for a person's own machine or a trusted private network.
A fix on the main branch can be missing from the released package
(L, [SECURITY](https://github.com/mvschwarz/openrig/blob/v0.8.1/SECURITY.md)).

## 4. Recovery has several outcomes

`rig down` tries to save a snapshot. `rig up <name> --existing` restores from a usable snapshot and
reports each agent as resumed, rebuilt or started fresh. It asks before it starts an agent fresh
that could not resume (L, [continuity](https://openrig.dev/docs/continuity)). A fresh start is not a
restored conversation. Managed compaction applies to Claude agents (same page).

The AgentSpec reference accepts only the `interactive_resident` execution mode and rejects
`wake_on_demand` (L,
[reference](https://github.com/mvschwarz/openrig/blob/v0.8.1/docs/reference/agent-spec.md)).

## 5. The civilization account

The maker writes that a fleet grew to a few hundred agents, with only a small number working at one
time, and uses civilization as a frame for scope growth and mistaken approvals between agents (A,
[article](https://openrig.dev/blog/agent-civilizations), dated 2026-09-18). It is one maker's
account. It does not establish output quality, cost or an advantage over a small team.

## Limits and open questions

A mixed-harness restore after power loss, wrong-seat delivery under replacement races, preservation
of stricter native permission settings and accepted output over long work are UNVERIFIED.
