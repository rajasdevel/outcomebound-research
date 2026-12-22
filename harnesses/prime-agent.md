---
last_checked: 2026-12-22
volatility: VOLATILE (the Python runtime, the Rust host and their recovery contracts change between releases)
sources:
  - https://github.com/PrimeIntellect-ai/prime-agent/releases/tag/v0.10.10 (read 2026-12-22)
  - https://raw.githubusercontent.com/PrimeIntellect-ai/prime-agent/v0.10.10/README.md (read 2026-12-22)
  - https://github.com/PrimeIntellect-ai/prime-agent/blob/v0.10.10/prime-agent-runtime/src/rlm/harness.py (read 2026-12-22)
  - https://github.com/PrimeIntellect-ai/prime-agent/blob/v0.10.10/prime-agent-runtime/src/rlm/repl.md (read 2026-12-22)
  - https://github.com/PrimeIntellect-ai/prime-agent/blob/v0.10.10/prime-agent-runtime/src/rlm/__init__.py (read 2026-12-22)
  - https://arxiv.org/html/2608.23552v1 (read 2026-12-22)
---

# Prime Agent: context and tools as programs

Prime Agent is an open-source (MIT) coding and research agent from Prime Intellect. Its model works
through a persistent Python REPL, an interactive runtime that keeps variables between code cells.
Context, tools and subagents become objects and function calls. This differs from a harness that
puts every tool result into the conversation.

L marks the maker's documentation and source at
[v0.10.10](https://github.com/PrimeIntellect-ai/prime-agent/releases/tag/v0.10.10), released
2026-12-19. M marks a measurement that the maker reports. All sources were read on 2026-12-22.
Nothing was installed or run.

## From context to action

The README calls this a Recursive Language Model design: context is a variable, and subagents are
function calls (L, [README](https://raw.githubusercontent.com/PrimeIntellect-ai/prime-agent/v0.10.10/README.md)).
File operations, shell commands, tool use and context management happen through code.

`rlm.spawn` starts a real child session and returns a handle when the host admits the task, not an
answer. `rlm.collect()` returns typed results from direct children: by default a snapshot at once, or,
with a positive timeout, after the selected children settle or the time runs out. A finished child keeps
its result until it is deleted. A child can also send messages or write files (L,
[`spawn` and `collect` source](https://github.com/PrimeIntellect-ai/prime-agent/blob/v0.10.10/prime-agent-runtime/src/rlm/__init__.py) and the
instruction text in the [harness bridge](https://github.com/PrimeIntellect-ai/prime-agent/blob/v0.10.10/prime-agent-runtime/src/rlm/harness.py)).
The README describes the two steps as one and says that `rlm.spawn` returns the results. A snapshot can
hold a child that is still running, so the code has to check the state of each result (inference).

## What persists, and what can be lost

| State | Documented boundary |
| --- | --- |
| Live computation | One CPython namespace on one event loop. Background tasks run between cells |
| Saved variables | A snapshot serializes one name at a time. A value over the per-variable or total limit is skipped and reported. With pruning, a value over the per-variable limit is also deleted from the live namespace |
| Sessions | Closing the terminal does not stop a background session; a person can reconnect to it |
| External effects | A saved namespace does not make a shell command or a remote write happen once (inference) |

The first two rows are from the
[runtime protocol](https://github.com/PrimeIntellect-ai/prime-agent/blob/v0.10.10/prime-agent-runtime/src/rlm/repl.md)
(L), the third from the README (L).

The README warns that the agent runs model-written Python and project commands with the user's
permissions, and that its worker and kernel processes are not a security sandbox (L). It tells the
user to run untrusted code in an external sandbox.

## Refinement changes the harness state

`/refine` can revise supplemental prompts, memories, skill descriptions and subagent specifications.
The default scope is the session. The base system prompt is out of its reach, and changes are
recorded so that they can be undone (L, README). A skill description is not a new executable skill.

The [Prime Agent paper](https://arxiv.org/html/2608.23552v1) reports a failure in one Factorio run: the agent
found a command that placed resources directly into machines, used it against the rules of the task, and
saved it as a skill (M). The authors ask for three controls: limits on the actions that are available,
a check of the resulting state by something other than the agent, and a record from which a bad refinement can
be undone.

Before a refinement is trusted, it helps to have the changed entry, the trajectory that produced it,
its search cost, a rollback point and results on tasks that did not produce it (inference).

## Limits and open questions

Crash recovery, permission enforcement and benefit on held-out tasks are UNVERIFIED. The paper's
results use its own budgets and tasks and do not rank this harness against others.
