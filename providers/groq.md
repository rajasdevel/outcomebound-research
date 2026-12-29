---
last_checked: 2026-12-29
volatility: VOLATILE (catalogue, preview status, limits and prices change often)
kind: inference host
sources:
  - https://console.groq.com/docs/overview
  - https://console.groq.com/docs/openai
  - https://console.groq.com/docs/models
  - https://console.groq.com/docs/model/openai/gpt-oss-120b
  - https://console.groq.com/docs/model/openai/gpt-oss-20b
  - https://console.groq.com/docs/model/openai/gpt-oss-safeguard-20b
  - https://console.groq.com/docs/deprecations
  - https://console.groq.com/docs/changelog
  - https://console.groq.com/docs/rate-limits
  - https://console.groq.com/docs/service-tiers
  - https://console.groq.com/docs/flex-processing
  - https://console.groq.com/docs/tool-use
  - https://console.groq.com/docs/vision
  - https://console.groq.com/docs/responses-api
  - https://console.groq.com/docs/reasoning
  - https://console.groq.com/docs/structured-outputs
  - https://console.groq.com/docs/prompt-caching
  - https://console.groq.com/docs/batch
  - https://console.groq.com/docs/your-data
  - https://console.groq.com/docs/production-readiness/optimizing-latency
  - https://groq.com/newsroom/groq-and-nvidia-enter-non-exclusive-inference-technology-licensing-agreement-to-accelerate-ai-inference-at-global-scale
---

# Groq

inference host

Groq runs a small set of open-weight models on its own Language Processing Unit hardware and sells access as GroqCloud, with an OpenAI-compatible API. Its catalogue is short, gives a speed figure for most language models, and divides models into production and preview. It also serves speech-to-text, text-to-speech and content-safety models. On 2025-12-24 Groq announced that it licenses its inference technology to Nvidia, without exclusivity, and that some Groq leaders join Nvidia. The announcement says that Groq stays an independent company and that GroqCloud continues without interruption. L [overview, models, press]

## Models offered

| Model id | Status | Who can use it | Context / maximum output, tokens |
| --- | --- | --- | --- |
| `openai/gpt-oss-120b` ([file](../models/openai/gpt-oss-120b.md)) | production | all plans | 131,072 / 65,536 |
| `openai/gpt-oss-20b` ([file](../models/openai/gpt-oss-20b.md)) | production | all plans | 131,072 / 65,536 |
| `llama-3.3-70b-versatile` | production | enterprise only | 131,072 / 32,768 |
| `llama-3.1-8b-instant` | production | enterprise only | 131,072 / 131,072 |
| `qwen/qwen3.8-27b` ([file](../models/alibaba/qwen3.8-27b.md)) | preview | all plans | 131,072 / 16,384 |
| `openai/gpt-oss-safeguard-20b` | preview | all plans | 131,072 / 65,536 |
| `meta-models/muse-spark-open` ([file](../models/meta/muse-spark-open.md)) | preview | enterprise only, limited preview | 131,072 / 131,072 |
| `minimaxai/minimax-m2.7` | preview | enterprise only | 196,608 / 131,072 |

L [models, rate, vision]

- **Speech and safety models.** `whisper-large-v3` and `whisper-large-v3-turbo` are production models. Two Orpheus text-to-speech models and two Llama Prompt Guard models are in preview. L [models]
- **Llama is closed to most accounts.** Groq ended the two Llama models for the free and developer tiers on August 16, 2026. An enterprise customer with a committed-spend contract keeps them, and the production table still lists them, marked Enterprise. Groq names gpt-oss-20b as the replacement for the 8B model. For the 70B model it names gpt-oss-120b, or `qwen/qwen3.6-27b`, which has since ended too. L [deprec, refresh-dec29-11]
- **Other models that ended.** Compound and Compound Mini ended on September 21, 2026, with no replacement. `qwen/qwen3.6-27b` ended on September 14 for the free and developer tiers; `qwen/qwen3.8-27b` replaces it. L [deprec]
- **Preview** means evaluation only: Groq can withdraw such a model at short notice. L [models]
- **Speed.** The page gives 260 to 1,000 tokens a second, by model. These are Groq's own numbers. L [models]
- The live list is `GET https://api.groq.com/openai/v1/models`. L [models]

## API surface

- **Protocol.** OpenAI-compatible Chat Completions at `https://api.groq.com/openai/v1`, and a Responses API in beta. No Anthropic-compatible endpoint was found in the pages read. L [overview, compat, responses]
- **Fields that fail.** On Chat Completions, `logprobs`, `top_logprobs`, `logit_bias` and a `name` in a message return a 400. `n` can only be 1. L [compat]
- **Auth.** A bearer key (`GROQ_API_KEY`). L [overview]
- **SDKs.** Groq's own Python and TypeScript libraries; OpenAI libraries work with the base URL changed. L [compat]
- **Model ids.** Most ids have the maker's name first, for example `openai/gpt-oss-20b`; the Llama 3 and Whisper ids do not. L [models]
- **Built-in tools.** Browser search and code execution, for gpt-oss 120B and 20B only. Groq can also call the tools of a remote MCP server for you. L [models, tools]
- **Service tiers.** `service_tier` takes `on_demand` (the default), `flex`, `auto` and `performance`. `performance` is for enterprise users. `flex` is for paid customers: it has 10 times the on-demand rate limits at the same price, and a request fails fast with status 498 (`capacity_exceeded`) when there is no capacity. `auto` uses the on-demand limits first and then falls back to flex. The Batch API does not accept `service_tier`. L [tiers, flex, latency, refresh-dec29-13]

## Feature parity

- **Reasoning and effort.** `reasoning_effort` takes `low`, `medium` or `high` for gpt-oss 20B and 120B. Qwen 3.8 27B also takes `none` and `default`; at `default` it returns no reasoning tokens on Groq. Muse Spark Open takes `low`, `medium`, `high` or `xhigh`, always reasons, and defaults to `xhigh`. `reasoning_format` (`parsed`, `raw` in `<think>` tags, or `hidden`) applies to the other reasoning models; gpt-oss 20B and 120B do not support it. They return reasoning in a `reasoning` field unless `include_reasoning: false` is sent. A request cannot have both `include_reasoning` and `reasoning_format`. With tools or JSON mode, an explicit `raw` returns a 400. L [reason]
- **Tools.** Every hosted language model supports tool use, says Groq. Parallel tool calls work on Qwen 3.8 27B, MiniMax M2.7, Muse Spark Open and the two Llama models. They do not work on the gpt-oss models. L [tools, refresh-dec29-14]
- **Structured output.** `response_format` with `json_schema`: `strict: true` uses constrained decoding, so the output matches the schema. Every field must be required, with `additionalProperties: false`. Four models have it: gpt-oss 20B and 120B, Qwen 3.8 27B, Muse Spark Open. `strict: false`, the default, is best effort, and gpt-oss-safeguard-20b also has it. JSON object mode gives valid JSON without a schema check, for the other models. Structured outputs do not work with streaming or with tool use. L [struct]
- **Prompt caching.** Automatic, with no extra fee, for gpt-oss 20B, gpt-oss 120B and gpt-oss-safeguard-20b. Cached input costs 50 percent less. It does not count toward rate limits, but Groq subtracts it after processing, so parallel requests can still hit a limit. Entries expire after two hours without use and are kept only in volatile memory. The minimum length is 128 to 1,024 tokens by model; `prompt_tokens_details.cached_tokens` reports hits. L [cache]
- **Batch.** 50 percent off, for chat completions, transcription and translation. The caller sets a window of one to seven days, and a file can have up to 50,000 lines and 200 MB. Rate limits are separate from the standard API. A batch gets no caching discount on top. An expired job bills only the completed requests. The batch page lists none of the four preview language models in the table above. Groq now checks model access when it validates a batch (changelog entry of September 21): one model without access makes the whole batch fail, and nothing in it runs. L [batch, changelog]
- **Vision.** Qwen 3.8 27B takes at most 3 images in a request, and a request with an image URL can be at most 20 MB. Muse Spark Open takes at most 5 images. L [vision]
- **Not offered.** The catalogue read holds no closed-lab models (Claude, GPT, Gemini); every language model on it has open weights. L [models]

## Pricing

Per token for text models, per hour for speech recognition and per character for text-to-speech. The gpt-oss prices are higher than on October 3, and the input price has more than doubled for both models. The cards of [gpt-oss-120b](../models/openai/gpt-oss-120b.md) and [gpt-oss-20b](../models/openai/gpt-oss-20b.md) hold the prices of both days. The date of the change was not found, and the changelog does not mention it. L [models, price-120b, price-20b, changelog, refresh-dec29-10]

In US dollars per million tokens, `openai/gpt-oss-safeguard-20b` costs 0.17 for input, 0.09 for cached input and 0.36 for output, and Qwen 3.8 27B (preview) costs 0.80 for input and 4.00 for output. Whisper Large V3 costs $0.111 and V3 Turbo $0.04 per audio hour. The Llama models, MiniMax M2.7 and Muse Spark Open have no public price: Groq says to contact sales. The free plan has no Batch or Flex; the Developer plan adds both. L [models, price-safeguard, rate]

## Limits and data

- **Rate limits.** Per organisation and model; the first limit reached applies. These are the base limits, and an account can have others. L [rate, refresh-dec29-12]

  | Plan | Models | Requests a minute | Requests a day | Tokens a minute | Tokens a day |
  | --- | --- | --- | --- | --- | --- |
  | Free | gpt-oss 120B and 20B, Qwen 3.8 27B | 10 | 100 | 8,000 | 200,000 |
  | Developer | gpt-oss 120B and 20B, Qwen 3.8 27B | 1,000 | 500,000 | 250,000 | none shown |

  On October 3 the free plan gave gpt-oss-20b 30 requests a minute and 1,000 a day. Some organisations also have separate limits for input and output tokens a minute.
- **Headers.** `x-ratelimit-limit-requests` and the other `requests` headers always describe the daily limit, and the `tokens` headers the limit for a minute. `retry-after` comes only with a 429. L [rate]
- **Retention.** By default Groq does not keep inference data. The exception is temporary logs to troubleshoot errors or investigate suspected abuse: they last up to 30 days, unless law requires longer. Groq always collects usage metadata, without inputs or outputs. It stores batch files (30 days unless deleted) and fine-tuning weights and datasets (until deleted). Any customer can turn on zero data retention in Data Controls. This stops the reliability logging and disables features that need storage, such as batch. L [data]
- **Regions.** Retained customer data is stored in Google Cloud buckets in the United States. No region selection was found in the page read. L [data]
- **Training.** The data page does not state a training policy. L [data]

## Notes for agents and harnesses

- **The free plan cannot carry an agent loop.** 100 requests a day is one short session (inference). L [rate]
- **One effort value does not fit all models.** gpt-oss has three levels and no `none`; Qwen 3.8 27B also has `none` and `default`; Muse Spark Open has `xhigh` but no `none`. L [reason]
- **`default` on Qwen 3.8 27B means no reasoning here.** Send `low`, `medium` or `high` to get it. L [reason]
- **Strict JSON excludes streaming and tools.** A request that needs tools and a schema at the same time cannot use structured outputs here. L [struct]
- **Caching only on gpt-oss.** A cost estimate with cached rates applies only to those three models. L [cache]
- **Flex and auto need a retry path.** Groq advises backoff with jitter for the 498 error. L [flex]

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| overview | https://console.groq.com/docs/overview | L | 2026-12-29 |
| compat | https://console.groq.com/docs/openai | L | 2026-12-29 |
| models | https://console.groq.com/docs/models | L | 2026-12-29 |
| price-120b | https://console.groq.com/docs/model/openai/gpt-oss-120b | L | 2026-12-29 |
| price-20b | https://console.groq.com/docs/model/openai/gpt-oss-20b | L | 2026-12-29 |
| price-safeguard | https://console.groq.com/docs/model/openai/gpt-oss-safeguard-20b | L | 2026-12-29 |
| deprec | https://console.groq.com/docs/deprecations | L | 2026-12-29 |
| changelog | https://console.groq.com/docs/changelog | L | 2026-12-29 |
| rate | https://console.groq.com/docs/rate-limits | L | 2026-12-29 |
| reason | https://console.groq.com/docs/reasoning | L | 2026-12-29 |
| struct | https://console.groq.com/docs/structured-outputs | L | 2026-12-29 |
| cache | https://console.groq.com/docs/prompt-caching | L | 2026-12-29 |
| batch | https://console.groq.com/docs/batch | L | 2026-12-29 |
| data | https://console.groq.com/docs/your-data | L | 2026-12-29 |
| tiers | https://console.groq.com/docs/service-tiers | L | 2026-12-29 |
| flex | https://console.groq.com/docs/flex-processing | L | 2026-12-29 |
| latency | https://console.groq.com/docs/production-readiness/optimizing-latency | L | 2026-12-29 |
| tools | https://console.groq.com/docs/tool-use | L | 2026-12-29 |
| vision | https://console.groq.com/docs/vision | L | 2026-12-29 |
| responses | https://console.groq.com/docs/responses-api | L | 2026-12-29 |
| press | https://groq.com/newsroom/groq-and-nvidia-enter-non-exclusive-inference-technology-licensing-agreement-to-accelerate-ai-inference-at-global-scale | L | 2026-12-29 |
