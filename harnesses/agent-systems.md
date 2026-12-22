---
last_checked: 2026-12-22
volatility: VOLATILE (framework projects are archived, renamed and replaced; recovery contracts change)
sources:
  - https://raw.githubusercontent.com/microsoft/autogen/main/README.md (read 2026-12-22)
  - https://learn.microsoft.com/en-us/agent-framework/overview/ (read 2026-12-22)
  - https://docs.langchain.com/oss/python/langgraph/functional-api (read 2026-12-22)
  - https://adk.dev/runtime/resume/ (read 2026-12-22)
  - https://openai.github.io/openai-agents-python/running_agents/ (read 2026-12-22)
  - https://mastra.ai/docs/workflows/suspend-and-resume (read 2026-12-22)
  - https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/ (read 2026-12-22)
  - https://docs.temporal.io/activities (read 2026-12-22)
  - https://docs.restate.dev/develop/ts/durable-steps (read 2026-12-22)
  - https://docs.dbos.dev/python/tutorials/step-tutorial (read 2026-12-22)
  - https://raw.githubusercontent.com/gastownhall/gastown/main/README.md (read 2026-12-22)
  - https://raw.githubusercontent.com/code-yeongyu/oh-my-openagent/dev/README.md (read 2026-12-22)
  - https://raw.githubusercontent.com/ruvnet/ruflo/main/README.md (read 2026-12-22)
  - https://raw.githubusercontent.com/letta-ai/letta/main/README.md (read 2026-12-22)
  - https://raw.githubusercontent.com/omnigent-ai/omnigent/main/README.md (read 2026-12-22)
---

# Agent frameworks and orchestrators: recovery boundaries and successors

This page answers two questions about systems that sit around a model loop. What does a restart
repeat? Which project is current? It covers application frameworks, durable execution engines and
tools that coordinate existing coding harnesses. [OpenRig](openrig.md) and
[Pi Durable](pi-durable.md) have their own pages. The wider comparison of harness capabilities is in
[cross-harness.md](cross-harness.md), and the rule for external effects is in
[agent-workspace.md](../practices/agent-workspace.md).

Source claims are lab guidance (L): maker documentation and READMEs, read 2026-12-22 at the URLs
given. Nothing was installed or run.

## 1. What a resume repeats

| System | Documented recovery | What the application still owns |
| --- | --- | --- |
| LangGraph | A resume reuses the results of finished tasks. An unfinished task can execute a second time ([functional API](https://docs.langchain.com/oss/python/langgraph/functional-api)) | Idempotency keys or a check before each write; the documentation says the same |
| Google ADK | Resume is configured with `ResumabilityConfig`. Custom agents do not support it by default. On resume, a tool runs at least once and may run again ([resume](https://adk.dev/runtime/resume/)) | Resume code for custom agents; a duplicate check in tools with effects |
| Mastra | `suspend()` saves a snapshot in the configured storage, and `resume()` restarts from the suspended step with `resumeData` ([suspend and resume](https://mastra.ai/docs/workflows/suspend-and-resume)) | Code before the suspension point in that step must be safe to repeat (inference) |
| Temporal | A failed Activity attempt is retried by its retry policy; the documentation recommends idempotent Activities ([activities](https://docs.temporal.io/activities)) | Duplicate prevention at the remote service |
| Restate | `ctx.run` stores the result of a non-deterministic step in an execution log; a failure in it is retried unless the retry policy ends it or the step throws a `TerminalError` ([durable steps](https://docs.restate.dev/develop/ts/durable-steps)) | A repeat before the result is stored (inference) |
| DBOS | Steps are checkpointed inside a workflow; automatic retries are optional and off by default ([steps](https://docs.dbos.dev/python/tutorials/step-tutorial)) | A duplicate rule for external operations (inference) |

The OpenAI Agents SDK and Pydantic AI point to external engines for durable runs. The OpenAI guide
lists integrations for runs that span long waits, retries or process restarts
([running agents](https://openai.github.io/openai-agents-python/running_agents/)). Pydantic AI
documents Temporal, DBOS, Prefect, Restate and AWS Lambda among its engines
([durable execution](https://pydantic.dev/docs/ai/capabilities/durable_execution/overview/)). A
saved chat history is therefore not a durable run (inference).

## 2. Archived, renamed and succeeded projects

An example or a rule written for the old name can be wrong for the current one.

| Old or familiar name | State on 2026-12-22 |
| --- | --- |
| AutoGen | Archived; Microsoft no longer maintains it and sends new users to Microsoft Agent Framework ([README](https://raw.githubusercontent.com/microsoft/autogen/main/README.md)) |
| Semantic Kernel and AutoGen | Agent Framework is documented as their direct successor, with graph workflows added ([overview](https://learn.microsoft.com/en-us/agent-framework/overview/)) |
| Gas Town | The README recommends running it inside Gas City, and names Gas City as where development and releases happen first ([README](https://raw.githubusercontent.com/gastownhall/gastown/main/README.md)) |
| Oh My OpenCode | The repository address leads to Oh My OpenAgent. Its `omo` program now runs on Senpi, the project's fork of Pi; an OpenCode edition is the earlier form ([README](https://raw.githubusercontent.com/code-yeongyu/oh-my-openagent/dev/README.md)) |
| Claude Flow | The repository address leads to Ruflo ([README](https://raw.githubusercontent.com/ruvnet/ruflo/main/README.md)) |
| Letta server repository | Current code is in `letta-ai/letta-code`: harness, terminal UI, App Server and channels ([README](https://raw.githubusercontent.com/letta-ai/letta/main/README.md)) |

## 3. Systems around existing harnesses

- **Gas Town** keeps work state in git-backed storage and uses worktrees. A Mayor coordinates,
  workers are called Polecats, a Witness detects stuck agents, and a Refinery runs verification
  gates before it merges ([README](https://raw.githubusercontent.com/gastownhall/gastown/main/README.md)).
  A gate proves only what it checks (inference).
- **Omnigent** (alpha) is a common layer over many harnesses with policies and sandboxes. On Linux
  it uses Bubblewrap and on macOS Seatbelt; native Windows runs in a degraded mode without that
  filesystem and network sandbox
  ([README](https://raw.githubusercontent.com/omnigent-ai/omnigent/main/README.md)). Do not assume
  equal isolation on every platform (inference).
- **Ruflo** installs either as Claude Code plugins or as a full setup with hooks, a daemon and an
  MCP server. The README shows that the two give different things
  ([README](https://raw.githubusercontent.com/ruvnet/ruflo/main/README.md)). An MCP connection alone
  does not put hooks in place (inference).

## Limits and open questions

Framework APIs, state formats and release behaviour are not covered. Recovery after an effect that
happens before its receipt is stored was not tested and is UNVERIFIED for every system here. Check
again after an archive notice, a rename or a change to a resume contract.
