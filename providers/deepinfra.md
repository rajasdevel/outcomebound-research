---
last_checked: 2026-12-30
volatility: VOLATILE (catalogue, prices, limits and feature support change often)
kind: inference host
sources:
  - https://docs.deepinfra.com/
  - https://docs.deepinfra.com/llms.txt
  - https://docs.deepinfra.com/models.md
  - https://api.deepinfra.com/models/list
  - https://api.deepinfra.com/anthropic/v1/models?limit=1000
  - https://deepinfra.com/pricing
  - https://docs.deepinfra.com/account/data-privacy.md
  - https://docs.deepinfra.com/account/rate-limits.md
  - https://docs.deepinfra.com/chat/overview.md
  - https://docs.deepinfra.com/apis/responses.md
  - https://docs.deepinfra.com/chat/reasoning.md
  - https://docs.deepinfra.com/chat/structured-outputs.md
  - https://docs.deepinfra.com/chat/tool-calling.md
  - https://docs.deepinfra.com/chat/prompt-caching.md
  - https://docs.deepinfra.com/chat/prompt-cache-retention.md
  - https://docs.deepinfra.com/batch/introduction.md
  - https://docs.deepinfra.com/integrations/anthropic.md
---

# DeepInfra

inference host

DeepInfra hosts open-weight models for API use and resells some closed models, such as Claude. The catalogue covers language, vision, embeddings, reranking, image and video generation, and speech. DeepInfra also rents GPUs for private deployments. Most language models are billed per token and most other models by run time. The API has OpenAI-compatible and Anthropic-compatible routes. [docs, price, anth]

## Models offered

- **Catalogue.** The documentation says that there are more than 200 models. On December 30 the public model list had 426 entries, and 198 of them had an end date in the past. Of the other 228, 94 were text-generation models. [models, list]
- **Claude models.** Ids under `anthropic/` are Claude models that DeepInfra resells. On December 30 the list had nine: Opus 5.5, 5, 4.8 and 4.7, Sonnet 5.5, 5 and 4.6, Fable 5 and Haiku 4.5. It had no Opus 5.6 or Sonnet 5.6. [anth, anthlist] L [refresh-dec30-10]
- **Files in this library** for models that had no end date in the list on December 30: [DeepSeek Flash](../models/deepseek/deepseek-flash.md), [DeepSeek V4 Pro](../models/deepseek/deepseek-v4-pro.md), [Kimi K3](../models/moonshot/kimi-k3.md), [GLM 5.3](../models/zai/glm-5.3.md) and [GLM 5.4](../models/zai/glm-5.4.md). Other files can also apply. [list]
- **End dates.** DeepInfra gives at least one week of notice. After the end date it sends requests for the old id to a replacement model, so a call does not fail. The list gives the date and the replacement in `deprecated` and `replaced_by`. [models, list] L [refresh-dec30-11]
- **Private deployments** run on A100, H100, H200, B200 and B300 GPUs with automatic scaling. [docs]

## API surface

- **OpenAI-compatible.** The base URL is `https://api.deepinfra.com/v1/openai`, with Chat Completions, text completions and embeddings. [docs, batch]
- **Responses.** `https://api.deepinfra.com/v1/responses` and `/v1/openai/responses` serve every chat model, and the page names the OpenAI Agents SDK and Codex CLI as clients. The route is stateless: `previous_response_id`, `conversation` and `background` get a 400. Only `function` tools work. Hosted tools such as `file_search`, `code_interpreter`, `mcp` and `computer_use` get a 400, but `web_search` is ignored when the model cannot serve it. [resp] L [refresh-dec30-15]
- **Anthropic-compatible.** The base URL is `https://api.deepinfra.com/anthropic`, with Messages, `count_tokens` and two model-list routes. The page says that some Anthropic features may not work. [anth]
- **Auth.** Send an API key as a bearer token. The Anthropic route also accepts `x-api-key`, and its model-list routes need no key. [docs, anth]
- **Model ids.** Ids have the form `org/model-name`, some with a date suffix, such as `deepseek-ai/DeepSeek-V4-Pro-0813`. For two DeepSeek models the page says to use the id with the date, because the id without it is an earlier checkpoint. [anth]

## Feature parity

- **Reasoning and effort.** `reasoning_effort` takes `none`, `low`, `medium` or `high`, and the page gives `high` as the default for reasoning models. A `reasoning` object with `effort` and `enabled` does the same. `none` turns reasoning off. On a model that does not reason, these fields have no effect. The page does not name the Chat Completions field that holds the trace. On the Responses route the trace is a `reasoning` item. [reason, resp]
- **Tools.** The support table lists `tool_choice` values `auto` and `none`. It does not list `required` or a named function. Parallel calls work, with the note that quality may vary, and nested calls do not. The page advises no system message with tools, and a temperature below 1.0. [tools]
- **Structured output.** `json_object` gives valid JSON with no schema. `json_schema` enforces one, and the page prefers it with `strict: true` for production. A reply that stops at the token limit can be incomplete JSON. The page warns that forced JSON can make some models invent values, and advises a temperature below 0.7. [struct]
- **Automatic prompt caching.** It needs no setting, and one changed character in the prefix causes a miss. `prompt_cache_key` raises hit rates, and the page suggests one key per session. Caches belong to one model and one account. `prompt_tokens_details.cached_tokens` reports hits. [cache]
- **Paid cache retention.** `prompt_cache_options` with a `ttl` of `5m` or `1h`, together with `prompt_cache_key`, keeps a prefix for that time. The write costs 1.25 times the input price for 5 minutes and 2 times for 1 hour. Each later request that sends a `ttl` extends the time and pays for the write again, so leave it out on reuse. A model without support ignores the option and bills standard input. [retain] L [refresh-dec30-13]
- **Retention support.** The page's table has only Nemotron-3-Ultra and Kimi-K2.7-Code, and the second passed its end date on September 29. The model list also has a cache-write price for DeepSeek-V4-Flash, Kimi-K3 and GLM-5.2. Retention on those three is UNVERIFIED. [retain, list]
- **Batch.** Batch costs 20 percent less than real-time use, with results within 24 hours. It covers chat completions, text completions and embeddings, not Responses. A file can have 50,000 requests and 200 MB, all for one model. A user can run 100 batches at the same time. Batch use does not count against real-time limits. [batch]
- **Service tiers.** `service_tier: "priority"` costs 50 percent more and starts sooner. `"flex"` costs 20 percent less, but a request can wait up to 10 minutes or get a 429. A model without the requested tier serves the request at the standard tier and price with no error. The `service_tier` field in the response shows the tier used. [chat, price] L [refresh-dec30-12]
- **Fail fast.** `fail_fast: true` gives an immediate 429 with code `engine_overloaded` in place of a wait in the queue, and nothing is billed. It takes precedence over `priority`. [chat] L [refresh-dec30-12]
- **Output length.** Most models have a hard limit of 16,384 output tokens in one response. A client can continue a cut response with a new request that includes the partial text. [chat]

## Pricing

Most language models have separate input and output rates. Cached input often costs less. DeepSeek-V4-Flash-0731, for example, costs $0.06 per million input tokens, $0.015 cached and $0.18 output. Per-model rates are on the pricing page and are not repeated here. [price]

Dedicated GPUs are billed by the minute: A100 $1.49 per GPU-hour, H100 $2.90, H200 $3.49, B200 $4.89 and B300 $5.89. On October 3 the range was $0.89 to $4.89. [price] L [refresh-dec30-14]

Text embeddings cost $0.005 to $0.035 per million input tokens. An account needs a card or a prepaid balance and can set a spending limit. Enterprise accounts can get monthly invoices. [price]

## Limits and data

- **Rate limits.** The default is 200 requests at the same time for each public model, with no per-minute limit. Two models thus allow 400. An excess request gets 429 with `Rate limited`. A busy public model can also return 429 below the limit. You can ask for more in the dashboard. [rate]
- **Private endpoints** have no rate limit unless DeepInfra set one for that model on the account. When their GPUs are full, they return 429 with `Model busy`. [rate]
- **Retention.** Inputs and outputs of normal inference stay in memory only and are deleted after the request. Bulk inference can keep encrypted data on disk for a short time. Image outputs are also kept for a short time. DeepInfra logs metadata, not content. The pricing page says that the models that DeepInfra hosts have zero data retention. [privacy, price]
- **Google and Anthropic models.** DeepInfra sends these requests to the other company, whose storage and training terms apply. For all other models, DeepInfra says that it does not train on the data or share it. [privacy]
- **Compliance.** The pricing page lists SOC 2, ISO 27001, and HIPAA with a business associate agreement on annual contracts. These are vendor statements. [price]
- **Regions.** The data-privacy page gives no region. [privacy]

## Notes for agents and harnesses

- **Map every Claude Code model slot.** A slot with no mapping sends Anthropic's own id. DeepInfra then serves and bills the resold Claude model, or returns 404 if it does not resell that model. [anth] L [refresh-dec30-10]
- **Set the context window.** Claude Code assumes 200K tokens for DeepInfra names. Add `[1m]` to the name of a 1M model, or set `CLAUDE_CODE_MAX_CONTEXT_TOKENS` for another size. [anth]
- **Check the guide's small model.** The guide still maps the `haiku` slot to `inclusionAI/Ling-3.0-flash`. That model ended on December 15, and its replacement, Ling-3.2-flash, ends on January 4 in favor of Ling-3.3-flash. The list price of both newer models is five times higher: $0.30 input and $0.90 output, against $0.06 and $0.18. The pages do not say which price a forwarded request pays. Set the id that you want. [anth, list] L [refresh-dec30-11]
- **Read the model list for end dates.** A forwarded request does not fail, so a change of model can pass unseen (inference). [models, list]
- **Do not depend on a forced tool call.** Only `auto` and `none` are in the support table. [tools]
- **Token counts for Claude are estimates,** because DeepInfra does not have the tokenizer of these models. [anth]

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| docs | https://docs.deepinfra.com/ | L | 2026-12-30 |
| index | https://docs.deepinfra.com/llms.txt | L | 2026-12-30 |
| models | https://docs.deepinfra.com/models.md | L | 2026-12-30 |
| list | https://api.deepinfra.com/models/list | L | 2026-12-30 |
| anthlist | https://api.deepinfra.com/anthropic/v1/models?limit=1000 | L | 2026-12-30 |
| price | https://deepinfra.com/pricing | L | 2026-12-30 |
| privacy | https://docs.deepinfra.com/account/data-privacy.md | L | 2026-12-30 |
| rate | https://docs.deepinfra.com/account/rate-limits.md | L | 2026-12-30 |
| chat | https://docs.deepinfra.com/chat/overview.md | L | 2026-12-30 |
| resp | https://docs.deepinfra.com/apis/responses.md | L | 2026-12-30 |
| reason | https://docs.deepinfra.com/chat/reasoning.md | L | 2026-12-30 |
| struct | https://docs.deepinfra.com/chat/structured-outputs.md | L | 2026-12-30 |
| tools | https://docs.deepinfra.com/chat/tool-calling.md | L | 2026-12-30 |
| cache | https://docs.deepinfra.com/chat/prompt-caching.md | L | 2026-12-30 |
| retain | https://docs.deepinfra.com/chat/prompt-cache-retention.md | L | 2026-12-30 |
| batch | https://docs.deepinfra.com/batch/introduction.md | L | 2026-12-30 |
| anth | https://docs.deepinfra.com/integrations/anthropic.md | L | 2026-12-30 |
