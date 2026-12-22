---
last_checked: 2026-12-22
volatility: VOLATILE (prices, service tiers, supported models and measurement methods change; the definitions are stable)
sources:
  - https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence
  - https://platform.claude.com/docs/en/build-with-claude/batch-processing
  - https://platform.claude.com/docs/en/build-with-claude/fast-mode
  - https://developers.openai.com/api/docs/guides/fast-mode
  - https://developers.openai.com/api/docs/guides/ultrafast-mode
  - https://ai.google.dev/gemini-api/docs/optimization
  - https://ai.google.dev/gemini-api/docs/priority-inference
  - https://ai.google.dev/gemini-api/docs/flex-inference
  - https://console.groq.com/docs/service-tiers
  - https://artificialanalysis.ai/methodology
  - https://artificialanalysis.ai/methodology/performance-benchmarking
  - https://artificialanalysis.ai/methodology/agentperf
  - https://arxiv.org/abs/2406.18665v4
  - https://arxiv.org/abs/2305.05176v1
  - https://arxiv.org/abs/2211.17192v2
  - https://docs.vllm.ai/en/latest/features/quantization/
---

# Cost and speed optimization

What a task costs and how long it takes, as distinct from a token price and a tokens-per-second
figure: the quantities, the levers with their evidence, the clocks, and the service tiers.
Caching detail is in [prompt-caching.md](prompt-caching.md), the cost of always-loaded text in
[skill-economics.md](skill-economics.md), and rates in the [provider files](../providers/README.md).

All sources were read on 2026-12-22 [as-of 2026-12-22]. **M** means measured evidence; **L** means
lab or vendor documentation. **Inference** marks this reference's analysis. No model run or
benchmark was made here; transfer to another workload is UNVERIFIED.

## 1. What the bill measures

| Quantity | Definition | What it can establish |
| --- | --- | --- |
| Token price | USD per million tokens, by input, output and cache | A rate for one route and tier |
| Cost per attempted task | Run cost over tasks attempted | Spend on the measured workload, failures included |
| Cost per accepted outcome | All costs of the policy over outcomes that pass the acceptance checks | Unit economics of that policy |

The last numerator can include model calls, failed attempts, retries, routers, judges, tools,
sandboxes, people and rework. A rubric or index score is not a count of accepted outcomes, so
dividing cost by it does not give this quantity. `mean attempt cost / success probability` holds
only when both refer to the same population and policy (inference). Anthropic's guide likewise
says to compare models by cost per completed task, because failed attempts are paid for (L,
[cost guide](https://platform.claude.com/docs/en/about-claude/models/optimizing-for-cost-and-intelligence)).

## 2. Effort, and re-running failures

The same guide reports Claude Opus 5.5 on a 478-problem subset of SWE-bench Pro, run 2026-09-19 to
20, with two runs pooled except at `xhigh`. These are maker measurements on the maker's harness,
not comparable with the public leaderboard (M):

| Effort | Tasks solved | USD per task |
| --- | --- | --- |
| `low` | 87.4% | 0.11 |
| `medium` | 92.8% | 0.21 |
| `high` | 95.3% | 0.29 |
| `xhigh` (one run) | 96.7% | 0.74 |

From the same runs it computes, task by task, a policy that runs `low` and re-runs only failures at
`high`: about 97% solved for about $0.17 a task, failed cheap attempts counted, against 95.3% and
$0.29 for everything at `high`. Two conditions apply. The benchmark's own tests decided which
tasks to run again, and a task that fails first takes the time of both runs. A weaker check in
production would accept some wrong results, and those tasks would never reach the second run (L).

## 3. Levers

| Lever | Mechanism and source | What still needs measurement |
| --- | --- | --- |
| Prompt caching | A stable prefix is billed at the cache-read rate; Anthropic reports it as usually the largest lever (L, cost guide) | Reads, writes, expiry and misses on the real route |
| Effort | Extra effort gives different returns by task and model (M, cost guide) | Acceptance, cost and latency on the target workload |
| Batch | Asynchronous processing at half price, most batches within an hour (L, [Anthropic batch](https://platform.claude.com/docs/en/build-with-claude/batch-processing)) | Deadline, failed items, final cost |
| Routing | A router trained on preference data sends requests to a stronger or weaker model (M, [RouteLLM v4](https://arxiv.org/abs/2406.18665v4)) | Router overhead, wrong cheap routes, drift |
| Cascade | A cascade that learns which models to combine for which queries (M, [FrugalGPT](https://arxiv.org/abs/2305.05176v1), 2023) | Failed first attempts, verifier errors, delay |
| Speculative decoding | A smaller model drafts and the target model verifies, without changing the output distribution (M, [Leviathan and others](https://arxiv.org/abs/2211.17192v2)) | Serving cost on your hardware; an API user may not control it |
| Quantization | Lower precision shrinks the memory footprint (L, [vLLM](https://docs.vllm.ai/en/latest/features/quantization/)) | Task accuracy, supported kernels, speed |

The levers are not additive savings, and the routing and cascade papers measured older models.
For a cascade with first-stage cost `c1`, escalation share `r` and second-stage cost `c2`, mean
cost is `c1 + r*c2` plus routing and checking; the accepted count has to be measured for the whole
policy. A hard output cap can discard billed turns, which Anthropic's guide reports for
`max_tokens` (inference; L for the cap).

## 4. Which clock

| Quantity | What it describes | Main limit |
| --- | --- | --- |
| Time to first token | Request to first token, which can be a reasoning token | Says little about the answer |
| Time to first answer token | Request to first answer token, thinking included | Depends on effort and prompt |
| Output speed | Tokens per second | Sources differ on whether the initial wait is included |
| End-to-end response time | Request to last token | One response, not a task |
| Task wall time | Start to a result that passes its checks | Includes tools, retries and review |
| Server throughput | Work across concurrent requests | Not one user's speed |

[Artificial Analysis](https://artificialanalysis.ai/methodology/performance-benchmarking) (method
3.0.0, 2026-11-03) measures 1k, 10k and 100k-token requests and multi-turn agentic sessions under
concurrent load from Google Cloud `us-central1`, and averages run medians over five days. Its
output speed covers the full request, first-token wait included, but not the time tools run between
the requests of a session. A single request that fails at the endpoint counts as zero speed; a session
that fails or does not finish counts only the requests the endpoint answered. Token counts are the
provider's (M method). Its
[time and cost per index task](https://artificialanalysis.ai/methodology) are estimates from token
counts, speed and list prices, not timed or billed runs (M). Figures taken under its earlier
method are not comparable (inference).

For self-hosted capacity,
[AA-AgentPerf](https://artificialanalysis.ai/methodology/agentperf) measures per-request output
speed after the first token against total server throughput under concurrent coding-agent
trajectories (M method). The two definitions of output speed differ, so compare only within one
method (inference).

## 5. Service tiers (VOLATILE)

| Tier | What the vendor says (L) | What it does not establish |
| --- | --- | --- |
| [OpenAI Fast](https://developers.openai.com/api/docs/guides/fast-mode) (`service_tier: "fast"`) | Premium per token; speed gains vary by model and length; a fast traffic ramp can downgrade to `default` at standard rates | A fixed multiplier |
| [OpenAI Ultrafast](https://developers.openai.com/api/docs/guides/ultrafast-mode) | GPT-6.2 Astra and Sol, GPT-6 Astra and GPT-6.1 Sol; separate rate limits; WebSockets strongly recommended | An absolute speed or task time |
| [Claude fast mode](https://platform.claude.com/docs/en/build-with-claude/fast-mode) (`speed: "fast"`) | Same model, up to 2.5 times output tokens per second, not time to first token; separate limit; supported models listed there | A faster whole task |
| [Gemini Priority](https://ai.google.dev/gemini-api/docs/priority-inference) (preview) | 75% to 100% over standard; over its limits it downgrades to standard | A latency figure |
| [Gemini Flex](https://ai.google.dev/gemini-api/docs/flex-inference) (preview) | Half price, best effort, can be preempted; 1 to 15 minute target | Deadline or availability |
| [Groq](https://console.groq.com/docs/service-tiers) | `performance` (enterprise), `on_demand`, `flex` (best effort), `auto` | Measured speed per tier |

Where a response can be downgraded, record the requested tier and the returned one (inference).
An [optimization overview](https://ai.google.dev/gemini-api/docs/optimization) compares Gemini's
modes. Faster generation shortens a task only as far as generation is on its critical path
(inference).

## 6. A bounded comparison

Fix model, effort, route, tier, harness, tools, prompt, task set, grader and cache state. Change
one thing. Report attempted and accepted counts, cost parts, wall time, repeat variation and
failure reasons. Confirm a winner on tasks not used to choose it
([research-gaps.md](research-gaps.md) §2), and recheck when a model, price or route changes
(inference). For an interactive use, one decision rule is a quality floor and a latency limit,
then the lowest cost among routes that pass both (inference).
