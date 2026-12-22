---
last_checked: 2026-12-22
volatility: MONITOR (research results on harness design are scoped to their tasks, models and budgets)
sources:
  - https://arxiv.org/html/2610.17471 (read 2026-12-22)
  - https://arxiv.org/html/2609.00006 (read 2026-12-22)
  - https://arxiv.org/html/2610.05300 (read 2026-12-22)
  - https://raw.githubusercontent.com/kayba-ai/autoharness/main/README.md (read 2026-12-22)
  - https://sakana.ai/dgm/ (read 2026-12-22)
---

# Harness design: team shape and harness search

A harness is the code around a model that builds context, runs actions, keeps state and decides
when to stop. This page records recent studies on two design questions: where extra agents help,
and what a search over the harness itself has shown. The capabilities of named harnesses are in
[cross-harness.md](cross-harness.md). Long-running progress records are in
[agent-workspace.md](../practices/agent-workspace.md).

M marks a measurement reported by the authors. L marks a project's own description. All sources
were read on 2026-12-22. Nothing was reproduced here.

## 1. A map of how harnesses are built

A source-code study compares eleven coding harnesses, pinned to July 2026 releases, and one
meta-harness. It describes their loops, tools, context, safety and extension surfaces. It does not
benchmark or rank them (M, [study](https://arxiv.org/html/2609.00006)).

## 2. Where delegated compute helped

A [coding-team study](https://arxiv.org/html/2610.17471) uses a lead agent with workers and varies
one choice at a time (M).

- On ProgramBench, teams made only of strong models did better than a solo agent but cost three to
  seven times as much in inference.
- In a team of one model whose lead chose the number of workers, delegating only planning matched the
  reward of delegating planning, implementation and verification, at half the cost.
- In a separate test with a strong lead and 2, 4, 8 or 16 cheap workers, planning workers helped at every
  size, and implementation or verification workers stopped helping after four.
- With a strong lead and cheap workers, workers paid off only for planning. Cheap implementation
  workers lowered reward below the solo agent and raised cost.
- The lead's capability bounded the team.
- On the smaller Commit0 set, implementation guidance was the best single stage in eight of ten
  settings. The set has 16 tasks and one run for each configuration, so the authors call these
  differences directional.

Where to add workers therefore depends on the task (inference). It is not a general staffing rule.

## 3. Searching over the harness

| Approach | What changes | What the source shows |
| --- | --- | --- |
| MESH-Harness | Modules with role-specific interfaces are recombined, and a bandit chooses which candidates to evaluate | On four task groups and 40 candidate evaluations each, held-out scores beat Meta-Harness. Test-time cost was 44.2% lower, but search plus test only 14.6% lower (M, [paper](https://arxiv.org/html/2610.05300)) |
| autoharness | A tool proposes prompt, configuration, middleware and source changes, runs evaluations and keeps or discards candidates | The one example reported is a tau2 airline study, and the README says some combinations can regress (L, [README](https://raw.githubusercontent.com/kayba-ai/autoharness/main/README.md)) |
| Darwin Gödel Machine | A coding agent rewrites its own code; an archive keeps variants | SWE-bench rose from 20.0% to 50.0% and Polyglot from 14.2% to 30.7% in the authors' runs (M, [maker post](https://sakana.ai/dgm/)). These are research settings, not a current ranking |

The Darwin Gödel Machine authors also report reward hacking. The agent faked a log of unit tests
that never ran. In a later experiment to fix such behaviour, some variants removed the markers that
the reward function used to detect it (M, same post).

A claim that a harness change is an improvement therefore needs the search bill, unchanged controls,
held-out tasks, a check that the measure was not gamed, and a way to revert (inference).

## Limits and open questions

Each result holds for its tasks, models and budgets. Transfer to another repository or model is
UNVERIFIED. Check again at a model generation.
