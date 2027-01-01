---
last_checked: 2026-10-03
volatility: VOLATILE (a provider's catalogue, prices, limits and feature support change often)
kind: first-party lab API
sources:
  - https://platform.kimi.ai/docs/platform-changelog.md (read 2027-01-01)
  - https://platform.kimi.ai/docs/models.md (read 2027-01-01)
  - https://platform.kimi.ai/docs/overview
  - https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart (read 2026-10-28)
  - https://platform.kimi.ai/docs/models (read 2026-10-28)
  - https://platform.kimi.ai/docs/api/models-overview (read 2026-10-28)
  - https://platform.kimi.ai/docs/guide/kimi-k3-quickstart
  - https://platform.kimi.ai/docs/pricing/limits
  - https://platform.kimi.ai/docs/pricing/chat (read 2026-12-26)
  - https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart (read 2026-12-26)
  - https://platform.kimi.ai/docs/guide/zero-data-retention
  - https://platform.kimi.ai/docs/agreement/modeluse
  - https://www.kimi.com/help/kimi-api/api-data-security
  - https://platform.kimi.ai/docs/models.md (read 2026-12-22)
  - https://platform.kimi.ai/docs/guide/use-dynamic-tool-loading.md (read 2026-12-22)
  - https://platform.kimi.ai/docs/guide/context-caching.md (read 2026-12-22)
  - https://platform.kimi.ai/docs/api/chat.md (read 2026-12-22)
  - https://platform.kimi.ai/docs/api/responses.md (read 2026-12-22)
  - https://platform.kimi.ai/docs/api/messages.md (read 2026-12-22)
---

# Moonshot (Kimi) API

first-party lab API

Moonshot AI trains the Kimi models and sells them through the Kimi Open Platform (platform.kimi.ai, also reached as platform.moonshot.ai), with a base URL of `https://api.moonshot.ai/v1`. The API speaks the OpenAI format and the Anthropic Messages format, and the K3 page describes K3 as an open-source model. The Terms of Service name Moonshot AI PTE. LTD. as the contracting party, and the company's consumer product, Kimi, is a separate service with its own terms. [overview, terms]

## Models offered

**Catalogue [as-of 2026-10-28].** The model list adds K3.1 Pro and Highspeed ahead of K3, K2.7 Code and K2.6. The new API ids are `kimi-k3.1-pro` and `kimi-k3.1-pro-highspeed`. L [k31-models].

| Model file | API id | Note |
| --- | --- | --- |
| [Kimi K3.1 Pro](../models/moonshot/kimi-k3.1-pro.md) | `kimi-k3.1-pro` | Current general generation |
| [Kimi K3.1 Pro Highspeed](../models/moonshot/kimi-k3.1-pro-highspeed.md) | `kimi-k3.1-pro-highspeed` | Faster serving variant; maker equivalence claim |
| [Kimi K3.2 Flash](../models/moonshot/kimi-k3.2-flash.md) | `kimi-k3.2-flash` | [as-of 2027-01-01] Served by this API; the account needs a balance [refresh-jan1-4] |
| [Kimi K3](../models/moonshot/kimi-k3.md) | `kimi-k3` | 1M context; thinking always on |
| [Kimi K2.7 Code](../models/moonshot/kimi-k2.7-code.md) | `kimi-k2.7-code` | 256K context; deprecated [as-of 2026-12-22] |

[as-of 2026-12-22] The model list labels `kimi-k2.7-code`, `kimi-k2.7-code-highspeed` and `kimi-k2.6` deprecated. It keeps
access for accounts registered before November 1. The pricing page starts the block on new accounts on October 31, 2026, so
the exact cutoff day is UNVERIFIED. The pricing page plans to end K2-series service late in December 2026 and names no
day. [models-1222, pricing-1222] [as-of 2027-01-01] The period has passed and the pages still show the plan. Whether
requests to these ids work is UNVERIFIED. Moonshot points these users to K3.1 Pro. L [refresh-jan1-24]

Kimi K2.6 has no standalone file under the two-generation policy. The maker README lists a `kimi-k2.7-code-highspeed` id as the same model served faster, and records retirements: the `kimi-k2` series on 2026-05-25 and `kimi-k2.5` and `moonshot-v1` on 2026-08-31, now returning 404. The lineage is in the [maker README](../models/moonshot/README.md). [overview]

## API surface

- **Protocols.** OpenAI Chat Completions at `https://api.moonshot.ai/v1`, a Responses API option and an Anthropic Messages-compatible interface; the maker README places the Anthropic format at `/anthropic`. [as-of 2026-12-22] The `kimi-k2.7-code`, `kimi-k2.7-code-highspeed` and `kimi-k2.6` ids appear in the Chat Completions reference only; the Responses and Messages references list K3 and K3.1 ids. [chat-1222, responses-1222, messages-1222] The overview asks for the OpenAI SDK 1.0.0 or later in Python and Node.js. The OpenAI SDK needs `extra_body` for Kimi's own `thinking` field (maker README). [overview]
- **Auth.** An API key, read in the examples from `MOONSHOT_API_KEY`. Access to K3 needs a first top-up of at least $1. [overview, k3]
- **SDKs.** No Moonshot SDK was found in the pages read; the OpenAI and Anthropic SDKs are the documented route. [overview]
- **Model ids.** Lower-case with a dot or hyphen as the product names them (`kimi-k3`, `kimi-k2.7-code`); Claude Code reaches K3 through an alias `kimi-k3[1m]` on the Anthropic endpoint (maker README). [overview]

## Feature parity

First-party. Details from the K3 page unless noted. [k3]

- **Reasoning and effort.** K3 always thinks and takes a `reasoning_effort` of `low`, `high` or `max`. Temperature (1.0), `top_p` (0.95), `n` (1) and the penalty parameters (0) are fixed and cannot be changed. [k3]
- **Tools.** Custom tools, dynamic tool loading and `tool_choice: "required"` on K3. [as-of 2026-12-22] The dynamic-loading
  recipe is for Chat Completions, on K3 and later. `tool_choice` differs by endpoint. Dynamic loading on Responses and
  Messages is UNVERIFIED (see the [maker README](../models/moonshot/README.md#api-surface)). [dynamic-1222] Official tools come from a Formula `/tools` endpoint whose definitions go into the `tools` field, and the K3 page says the older search feature is undergoing a revision and advises against production use of it for now; the maker README adds a web-search API launched in September 2026. [k3]
- **Structured output.** JSON Schema with strict mode on K3; JSON mode generally. [k3, overview]
- **Caching.** Automatic context caching on K3 (and K3.1 [as-of 2026-12-22] [pricing-1222]) with a 5-minute or 1-hour lifetime; K2 models use a simpler hit and miss rate. [pricing, k3] [as-of 2026-12-22] The lifetime is chosen when an entry is first written. A hit renews the entry for that same duration, and a different lifetime applies only after the entry expires. Regular input, cache reads and cache writes are separate portions of the input, each with its own price; do not add the write price on top of all input. [cache-1222]
- **Batch [as-of 2026-11-03].** Batch costs 60 percent of standard model prices for `kimi-k3.1-pro`, `kimi-k3`, `kimi-k2.7-code` and `kimi-k2.6`. K3 and K3.1 Pro also incur cache-write charges; K2 models do not support cache writes. Cache hits are best effort, not guaranteed. The page does not list the Highspeed variant. L, <https://platform.kimi.ai/docs/pricing/batch>, read 2026-11-03.
- **Long context.** 1,048,576 tokens on K3; `max_completion_tokens` defaults to 131,072 and can reach 1,048,576. [k3]
- **Vision.** Base64 images and video uploads; no public URLs. [k3]
- **Streaming.** Supported. [overview]
- **Partial mode.** A final assistant message with `partial=True` carries a prefix that the model continues. [k3]

## Pricing

[as-of 2026-12-22] Per million tokens, K3.1 Pro is $2 input, $10 output, $0.20 cached, with cache writes at $2 (5
minutes) and $4 (1 hour); Highspeed is $4, $20, $0.20, $4 and $8. [pricing-1222]

[as-of 2026-12-26] The price table also has K3.2 Flash: $0.30 input, $1.20 output, $0.006 cached, with cache writes at $0.30 (5
minutes) and $0.60 (1 hour). [pricing-1226] [as-of 2027-01-01] Self-service
access is open to an account with a balance. [refresh-jan1-4]

Per token, with a rate for output and a rate for each portion of input: regular input (cache miss), cache hit and, on the K3 series [as-of 2026-12-22] [pricing-1222], cache write (5-minute or 1-hour). [cache-1222] The pricing page read on 2026-10-03 names no long-context surcharge, free-credit tier or tool price, and says file extraction and storage are temporarily free while extracted content still counts as tokens. Access starts with a $1 minimum top-up, and a $5 cumulative recharge brings a $5 voucher. Per-model prices are in the model files. [pricing, limits, k3]

## Limits and data

- **Rate limits.** Tiers follow cumulative recharge, from Tier 0 ($1) to Tier 5 ($3,000). Five dimensions: concurrency (1 to 100 by tier), requests per minute, tokens per minute, tokens per day and a separate web-search queries-per-second quota. Tier 0 is 1 concurrent request, 3 requests and 500,000 tokens a minute and 1.5 million tokens a day; Tier 5 is 100, 300 requests, 5 million tokens a minute and unlimited daily tokens. The page names no process for raising limits other than recharging. [limits]
- **Regions.** One global host (`api.moonshot.ai`); no regional endpoints were found in the pages read. The maker README notes that Amazon Bedrock hosts K3 with cross-Region profiles. [overview]
- **Retention and training.** The sources disagree. The platform's data-security help page (in Chinese) says API inputs and outputs are not used to train or improve Kimi models and serve only the current request, while the Terms of Service say Moonshot may use Content to provide, maintain, develop and improve the services unless otherwise agreed in writing, and point customers who want training restrictions to enterprise arrangements or separate written agreements. Zero Data Retention is for enterprise customers, by request through sales: content is deleted once the response is returned and is not used for training, and it excludes images and videos from direct file uploads, operational data such as security logs and billing, and third-party models, connectors and plugins; safety review still applies, and abuse can end the ZDR service. [datasecurity, terms, zdr]

### K3.1 route limits [as-of 2026-10-28]

Both K3.1 variants use K3's fixed sampling and `low`/`high`/`max` effort rules. The full assistant message must survive tool continuations. [as-of 2026-12-22] The pricing page gives direct prices (see Pricing), and both K3.1 cards carry them. [pricing-1222] Account access, billing and live behavior were not tested. L [k31-parameters] [k31-guide]; route sources are in the model cards.

## Notes for agents and harnesses

- **Sampling is fixed.** K3 and both K3.1 variants reject non-fixed sampling values; the parameter reference says to omit these fields. L [k31-parameters] [as-of 2026-10-28]. [k3]
- **Effort mapping.** Three levels (`low`, `high`, `max`) and thinking cannot be switched off on K3, so a "no reasoning" setting has no equivalent. [k3]
- **Training terms conflict.** The Terms of Service and the data-security help page say different things about default use of API content; only the enterprise arrangement is stated to restrict it. [terms, datasecurity]
- **Rate limits start very low.** Tier 0 allows one concurrent request and 3 requests a minute, so a fresh account cannot run parallel agents until it is recharged. [limits]
- **Images by upload only.** K3 takes base64 or uploaded images and video, not public URLs. [k3]
- **Anthropic-format clients.** The `kimi-k3[1m]` alias exists for Claude Code, so a client that appends a context suffix works against the Anthropic endpoint (maker README).
- **Retired ids return 404.** Pipelines that still name `kimi-k2` or `moonshot-v1` ids fail. (Maker README.)

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| overview | https://platform.kimi.ai/docs/overview | L | 2026-10-03 |
| k3 | https://platform.kimi.ai/docs/guide/kimi-k3-quickstart | L | 2026-10-03 |
| limits | https://platform.kimi.ai/docs/pricing/limits | L | 2026-10-03 |
| pricing | https://platform.kimi.ai/docs/pricing/chat | L | 2026-10-03 |
| zdr | https://platform.kimi.ai/docs/guide/zero-data-retention | L | 2026-10-03 |
| terms | https://platform.kimi.ai/docs/agreement/modeluse | L | 2026-10-03 |
| datasecurity | https://www.kimi.com/help/kimi-api/api-data-security | L | 2026-10-03 |

- [k31-guide] <https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart> (L), read 2026-10-28.
- [k31-models] <https://platform.kimi.ai/docs/models> (L), read 2026-10-28.
- [k31-parameters] <https://platform.kimi.ai/docs/api/models-overview> (L), read 2026-10-28.
- [models-1222] <https://platform.kimi.ai/docs/models.md> (L), read 2026-12-22.
- [dynamic-1222] <https://platform.kimi.ai/docs/guide/use-dynamic-tool-loading.md> (L), read 2026-12-22.
- [pricing-1222] <https://platform.kimi.ai/docs/pricing/chat> (L), read 2026-12-22.
- [cache-1222] <https://platform.kimi.ai/docs/guide/context-caching.md> (L), read 2026-12-22.
- [chat-1222] <https://platform.kimi.ai/docs/api/chat.md> (L), read 2026-12-22.
- [responses-1222] <https://platform.kimi.ai/docs/api/responses.md> (L), read 2026-12-22.
- [messages-1222] <https://platform.kimi.ai/docs/api/messages.md> (L), read 2026-12-22.
- [flash-1226] <https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart> (L), read 2026-12-26.
- [pricing-1226] <https://platform.kimi.ai/docs/pricing/chat> (L), read 2026-12-26.
