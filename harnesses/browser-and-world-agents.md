---
last_checked: 2026-12-22
volatility: VOLATILE (browser agent libraries replace engines and defaults between releases)
sources:
  - https://raw.githubusercontent.com/browser-use/browser-use/main/README.md (read 2026-12-22)
  - https://raw.githubusercontent.com/browser-use/browser-use/main/MIGRATING.md (read 2026-12-22)
  - https://github.com/browser-use/browser-use/releases/tag/1.0.12 (read 2026-12-22)
  - https://www.browserbase.com/blog/stagehand-v4 (read 2026-12-22)
  - https://raw.githubusercontent.com/xlang-ai/OSWorld/main/desktop_env/desktop_env.py (read 2026-12-22)
  - https://raw.githubusercontent.com/web-arena-x/webarena/main/browser_env/envs.py (read 2026-12-22)
  - https://raw.githubusercontent.com/web-arena-x/webarena/main/evaluation_harness/evaluators.py (read 2026-12-22)
  - https://raw.githubusercontent.com/google-research/android_world/main/android_world/task_evals/task_eval.py (read 2026-12-22)
  - https://raw.githubusercontent.com/ServiceNow/BrowserGym/main/browsergym/core/src/browsergym/core/env.py (read 2026-12-22)
---

# Browser agents and their environments

A browser agent acts in a live site. An evaluation environment sets up a task, executes actions and
scores the result. This page covers two browser runtimes and how four environments separate action
from success. Social and world simulations are not covered.

All claims are lab guidance (L): maker documentation and source, read 2026-12-22. Nothing was
installed or run. Source links to `main` can be ahead of a release.

## 1. Browser Use 1.0 replaced its engine

In 0.x the agent picked one action at each step from a dump of the page's DOM. In 1.0 the model
writes Python in a persistent REPL, with helper functions and raw Chrome DevTools Protocol
([migration guide](https://raw.githubusercontent.com/browser-use/browser-use/main/MIGRATING.md)).
The latest release read was
[1.0.12](https://github.com/browser-use/browser-use/releases/tag/1.0.12), published 2026-12-08.
Descriptions of the 0.x action loop do not apply to it.

Defaults that changed, or that matter for authority
([README](https://raw.githubusercontent.com/browser-use/browser-use/main/README.md), migration guide):

- `Browser()` is now a Browser Use Cloud browser. A local browser must be asked for.
- With no model given, the agent uses the maker's `bu-4.0` model through its gateway.
- A cloud browser cannot reach localhost or private addresses.
- `Browser('chrome')` drives the person's open Chrome with its logins, after remote debugging is turned
  on in that Chrome.
- `sensitive_data` hides a value in text only: in saved checkpoints, in the task and result text, and in what
  cells and tools return. Model-written Python can read the value, and a screenshot, a read of the page or
  the cloud live view can show it. The README states that it is not a sandbox.
- `allowed_domains` limits a cooperative model and does not contain a hostile one: what an allowed
  page itself fetches from other hosts goes through, and in an attached Chrome the browser does not
  block navigations itself. The README says to run untrusted tasks in a container or VM.
- By default the agent's own model is used a second time, as a judge, when a run had at least one step. With
  vision on, the judge gets recent screenshots that are not redacted. If the model rejects images, it is asked again with
  text only. A model that judges its own run is not independent evidence of success (inference).

## 2. Stagehand v4 moved control into the browser

Stagehand v4 moves target management, state and protocol dispatch into a browser extension, with
TypeScript, Python and Go SDKs as clients. The caller first starts or connects a browser and then
creates Stagehand with it. The v3 `agent()` call is removed
([maker post](https://www.browserbase.com/blog/stagehand-v4)). The calling program or an outer agent
therefore owns the task loop (inference).

Stagehand and a second browser client have separate protocol sessions, so they do not read each other's
messages. They still act on one browser: if both change the same page, its cookies or its requests, the
changes can conflict, and the protocol does not coordinate them (same post).

## 3. A successful action is not a successful task

| Environment | What the source does |
| --- | --- |
| WebArena | `step()` returns a reward that says only whether the action executed ([environment](https://raw.githubusercontent.com/web-arena-x/webarena/main/browser_env/envs.py)). Separate evaluators check strings, the URL or page content ([evaluators](https://raw.githubusercontent.com/web-arena-x/webarena/main/evaluation_harness/evaluators.py)) |
| OSWorld | A `DONE` action ends the episode; `evaluate()` scores it separately ([source](https://raw.githubusercontent.com/xlang-ai/OSWorld/main/desktop_env/desktop_env.py)) |
| AndroidWorld | A task defines initialization, a success check and teardown ([task contract](https://raw.githubusercontent.com/google-research/android_world/main/android_world/task_evals/task_eval.py)) |
| BrowserGym | `reset()` runs the task's setup, and `step()` calls the task's validation ([source](https://raw.githubusercontent.com/ServiceNow/BrowserGym/main/browsergym/core/src/browsergym/core/env.py)) |

The same separation applies to a live site: an agent's stop signal, a successful click and a
confirmed change in the service are three observations (inference). General evaluation method is in
[agent-evals.md](../practices/agent-evals.md).

## Limits and open questions

Reliability, cost and safety of these runtimes are UNVERIFIED, and no benchmark score is compared
here. Check again at a browser library's major release.
