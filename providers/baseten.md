---
last_checked: 2026-10-03
volatility: VOLATILE (Model API catalogue, limits and prices change often)
kind: inference host
sources:
  - https://docs.baseten.co/
  - https://docs.baseten.co/llms.txt
  - https://docs.baseten.co/inference/model-apis/overview.md (read 2026-12-29)
  - https://docs.baseten.co/inference/model-apis/pricing-and-limits.md (read 2026-12-29)
  - https://docs.baseten.co/inference/model-apis/reasoning.md (read 2026-12-29)
  - https://docs.baseten.co/inference/structured-outputs.md
  - https://docs.baseten.co/inference/function-calling.md (read 2026-12-29)
  - https://docs.baseten.co/inference/async.md
  - https://docs.baseten.co/observability/security.md
  - https://docs.baseten.co/deployment/regional-deployments.md (read 2026-12-29)
  - https://docs.baseten.co/inference/model-apis/deprecation.md (read 2026-12-29)
  - https://docs.baseten.co/inference/model-apis/web-search.md (read 2026-12-29)
  - https://www.baseten.co/pricing/ (read 2026-12-29)
---

# Baseten

inference host

Baseten is a platform for running models on managed GPU infrastructure. It has two sides. Model APIs are shared, hosted endpoints for a small set of curated models, billed per token. Dedicated Inference runs open-source, fine-tuned or custom models on dedicated GPUs that the customer configures, scales and releases, with Truss packaging, specialised inference engines, training, and a self-hosted option inside the customer's own cloud account. This file mainly covers the Model APIs. [home, ma]

## Models offered

**Catalogue [as-of 2026-12-29].** The Model APIs overview lists 16 language models. L [ma, refresh-dec29-16]

| Maker | Slugs |
| --- | --- |
| DeepSeek | `deepseek-ai/DeepSeek-V4-Pro-0813`, `deepseek-ai/DeepSeek-V4.1-Flash-1017`, `deepseek-ai/DeepSeek-V4.1-Flash-1214`, and a `-Fast` variant of each V4.1 Flash id |
| Z.ai | `zai-org/GLM-5.4`, `zai-org/GLM-5.3`, `zai-org/GLM-5.3-Fast`, `zai-org/GLM-5.3-Flash`, `zai-org/GLM-5.2` |
| Moonshot | `moonshotai/Kimi-K3.1-Pro`, `moonshotai/Kimi-K3` |
| Others | `reflection/Beam-1.0`, `meta-models/muse-spark-open`, `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B`, `openai/gpt-oss-120b` |

The context window is about 1M tokens, except 131k for gpt-oss-120b. Maximum output runs from 131k to 1,048k tokens; the page says that these limits can differ from the model card on Hugging Face. Thirteen of the 16 accept images: not Beam, DeepSeek V4 Pro or gpt-oss-120b. Model files in scope: [DeepSeek V4 Pro](../models/deepseek/deepseek-v4-pro.md), [DeepSeek Flash](../models/deepseek/deepseek-flash.md), [GLM 5.4](../models/zai/glm-5.4.md), [GLM 5.3](../models/zai/glm-5.3.md), [GLM 5.3 Flash](../models/zai/glm-5.3-flash.md), [Kimi K3.1 Pro](../models/moonshot/kimi-k3.1-pro.md), [Kimi K3](../models/moonshot/kimi-k3.md), [Beam](../models/other/Beam-1.0-501B-A23B.md), [Muse Spark Open](../models/meta/muse-spark-open.md) and [gpt-oss-120b](../models/openai/gpt-oss-120b.md). L [ma]

**Ended on December 23, 2026 [as-of 2026-12-29].** Baseten gave 5 PM Pacific time on that day as the end for five Model APIs. After the end date, a request to the id returns an error. All five are absent from the overview, but the public pricing page still had a price for each of them on December 29. No request was sent. L [deprec, ma, pricing, refresh-dec29-15]

| Slug that ended | Replacement that Baseten names |
| --- | --- |
| `deepseek-ai/DeepSeek-V4.1-Flash` | `deepseek-ai/DeepSeek-V4.1-Flash-1017` |
| `deepseek-ai/DeepSeek-V4.1-Flash-Fast` | `deepseek-ai/DeepSeek-V4.1-Flash-1017-Fast` |
| `deepseek-ai/DeepSeek-V4-Flash-0731` | `deepseek-ai/DeepSeek-V4.1-Flash-1017` |
| `zai-org/GLM-5.2-Fast` | `zai-org/GLM-5.3-Fast` |
| `nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B` | `nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B` |

A "Fast" variant runs the weights of its base model on capacity of its own, with its own slug, price and rate limit. If that capacity runs out, the base-model capacity serves the request at the base-model price. Dedicated Inference can run any compatible open model. L [ma]

## API surface

- **Protocols [as-of 2026-12-29].** Under `https://inference.baseten.co/v1`: Chat Completions and Responses in the OpenAI format, and Messages in the Anthropic format. The base URL for the Anthropic SDK is `https://inference.baseten.co`, without `/v1`. The overview no longer marks Messages as beta. A fourth route, System One, is for decision models, for example to sort or route inputs. L [ma]
- **Auth.** A Baseten API key, read from the `Authorization` header; with the Anthropic SDK, which sends `x-api-key` by default, the docs override the default headers. [ma]
- **SDKs.** The OpenAI SDK against the base URL; Baseten's CLI and the Truss library for dedicated deployments. [home]
- **Model ids.** `org/model` slugs, for example `deepseek-ai/DeepSeek-V4-Pro-0813` or `zai-org/GLM-5.3-Fast`; `/v1/models` lists the current set. [ma]
- **Inference engines (dedicated).** Engine-Builder-LLM (compiles dense models with TensorRT-LLM), BIS-LLM (large mixture-of-experts models with distributed inference) and BEI (embeddings, reranking and classification); vLLM and SGLang also run, and models are packaged with Truss. [home, struct, index]

## Feature parity

- **Reasoning and effort [as-of 2026-12-29].** Most models reason by default; GLM 5.2 and Nemotron 3.5 Super VL do not. `reasoning_effort` sets the depth, and Baseten maps a value that a model does not have to a near one. L [reason, refresh-dec29-17]

  | Models | Values with their own depth | Default | What `none` does |
  | --- | --- | --- | --- |
  | DeepSeek V4 Pro 0813 | `low`, `high`, `max` | `low` | reasoning off |
  | DeepSeek V4.1 Flash, all four ids | `low`, `high`, `max` | `high` | reasoning off |
  | GLM 5.4, 5.3, 5.3 Fast, 5.3 Flash | `low`, `high`, `max` | `high` | runs at `low` |
  | GLM 5.2 | `high`, `max` | `none` | reasoning off |
  | Kimi K3 | `low`, `high`, `max` | `max` | reasoning off |
  | Kimi K3.1 Pro | `low`, `medium`, `high`, `max` | `max` | reasoning off |
  | Muse Spark Open | `low`, `medium`, `high`, `xhigh` | `xhigh` | runs at `low` |
  | Nemotron 3.5 Super VL | `high` | `none` | reasoning off |
  | Beam | `minimal` to `max` | `max` | reasoning stays on |
  | gpt-oss-120b | `minimal` to `max` | `medium` | can still reason |

  Reasoning arrives in `reasoning_content` and the answer in `content`; reasoning tokens count in `completion_tokens`. `max_tokens` caps the whole completion. The V4.1 Flash ids and Muse Spark Open also have a default reasoning budget of 75 percent of the maximum output of the request, at every effort; `reasoning.max_tokens` changes it. Other models can accept that field and ignore it. Beam needs the earlier `reasoning_content` in a conversation with several turns, or it returns a 400; `chat_template_kwargs: {"allow_missing_thinking": true}` turns that check off. L [reason]
- **Tools.** All Model API models support tool calling. `tool_choice` takes `auto` (default), `required`, `none` or a named function. [as-of 2026-12-29] `allowed_tools` limits the model to some of the tools and keeps the prompt cache; the feature table shows which models support it. The page says to check a model's support before you ask for parallel calls. On the models that support it, server-side web search runs inside the same request, when the request has the header `x-baseten-server-tools: true` and a `baseten__*` tool. It uses third-party search providers, which can process the data anywhere in the world, and two of them (Linkup and Keenable) do not support protected health information. L [fc, ma, web]
- **Structured output.** `response_format` with a JSON schema (the docs show Pydantic with `beta.chat.completions.parse`) on every Model API model, and JSON mode. On dedicated engines it is unavailable with Lookahead speculative decoding (Engine-Builder-LLM) and in some BIS-LLM configurations, such as with the overlap scheduler. The docs advise two to three levels of nesting, basic types, temperature 0.1 to 0.3, and the schema with few-shot examples in the prompt. [ma, struct]
- **Prompt caching.** Prompt tokens served from the KV cache when a request reuses a prefix are billed at a discount, automatically and with no flag. An `x-session-affinity` header routes a conversation to one replica for better hit rates; the page says Claude Code, Codex and OpenCode send session ids that Baseten recognises. [price]
- **Batch.** Async inference queues requests for dedicated deployments, with webhooks, priorities 0 to 2 (0 first, and the default), retries, and a queue time that defaults to 10 minutes and can extend to 72 hours; it is not available on Model APIs, has no stated discount, and does not store outputs, so a webhook that fails after all retries loses the result. No batch API for Model APIs was found. [async]
- **Long context and streaming.** Per model, as above; sampling parameters (temperature, top_p, top_k, stop) depend on the model. [ma]

## Pricing

Model APIs are billed per million input and output tokens, by model, with a discount for cached prompt tokens; Fast variants have their own prices. Dedicated deployments are billed for the GPU resources they use (the public pricing page gives a rate per minute for each GPU [as-of 2026-12-29] [pricing]). A monthly workspace budget can send alerts or, if enforced, reject Model API requests once reached. Usage is available by key, user and model, and cost also by service tier, through the CLI, REST API and Prometheus metrics; usage data is kept for 92 days. [price]

## Limits and data

- **Rate limits.** Model APIs: an unverified Basic account gets 15 requests and 100,000 tokens a minute, a verified Basic account 120 and 500,000, Pro 120 and 1,000,000; Enterprise is custom. Limits replenish continuously. [as-of 2026-12-29] A token limit has one of two forms. A combined limit counts all input and output, cached or not. A split limit has one part for output and one for input that is not cached, and cached input is free of it. The account and model decide which one applies. `x-ratelimit-*` headers show limits and remaining capacity; a 429 means over limit (retry with backoff) and a 529 means no serving capacity, even within limits. Increases are requested on the website. For async on dedicated deployments the organisation cap is 12,000 requests a minute on the predict endpoint. [price, async]
- **Retention.** [as-of 2026-12-29] Model APIs run under a zero-data-retention policy: Baseten writes no prompt or output to persistent storage after it serves the request. The KV cache stays in the memory of the replica, and the request logs hold metadata only. L [ma, refresh-dec29-18] Async inference keeps inputs until processing completes and does not store outputs. Existing users can keep data in Baseten's Postgres tables and can remove it when they want. [sec]
- **Compliance and isolation.** SOC 2 Type II and HIPAA; GPUs never shared across users; a Kubernetes namespace per customer; annual third-party penetration tests; self-hosted deployment in the customer's VPC with Baseten running the control plane. A compliance policy, set by Baseten, fixes allowed frameworks and regions, and a deployment cannot go outside it. [sec]
- **Regions.** `us` and `eu` for GPU model deployments of verified organisations (CLI, REST API or dashboard), each served from a regional endpoint; not for shared CPU instances, chains or training jobs. Capacity is not reserved, so a deployment fails if it cannot be scheduled there, and a region cannot be changed in place. Without a region or policy, placement is global. [as-of 2026-12-29] All Model APIs share an endpoint, and Baseten can change the regions that serve it. To keep them in given regions, a customer must ask support for a Model APIs compliance policy. L [ma, region, refresh-dec29-18]
- **Training.** Not stated in the pages read. [sec]

## Notes for agents and harnesses

- **`none` does not always stop reasoning [as-of 2026-12-29].** Beam, Muse Spark Open, gpt-oss-120b and the GLM 5.3 and 5.4 models still reason. GLM 5.3 Fast accepted no `none` on October 3; it now runs at `low`. L [reason]
- **Watch the deprecations page [as-of 2026-12-29].** Baseten announces an end date 30 days ahead. After that date the id returns an error. L [deprec]
- **`max_tokens` includes reasoning.** The page says to set it above the reasoning budget so that room is left for the answer. [reason]
- **Async results are not stored.** Outputs reach the caller only through the webhook or a status call, so a webhook failure after retries loses them. [async]
- **Model APIs and dedicated deployments differ in control.** Model APIs serve a fixed catalogue; fine-tuned weights, self-service region choice and isolation come with dedicated deployments. [home, region]

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| home | https://docs.baseten.co/ | L | 2026-10-03 |
| index | https://docs.baseten.co/llms.txt | L | 2026-10-03 |
| ma | https://docs.baseten.co/inference/model-apis/overview.md | L | 2026-12-29 |
| price | https://docs.baseten.co/inference/model-apis/pricing-and-limits.md | L | 2026-12-29 |
| reason | https://docs.baseten.co/inference/model-apis/reasoning.md | L | 2026-12-29 |
| struct | https://docs.baseten.co/inference/structured-outputs.md | L | 2026-10-03 |
| fc | https://docs.baseten.co/inference/function-calling.md | L | 2026-12-29 |
| async | https://docs.baseten.co/inference/async.md | L | 2026-10-03 |
| sec | https://docs.baseten.co/observability/security.md | L | 2026-10-03 |
| region | https://docs.baseten.co/deployment/regional-deployments.md | L | 2026-12-29 |
| deprec | https://docs.baseten.co/inference/model-apis/deprecation.md | L | 2026-12-29 |
| pricing | https://www.baseten.co/pricing/ | L | 2026-12-29 |
| web | https://docs.baseten.co/inference/model-apis/web-search.md | L | 2026-12-29 |
