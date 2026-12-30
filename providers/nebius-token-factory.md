---
last_checked: 2026-12-30
volatility: VOLATILE (catalogue, prices, limits and feature support change often)
kind: inference host
sources:
  - https://nebius.com/newsroom/nebius-launches-nebius-token-factory-to-deliver-production-ai-inference-at-scale
  - https://docs.tokenfactory.nebius.com/
  - https://docs.tokenfactory.nebius.com/llms.txt
  - https://docs.tokenfactory.nebius.com/switch.md
  - https://docs.tokenfactory.nebius.com/ai-models-inference/overview.md
  - https://docs.tokenfactory.nebius.com/ai-models-inference/rate-limits.md
  - https://docs.tokenfactory.nebius.com/ai-models-inference/json.md
  - https://docs.tokenfactory.nebius.com/ai-models-inference/function-calling.md
  - https://docs.tokenfactory.nebius.com/ai-models-inference/text-watermarking.md
  - https://docs.tokenfactory.nebius.com/ai-models-inference/dedicated-endpoints/overview.md
  - https://docs.tokenfactory.nebius.com/ai-models-inference/dedicated-endpoints/billing-policy.md
  - https://docs.tokenfactory.nebius.com/cached-tokens.md
  - https://docs.tokenfactory.nebius.com/other-capabilities/billing-new.md
  - https://docs.tokenfactory.nebius.com/api-reference/examples/list-of-models.md
  - https://docs.tokenfactory.nebius.com/api-reference/inference/create-chat-completion.md
  - https://docs.tokenfactory.nebius.com/legal/legal-quick-guide.md
  - https://docs.tokenfactory.nebius.com/public-serverless.md
  - https://docs.tokenfactory.nebius.com/june-2026-deprecation-notice.md
  - https://docs.tokenfactory.nebius.com/august-2026-deprecation-notice.md
  - https://docs.tokenfactory.nebius.com/november-2026-deprecation-notice.md
  - https://docs.tokenfactory.nebius.com/model-deprecations-december-2026.md
---

# Nebius Token Factory

inference host

Nebius Token Factory is the hosted inference service of Nebius, a cloud company, for open-weight models. Until November 2025 its name was Nebius AI Studio. It has a pay-per-token API on shared Serverless endpoints, Dedicated Endpoints in a region that the customer selects, fine-tuning, a data lab and sandboxes. [launch, docs, index]

## Models offered

- **Catalogue.** The launch post of November 2025 says that there are more than 60 open models. The current list was not read: the price page and the catalogue returned HTTP 403, and `GET /v1/models` needs an API key. Current availability is thus UNVERIFIED. [launch]
- **Removals.** Nebius removes Serverless models in groups and does not send requests for an old id to a new model. The last two dates were November 9 (nine models) and December 21 (seven models). Dedicated Endpoints did not change. [nov, dec] L [refresh-dec30-16]

  | Removed | Replacement that Nebius recommends | Date |
  | --- | --- | --- |
  | GLM-5.1 | GLM-5.3 | 2026-11-09 |
  | DeepSeek-V4-Pro | DeepSeek-V4-Pro-0813 | 2026-11-09 |
  | DeepSeek-V4-Flash-0731, DeepSeek-V4.1-Flash | DeepSeek-V4.1-Flash-1017 | 2026-11-09 |
  | Qwen3.5-397B-A17B | Qwen3.8-27B | 2026-11-09 |
  | Qwen3-235B-A22B-Instruct-2507 | Qwen3-30B-A3B-Instruct-2507 | 2026-11-09 |
  | Kimi-K2.6, Kimi-K2.7-Code | Kimi-K3 | 2026-11-09 |
  | MiniCPM-V-4_5 | Nemotron-3.5-Super-VL | 2026-11-09 |
  | GLM-5.2 | GLM-5.4 | 2026-12-21 |
  | gemma-3-27b-it, Hermes-4-405B | GLM-5.3-Flash | 2026-12-21 |
  | MiniMax-M3, Nemotron-3-Super, Nemotron-3-Ultra | Nemotron-3.5-Super-VL | 2026-12-21 |
  | Nemotron-3-Nano-30B-A3B | Nemotron-3_5-Lightning | 2026-12-21 |

- **Files in this library** for the replacements: [DeepSeek Flash](../models/deepseek/deepseek-flash.md), [DeepSeek V4 Pro](../models/deepseek/deepseek-v4-pro.md), [GLM 5.3](../models/zai/glm-5.3.md), [GLM 5.3 Flash](../models/zai/glm-5.3-flash.md), [GLM 5.4](../models/zai/glm-5.4.md), [Kimi K3](../models/moonshot/kimi-k3.md) and [Qwen3.8 27B](../models/alibaba/qwen3.8-27b.md). [nov, dec]
- **Flavors.** A model can have a base flavor and a fast one with the suffix `-fast`. Nebius says that both give the same outputs, at different prices and speeds. It also says that its optimizations keep about 99 percent of the quality of the original model. This is a vendor figure. [ovw]
- **Custom weights** run on Dedicated Endpoints only, for eligible models. [ded]

## API surface

- **Protocol.** The API is OpenAI-compatible at `https://api.tokenfactory.nebius.com/v1/`. The reference has chat completions, completions, a Responses endpoint, embeddings and reranking. The documentation index lists no Anthropic-compatible endpoint. [switch, index]
- **Regional addresses.** `https://api.tokenfactory.<region>.nebius.com/v1/` sends a request straight to the region that the endpoint shows. The region of a Serverless endpoint can change with no notice, and the old address can then stop. [serverless]
- **Auth.** Send an API key as a bearer token, `NEBIUS_API_KEY` in the examples. [switch, models]
- **Model ids.** Ids have the form `org/model-name`. `GET /v1/models?verbose=true` gives the context length, quantization, price and rate limits of each model. [models]

## Feature parity

- **Reasoning and effort.** The chat-completions schema accepts `reasoning_effort` with `none`, `minimal`, `low`, `medium`, `high`, `xhigh` and `max`. The response schema has `reasoning_content` and `reasoning`. No page says which values each model supports, so support per model is UNVERIFIED. [schema] L [refresh-dec30-20]
- **Tools.** The schema accepts `tool_choice` values `none`, `auto`, `required` and a named function. The guide describes only `auto` and a named function. The client runs the tools. [schema, fc]
- **Structured output.** `response_format` takes `json_schema` or `json_object`. The guide advises you to put the schema in the prompt also, and to test several models. The tag `JSON mode` on a model card shows support. [json]
- **Prompt caching.** Caching is automatic, with no guarantee of a hit, a saving or a lifetime. On Serverless, cached tokens have a lower price if the model has a cached-input price. If not, they cost the normal input price. `cached_tokens` in `usage` reports hits. For a stream, set `stream_options.include_usage`. Embeddings, reranking, images and batch are not covered. [cached] L [refresh-dec30-17]
- **Service tiers.** `service_tier` has the default `auto`, which can run a request above the rate limit if there is capacity. `default` returns 429 at the limit. `flex` does not use the rate limit but has a lower priority, and it can also return 429. The response shows `over-limit` for a request that ran above the limit, and a client cannot send that value. The schema also lists `no-limit` with no description. No page read gives a price for a tier. [schema]
- **Batch.** The caching and watermark pages mention batch inference, but the documentation index has no page for it. The rate-limit page no longer names a Batch API. [cached, wm, index, rate]
- **Vision.** Vision models are one of three model groups, with text and embedding models. [ovw]

## Pricing

- **Serverless** is billed per token: input, cached input and output. The prices were not read, because the price page returned HTTP 403. [cached]
- **Dedicated Endpoints** are billed per GPU-hour by the minute while at least one replica runs. Start-up time is not billed. [ded, dedbill]
- **Payment.** Sign-up needs a bank card. Nebius charges the card when the amount owed goes above a threshold, which can occur several times a day. A failed charge suspends the account. Companies can pay by bank transfer. The billing page no longer names a trial credit, only promotion codes. [billing]

## Limits and data

- **Rate limits.** Limits are requests and tokens per minute, and the console shows the start values. In each 15-minute window, average use of 80 percent or more raises the next limit by 20 percent. Use of 50 percent or less divides it by 1.5. The ceiling without an Enterprise plan is 4 times the base. It was 20 times on October 3. The example table on the page goes to 4.30 times, which does not agree with that ceiling. [rate] L [refresh-dec30-18]
- **Errors.** HTTP 429 means that the project is over its limit, and `Retry-After` gives the wait. HTTP 529 with `System is overloaded` means that the endpoint is busy, even if the project is in its limits. Both endpoint types can return 529. Nebius advises retries with growing, random waits. If the errors continue, it advises a fallback model for Serverless, and more replicas or fewer parallel requests for Dedicated Endpoints. [rate] L [refresh-dec30-18]
- **Headers.** `x-ratelimit-*` headers report limits, remaining capacity and resets. `x-ratelimit-over-limit: yes` marks a request that ran above the limit on spare capacity. [rate]
- **Dedicated Endpoints** have no rate limit. All applications of an organization share their capacity. [rate]
- **Retention.** By default, Nebius can store inputs and outputs and use them for speculative decoding. It stores them in Finland. The legal guide says that this does not train a model. Zero data retention, set for the organization, stops storage and this use, and can make inference slower. [legal] L [refresh-dec30-19]
- **Shared cache.** On Serverless, one model has one cache for all customers. A request gets a hit if its start is the same as that of a recent request, from any organization. Nebius says not to put secrets at the start of a prompt and not to use the cache as a security boundary. On Dedicated Endpoints each customer has its own cache. [cached] L [refresh-dec30-17]
- **Text watermark.** From December 2, 2026, Nebius adds a statistical watermark to all text that it generates, in all regions and on both endpoint types. There is no setting to turn it off. Some Dedicated customers whose use is fully outside the EU can ask for an exception. Output at temperature 0 does not carry it. Beam search gets an error. [wm] L [refresh-dec30-24]
- **Regions.** The two pages do not agree. The Serverless page says that an endpoint shows its current processing region. The legal guide says that the field shows `Global`. Both say that the region can change with no notice. Dedicated Endpoints stay in the region that the customer selected. Nebius keeps fine-tuning data in the EU. [serverless, legal]
- **Compliance.** The legal guide lists ISO 27001, ISO 27701, SOC 2 Type II, HIPAA support, a data processing agreement and the EU-US Data Privacy Framework. The launch post adds ISO 27799 and 99.9 percent uptime. These are vendor statements. [legal, launch]

## Notes for agents and harnesses

- **Read the removal notices before you pin a model.** Four replacements that Nebius recommended in August are now removed: DeepSeek-V4-Flash-0731, MiniMax-M3, Nemotron-3-Super and Qwen3.5-397B. The example in the switch guide, Kimi-K2.5, was removed on June 22. [june, aug, nov, dec, switch] L [refresh-dec30-16]
- **Repeated samples can be more alike.** Nebius says that the watermark tends to make answers to one repeated request more similar, and also the answers of one request with `n` above 1. This matters for evaluations that measure variation, and for best-of-N selection (inference). [wm] L [refresh-dec30-24]
- **Treat 529 as a different error from 429.** Lower use of your own does not fix a busy shared endpoint (inference). [rate]
- **Increase load in steps.** A client that starts with a burst can reach the start limit before the 15-minute windows raise it (inference). [rate]
- **Keep the start of the prompt the same.** Put system text and tool definitions first, and add new turns at the end. [cached]

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| launch | https://nebius.com/newsroom/nebius-launches-nebius-token-factory-to-deliver-production-ai-inference-at-scale | L | 2026-12-30 |
| docs | https://docs.tokenfactory.nebius.com/ | L | 2026-12-30 |
| index | https://docs.tokenfactory.nebius.com/llms.txt | L | 2026-12-30 |
| switch | https://docs.tokenfactory.nebius.com/switch.md | L | 2026-12-30 |
| ovw | https://docs.tokenfactory.nebius.com/ai-models-inference/overview.md | L | 2026-12-30 |
| rate | https://docs.tokenfactory.nebius.com/ai-models-inference/rate-limits.md | L | 2026-12-30 |
| json | https://docs.tokenfactory.nebius.com/ai-models-inference/json.md | L | 2026-12-30 |
| fc | https://docs.tokenfactory.nebius.com/ai-models-inference/function-calling.md | L | 2026-12-30 |
| wm | https://docs.tokenfactory.nebius.com/ai-models-inference/text-watermarking.md | L | 2026-12-30 |
| ded | https://docs.tokenfactory.nebius.com/ai-models-inference/dedicated-endpoints/overview.md | L | 2026-12-30 |
| dedbill | https://docs.tokenfactory.nebius.com/ai-models-inference/dedicated-endpoints/billing-policy.md | L | 2026-12-30 |
| cached | https://docs.tokenfactory.nebius.com/cached-tokens.md | L | 2026-12-30 |
| billing | https://docs.tokenfactory.nebius.com/other-capabilities/billing-new.md | L | 2026-12-30 |
| models | https://docs.tokenfactory.nebius.com/api-reference/examples/list-of-models.md | L | 2026-12-30 |
| schema | https://docs.tokenfactory.nebius.com/api-reference/inference/create-chat-completion.md | L | 2026-12-30 |
| legal | https://docs.tokenfactory.nebius.com/legal/legal-quick-guide.md | L | 2026-12-30 |
| serverless | https://docs.tokenfactory.nebius.com/public-serverless.md | L | 2026-12-30 |
| june | https://docs.tokenfactory.nebius.com/june-2026-deprecation-notice.md | L | 2026-12-30 |
| aug | https://docs.tokenfactory.nebius.com/august-2026-deprecation-notice.md | L | 2026-12-30 |
| nov | https://docs.tokenfactory.nebius.com/november-2026-deprecation-notice.md | L | 2026-12-30 |
| dec | https://docs.tokenfactory.nebius.com/model-deprecations-december-2026.md | L | 2026-12-30 |
