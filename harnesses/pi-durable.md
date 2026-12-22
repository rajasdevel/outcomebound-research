---
last_checked: 2026-12-22
volatility: VOLATILE (experimental API; task, tool and storage contracts change between releases)
sources:
  - https://github.com/earendil-works/pi/releases/tag/v1.11.0 (read 2026-12-22)
  - https://raw.githubusercontent.com/earendil-works/pi/v1.11.0/packages/durable/README.md (read 2026-12-22)
  - https://raw.githubusercontent.com/earendil-works/pi/v1.11.0/packages/durable/docs/spec.md (read 2026-12-22)
  - https://raw.githubusercontent.com/earendil-works/pi/v1.11.0/packages/durable/CHANGELOG.md (read 2026-12-22)
  - https://earendil.com/posts/pi-durable/ (read 2026-12-22)
---

# Pi Durable: agent work that survives a process restart

Pi Durable is an experimental TypeScript library for applications that keep agent work in storage.
Earendil published it on 2026-10-01 and states that it does not replace the Pi terminal agent
([launch post](https://earendil.com/posts/pi-durable/), read 2026-12-22). The [Pi profile](pi.md)
covers the terminal agent, and its sections on Pi Durable give the launch history and a Cloudflare
example. This page gives the contracts at
[v1.11.0](https://github.com/earendil-works/pi/releases/tag/v1.11.0), released 2026-12-21.

Every product claim is lab guidance (L): the package
[README](https://raw.githubusercontent.com/earendil-works/pi/v1.11.0/packages/durable/README.md),
[specification](https://raw.githubusercontent.com/earendil-works/pi/v1.11.0/packages/durable/docs/spec.md)
and [changelog](https://raw.githubusercontent.com/earendil-works/pi/v1.11.0/packages/durable/CHANGELOG.md)
at that tag, all read 2026-12-22. Nothing was run. The README warns that the API changes between
releases without notice.

## 1. Committed state drives execution

- A commit is atomic. It can append transcript entries, change typed documents and create tasks
  together. A subscriber to commits sees a commit only after it is stored. A live watch can be ahead of
  storage: progress such as streamed text can be shown from a deferred commit, and a crash loses it.
- A conversation is a transcript. An extension bundles tools, prompt sections, hooks, wrappers and
  tasks. A registry holds the extensions that this process installed. A conversation stores the
  names that it selects, not the code. After a restart, the host installs the same extensions again.
- A task is a state machine whose progress is stored phase by phase, so a restart continues from the
  last stored one. Model generation and each tool call are built-in tasks. Every task has an owner:
  a conversation or another task.

One input runs like this: a generation task calls the model; each tool call becomes a task that
commits its intent, runs and commits its result; the next generation reads the results; the
submission settles when no tool call is left.

The external effect of a tool is outside the storage commit. A stored intent does not show whether
the effect finished (inference).

## 2. Recovery of tool calls

- A tool call commits its final arguments and its replay policy before `execute()` runs.
- Recovery repeats a cut-off call only when `replay: "safe"` holds twice: in the stored record and
  in the tool as it is defined now. In any other case the call ends as an `interrupted` error that
  carries whatever output had been committed.
- Repeated interruption has a cap, `settings.restartLimit`. A replay-safe call that reaches it is
  not run again and reports `restart_limit`.
- Submitting again under an earlier `requestId` creates nothing new; the host gets the first
  submission back.
- A tool that calls another tool creates a separate task with its own replay policy. A replay-safe
  caller that runs again gets its earlier nested calls back. This relies on an unchanged call
  sequence or on explicit keys; after a wake, explicit keys are required.
- A task can be created with `abandonOnRestart`. When a new harness starts scheduling and finds it
  unfinished, it marks the task for abort instead of resuming it, and the mark reaches the ordinary work the
  task owns. The abort handler runs afterwards, and it waits if the task's definition is missing. Opening the
  storage only to inspect it marks nothing. A child is kept when its owner is a tool task that had not started
  to execute or was parked, because that owner runs again. Nested calls and child tasks made by a tool
  that is not replay-safe get this flag by default.

None of these makes an external write happen once. A tool that writes outside the storage still
needs an idempotency key or a reconciliation step (inference).

## 3. Waiting, gates and code mode

- A `beforeTool` hook can block a call, change its arguments, or park it until a signal or a time,
  for example until a person approves it. Each wake before intent is stored starts the chain again from
  the first selected hook, and the chain stops at the first block or sleep. Reopening the harness, or
  installing a different set of extensions, also wakes a parked call. The hooks that then decide are those of
  the installed extensions that the conversation selects at that time. A later hook can still change the arguments that an earlier hook approved, so an
  approval guard belongs after the hooks that rewrite arguments (inference). Once intent is stored,
  an admitted replay of an interrupted call uses the stored arguments and does not run `beforeTool` again.
- Hooks apply only in conversations that select their extension. By default a conversation selects
  every installed extension, but a conversation with a narrower selection can run without a guard. A
  `beforeTool` hook that throws blocks the call. Other hooks that throw are reported and skipped.
- Code mode runs model-written JavaScript in a QuickJS sandbox. Each tool call in the script is a
  nested task. After a restart, the script runs again and receives the journaled results in the same
  order. The call ends with an error if the script takes another path, if the sandbox or the code
  mode version changed, or if its timeout passed.
- A tool's `callers` setting separates what the model may call from what other tools may call.

## 4. Ownership, abort and subagents

- A subagent is a conversation that a tool task owns. Abort of the call aborts the child.
- Abort runs from the bottom of the ownership tree upwards, so each task undoes its own effects in
  its own handler. The library does not roll back external effects (inference).
- A task with `background: true` is a boundary. A plain conversation abort leaves it and its owned
  work running. `abort(context, { background: true })` reaches it.
- Cancellation of a wait cancels only the wait, never the work.
- `abort()` returns the queued inputs that it withdrew. This result type is new in 1.11.0 and is a
  breaking change for code that typed the result as `void`.

A host that maps a user's stop button to one of these calls decides which work survives it
(inference).

## 5. Context and environment

- Reset and compaction change what the model sees. The older entries stay in storage.
- The host supplies a function that decides where each tool call runs, for example in one directory
  or one container for each conversation. The environment is a capability that the host supplies.
  It is not an isolation boundary by itself (inference).

## 6. Storage limits

The library assumes a single writing process and provides no lock between processes.

| Backend | Documented limit |
| --- | --- |
| Memory | Nothing persists |
| SQLite (Node) | WAL with `synchronous = NORMAL`. Commits survive a process crash. A power cut or a host crash can take the latest ones |
| JSONL | Without `fsync`, it covers process crashes only. With `fsync: true`, affected sidecar files and, where needed, the directory are flushed before the commit marker |
| Cloudflare Durable Object | Uses the SQLite storage of one object |

With JSONL and `fsync: true`, an ordinary publication still does not flush `main.jsonl`. The
specification (section 11.3) says that an acknowledged last commit can disappear.

A storage error ends the Session, and the library does not retry it; a backend can retry its own transient
failures inside a method. Two failed reads end only their own call: an invalid read that raises
`StorageRequestError`, and a read that its caller cancelled. After a fatal error, the host reopens the
storage, and the same `requestId` settles the doubt about an admitted submission.

## Limits and open questions

Crash recovery, concurrent use, storage conformance and behaviour under power loss were not tested
and are UNVERIFIED. Check again before an upgrade, and when the replay, ownership or storage
contracts change.
