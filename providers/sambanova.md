---
last_checked: 2026-12-29
volatility: VOLATILE (catalogue, preview status, limits and prices change often)
kind: inference host
sources:
  - https://docs.sambanova.ai/docs/en/get-started/overview
  - https://docs.sambanova.ai/docs/en/get-started/api-keys-urls
  - https://docs.sambanova.ai/docs/en/models/sambacloud-models
  - https://docs.sambanova.ai/docs/en/models/deprecations
  - https://docs.sambanova.ai/docs/en/models/rate-limits
  - https://api.sambanova.ai/v1/models
  - https://cloud.sambanova.ai/plans/pricing
  - https://docs.sambanova.ai/docs/en/features/function-calling
  - https://docs.sambanova.ai/docs/en/features/openai-compatibility
  - https://docs.sambanova.ai/docs/en/features/responses
  - https://docs.sambanova.ai/docs/en/features/anthropic-compatibility
  - https://docs.sambanova.ai/docs/en/features/messages
  - https://docs.sambanova.ai/docs/en/features/prompt-caching
  - https://docs.sambanova.ai/docs/en/features/text-generation
  - https://docs.sambanova.ai/docs/en/features/video
  - https://docs.sambanova.ai/docs/en/api-reference/using-the-api/api-error-codes
  - https://docs.sambanova.ai/docs/api-reference/chat-completions/create-chat-based-completion
  - https://docs.sambanova.ai/docs/api-reference/messages/create-a-message
  - https://docs.sambanova.ai/docs/en/integrations/overview
  - https://docs.sambanova.ai/docs/en/integrations/claude-code
  - https://docs.sambanova.ai/docs/en/release-notes/sambacloud
  - https://docs.sambanova.ai/docs/en/build/reasoning
  - https://sambanova.ai/cloud-end-user-license-agreement
  - https://community.sambanova.ai/t/privacy-data-use-in-developer-tier/899
---

# SambaNova

inference host

SambaNova sells access to open-weight models served on its own chips. SambaCloud is the hosted API (`api.sambanova.ai/v1`). SambaStack is a second product, which a customer runs; the overview says that both use the same technologies, with some feature differences. This file covers SambaCloud. The hosted catalogue has four models, and SambaNova marks all of them as Preview: for evaluation and experiments, not for production. L [overview, models, refresh-dec29-2]

## Models offered

The models page and the public model list agree on these four models. L [models, list]

| Model id | Context | Input | Model file |
| --- | --- | --- | --- |
| `GLM-5.3` | 1M tokens | text | [GLM 5.3](../models/zai/glm-5.3.md) |
| `MiniMax-M3.1-Flash` | 1M tokens | text, image, video | [MiniMax M3.1 Flash](../models/minimax/MiniMax-M3.1-Flash.md) |
| `gemma-4-31B-it` | 128k tokens | text, image | [Gemma 4 31B](../models/google/gemma-4-31b-it.md) |
| `gpt-oss-120b` | 128k tokens | text | [gpt-oss-120b](../models/openai/gpt-oss-120b.md) |

**Removed from SambaCloud in October and November 2026.** This page listed these five models on October 3. SambaNova now offers them only on SambaStack and SambaManaged. The error table gives HTTP 410 with the code `model_deprecated` for a model that was removed. No request was sent. L [deprec, errors, refresh-dec29-1]

| Model id | Removal date | Replacement that SambaNova names |
| --- | --- | --- |
| `MiniMax-M2.7` | 2026-10-01 | `MiniMax-M3`, which has since been removed too |
| `MiniMax-M3` | 2026-10-23 | `MiniMax-M3.1-Flash` |
| `DeepSeek-V3.1`, `DeepSeek-V3.2` | 2026-11-03 | `GLM-5.3` |
| `Meta-Llama-3.3-70B-Instruct` | 2026-11-17 | `MiniMax-M3.1-Flash` |

`Qwen3-235B-A22B-Instruct-2507` left SambaCloud earlier, on 2026-04-06. L [deprec]

## API surface

- **Protocols.** The base is `https://api.sambanova.ai/v1`. It has OpenAI-style Chat Completions and Responses (`/responses`), and an Anthropic-style Messages route (`/messages`, with `/messages/count_tokens`). The Messages page says that it takes every SambaCloud language model. The Responses page lists `gpt-oss-120b`, `gemma-4-31B-it` and `MiniMax-M3.1-Flash`, and not `GLM-5.3`. L [compat, resp, msgs, anth]
- **Two pages disagree on the Anthropic base URL.** For Claude Code, the integration page sets `ANTHROPIC_BASE_URL` to `https://api.sambanova.ai`, and it says that a base with `/v1` causes a 404. The Anthropic compatibility page gives a base with `/v1`, both for the Python client and for the same variable. No request was sent. L [cc, anth, refresh-dec29-7]
- **Unknown parameters fail.** On Chat Completions, Messages and five other routes, a top-level parameter that is not in the API reference returns HTTP 400. Responses ignores such a parameter. L [errors, refresh-dec29-6]
- **Auth.** The SambaCloud portal issues API keys, up to 25 for each user. A call also needs credit (see Limits and data). L [keys]
- **SDKs.** The OpenAI and Anthropic SDKs, and SambaNova's own SDKs for Python and TypeScript. The integrations index has guides for Claude Code, Cline, Continue, OpenCode, LiteLLM and Instructor, among others. L [fc, anth, integ, relnotes]
- **Model ids.** The model's own name without a namespace, with the capitalisation shown above. L [models]

## Feature parity

- **Reasoning and effort.** `GLM-5.3` takes `reasoning_effort` `low`, `high` or `max`, and `max` is the default. The API also takes `medium` and `xhigh`, but the model then runs at `max`. L [models, refresh-dec29-8] For `gpt-oss-120b`, the function-calling page advises `high` for better tool calls. L [fc] Gemma 4 31B has thinking off by default, and `chat_template_kwargs: {"enable_thinking": true}` turns it on; the page ties this to named deployments and does not say if SambaCloud uses one of them. L [text] No effort setting for `MiniMax-M3.1-Flash` was found in the pages read. On Messages, reasoning comes back as a `thinking` block without an extra parameter. L [msgs]
- **Tools.** All four models support function calling. `tool_choice` accepts `auto` (default), `required`, `none` or a named function. Chat Completions has a `parallel_tool_calls` field. A request with tools cannot also ask for more than one completion (`n`). Server-side tools do not work on Responses or Messages; Messages returns a 400 for them. L [fc, chatref, compat, resp, msgs]
- **Tool settings that Messages drops.** The API reference says that Messages silently drops `strict` on a tool and `disable_parallel_tool_use`. The release note of July 7, 2026 says that `disable_parallel_tool_use` is enforced. The two pages disagree. L [msgref, relnotes]
- **Structured output.** `response_format` on Chat Completions, or `text.format` on Responses, with a JSON schema. On Chat Completions, the API accepts `strict: true`, but it has no added effect: the model matches the schema as well as it can. JSON mode (`json_object`) returns valid JSON or an error. L [fc, resp]
- **Prompt caching.** Automatic for `GLM-5.3` and `MiniMax-M3.1-Flash` only. The shared prefix must have at least 4,096 tokens, and up to 192,000 tokens can be cached. A cache write has no charge. Each node has its own cache, the least recently used entries go first, and SambaNova guarantees no lifetime. `prompt_tokens_details` reports `cached_tokens` and `cache_creation_tokens`; for the other two models, `usage` has no cached-token field. L [cache, refresh-dec29-4]
- **Batch.** Not found in the pages read; `UNVERIFIED`.
- **Vision and video.** Gemma 4 31B and MiniMax M3.1 Flash take images. On Messages, an image must be base64, and a `document` block (PDF) returns a 400. Only MiniMax M3.1 Flash takes video on SambaCloud: base64 only, at most 60 seconds and 100 MB, at 2 frames a second. L [models, msgs, video]
- **Other parameters.** `presence_penalty` and `frequency_penalty` must be 0; another value returns a 400. `logit_bias` works on `gpt-oss-120b`. It does not work on multimodal models, thus not on Gemma 4 31B or MiniMax M3.1 Flash. The page does not name `GLM-5.3`, and it says that support depends on the deployment. L [compat]

## Pricing

Per token by model, in US dollars per million tokens. The pricing page and the model list agree. L [price, list, refresh-dec29-5]

| Model id | Input | Cached input | Output |
| --- | --- | --- | --- |
| `GLM-5.3` | 2.80 | 0.14 | 8.80 |
| `MiniMax-M3.1-Flash` | 0.30 | 0.03 | 1.20 |
| `gemma-4-31B-it` | 0.38 | none | 1.15 |
| `gpt-oss-120b` | 0.22 | none | 0.59 |

## Limits and data

- **No free tier now.** SambaNova applies its Developer tier to every account. An account needs prepaid credits and a payment method on file. Without one of them, a request returns HTTP 402 with the code `PAYMENT_METHOD_REQUIRED`. The free tier that this page described on October 3 is no longer on the rate-limit page. L [rate, keys, refresh-dec29-3]
- **Rate limits.** 20 million tokens a day for one account, across all models. `gpt-oss-120b` and `gemma-4-31B-it` each have 60 requests a minute and 12,000 a day. The table has no row for `GLM-5.3` or `MiniMax-M3.1-Flash`, so their request limits are `UNVERIFIED`. Higher limits go through sales. Responses carry `x-ratelimit-limit-requests`, `x-ratelimit-remaining-requests` and `x-ratelimit-reset-requests`, and the same names with `-day` for the daily limit. L [rate]
- **Retention and training.** The SambaCloud terms let SambaNova access, store and process customer content only as far as the service or the law needs it. Customer content includes the model's output. SambaNova may use query logs and other usage data to improve its products, but the terms exclude customer content from that data. The terms read give no retention period and no zero-retention option. L [terms, refresh-dec29-9] In a community thread of February to April 2025, a reply for SambaNova passed a question about stored prompts to its legal team. The thread shows no later answer from SambaNova. A [priv]
- **Regions.** The FAQ of the reasoning guide says that SambaNova hosts DeepSeek-R1 mainly in US data centres, with some in Japan. That model is no longer on SambaCloud, and no region choice was found. L [reasonpg, deprec]

## Notes for agents and harnesses

- **Do not pin a model for long.** All models are Preview, and five were removed within seven weeks. The public list `GET /v1/models` shows the current ids and prices. L [models, deprec, list]
- **Set the small model too.** In Claude Code, background tasks call a small model. The integration page says to set `ANTHROPIC_DEFAULT_HAIKU_MODEL` to a SambaNova model as well as `ANTHROPIC_MODEL`; if not, those tasks fail or get worse with no message. L [cc]
- **A new client field can break a call.** Because unknown top-level parameters return a 400, a client that adds its own field needs a test on this host (inference). L [errors]
- **A schema needs a check in the client.** `strict: true` does not make the output conform. L [fc]
- **`GLM-5.3` runs at `max` unless told otherwise.** Send `low` or `high` for less reasoning; `medium` does not reduce it. L [models]
- **Caching covers two of four models.** A cost estimate with cached rates applies only to those two. L [cache]

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| overview | https://docs.sambanova.ai/docs/en/get-started/overview | L | 2026-12-29 |
| keys | https://docs.sambanova.ai/docs/en/get-started/api-keys-urls | L | 2026-12-29 |
| models | https://docs.sambanova.ai/docs/en/models/sambacloud-models | L | 2026-12-29 |
| deprec | https://docs.sambanova.ai/docs/en/models/deprecations | L | 2026-12-29 |
| rate | https://docs.sambanova.ai/docs/en/models/rate-limits | L | 2026-12-29 |
| list | https://api.sambanova.ai/v1/models | L | 2026-12-29 |
| price | https://cloud.sambanova.ai/plans/pricing | L | 2026-12-29 |
| fc | https://docs.sambanova.ai/docs/en/features/function-calling | L | 2026-12-29 |
| compat | https://docs.sambanova.ai/docs/en/features/openai-compatibility | L | 2026-12-29 |
| resp | https://docs.sambanova.ai/docs/en/features/responses | L | 2026-12-29 |
| anth | https://docs.sambanova.ai/docs/en/features/anthropic-compatibility | L | 2026-12-29 |
| msgs | https://docs.sambanova.ai/docs/en/features/messages | L | 2026-12-29 |
| chatref | https://docs.sambanova.ai/docs/api-reference/chat-completions/create-chat-based-completion | L | 2026-12-29 |
| msgref | https://docs.sambanova.ai/docs/api-reference/messages/create-a-message | L | 2026-12-29 |
| cache | https://docs.sambanova.ai/docs/en/features/prompt-caching | L | 2026-12-29 |
| text | https://docs.sambanova.ai/docs/en/features/text-generation | L | 2026-12-29 |
| video | https://docs.sambanova.ai/docs/en/features/video | L | 2026-12-29 |
| errors | https://docs.sambanova.ai/docs/en/api-reference/using-the-api/api-error-codes | L | 2026-12-29 |
| integ | https://docs.sambanova.ai/docs/en/integrations/overview | L | 2026-12-29 |
| cc | https://docs.sambanova.ai/docs/en/integrations/claude-code | L | 2026-12-29 |
| relnotes | https://docs.sambanova.ai/docs/en/release-notes/sambacloud | L | 2026-12-29 |
| reasonpg | https://docs.sambanova.ai/docs/en/build/reasoning | L | 2026-12-29 |
| terms | https://sambanova.ai/cloud-end-user-license-agreement | L | 2026-12-29 |
| priv | https://community.sambanova.ai/t/privacy-data-use-in-developer-tier/899 | A | 2026-12-29 |
