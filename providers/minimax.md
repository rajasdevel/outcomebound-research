---
last_checked: 2026-10-03
volatility: VOLATILE (a provider's catalogue, prices, limits and feature support change often)
kind: first-party lab API
sources:
  - https://platform.minimax.io/docs/guides/text-models-matrix.md (read 2026-12-22)
  - https://platform.minimax.io/docs/guides/text-generation
  - https://platform.minimax.io/docs/guides/models-intro
  - https://platform.minimax.io/docs/guides/pricing-paygo
  - https://platform.minimax.io/docs/guides/rate-limits
  - https://www.minimax.io/privacy-policy-v2.html
  - https://platform.minimax.io/protocol/privacy-policy
  - https://platform.minimax.io/docs/faq/models (read 2026-10-31)
  - https://www.minimax.io/blog/minimax-m31f (read 2026-10-31)
  - https://platform.minimax.io/docs/api-reference/text-openai-api (read 2026-10-31)
  - https://platform.minimax.io/docs/guides/text-generation.md (read 2026-12-22)
  - https://platform.minimax.io/docs/api-reference/text-anthropic-api.md (read 2026-12-22)
  - https://platform.minimax.io/docs/api-reference/responses-create.md (read 2026-12-22)
  - https://platform.minimax.io/docs/guides/models-intro.md (read 2026-12-22)
  - https://platform.minimax.io/docs/faq/models.md (read 2026-12-22)
  - https://platform.minimax.io/docs/pricing/overview.md (read 2026-12-22)
  - https://platform.minimax.io/docs/guides/rate-limits.md (read 2026-12-22)
  - https://platform.minimax.io/docs/api-reference/text-prompt-caching.md (read 2026-12-22)
  - https://platform.minimax.io/docs/release-notes/models.md (read 2026-12-22)
---

# MiniMax API

**US hosting [as-of 2026-12-20].** MiniMax lists `MiniMax-M4` and
`MiniMax-M4-Highspeed` on the pay-as-you-go partner endpoint `api-us.minimax.io`.
It says decryption and inference stay in the US and zero data retention is on by
default for this endpoint. [Model matrix](https://platform.minimax.io/docs/guides/text-models-matrix.md) (L, read 2026-12-20).

first-party lab API

MiniMax trains the MiniMax-M language models and the company's video, speech, image and music models, and sells them through the MiniMax Open Platform (platform.minimax.io, API host `api.minimax.io`). The language models are served over an Anthropic-compatible endpoint, which the company recommends, and an OpenAI-compatible one. [as-of 2026-10-31] M3.1 Flash, which replaced the M Plan-only M3.1 Flash Preview on 2026-10-19, is on pay-as-you-go as well as M Plan. [text-1031, launch]

## Models offered

[as-of 2026-12-22] The model list names `MiniMax-M4`, `MiniMax-M4-Highspeed` (both also on US hosting by partners),
`MiniMax-M3.1-Flash`, `MiniMax-M3` and the third-party `DeepSeek-Flash`. The models overview puts M3 under legacy
models. The M2.x models and M2-her are listed as retired. [model-list-1222, models-1222] Other models are video, speech,
image and music; the paid music APIs have been closed to new users since 2026-08-20 and the free music APIs are retired.
[model-list-1222]

| Model file | API id | Note |
| --- | --- | --- |
| [MiniMax-M4](../models/minimax/MiniMax-M4.md) | `MiniMax-M4` | [as-of 2026-12-22] 1M context; released 2026-12-03 [release-1222] |
| [MiniMax-M4-Highspeed](../models/minimax/MiniMax-M4-Highspeed.md) | `MiniMax-M4-Highspeed` | [as-of 2026-12-22] the same performance as M4 and about 2 to 3 times the output speed, by MiniMax's claim; pay-as-you-go only [model-list-1222] |
| [MiniMax-M3.1-Flash](../models/minimax/MiniMax-M3.1-Flash.md) | `MiniMax-M3.1-Flash` | 1M context; pay-as-you-go, M Plan and MiniMax Code; the retired preview id is served by this model |
| [MiniMax-M3](../models/minimax/MiniMax-M3.md) | `MiniMax-M3` | 1M context; pay-as-you-go |
| [MiniMax-M2.7](https://github.com/rajasdevel/outcomebound-research/blob/6ebf4b829a0740d2ddec3e2248df950949a7cd4e/models/minimax/MiniMax-M2.7.md) | `MiniMax-M2.7`, `MiniMax-M2.7-highspeed` | 204,800 context; retired [as-of 2026-12-22] |

Ids are mixed case. The lineage is in the [maker README](../models/minimax/README.md). [models-intro]

## API surface

- **Protocols.** Anthropic Messages at `https://api.minimax.io/anthropic` (recommended because it carries thinking blocks and interleaved thinking, per the text-generation page) and OpenAI Chat Completions at `https://api.minimax.io/v1`; both serve the same models. The maker README records an OpenAI Responses endpoint on the same host and a China endpoint, `api.minimax.cn`, that the tool-use guide named; the page that now answers at that guide's URL does not [as-of 2026-12-22]. [text, text-1222]
- **Auth.** A key from the console; pay-as-you-go uses an Open Platform API key and M Plan a Subscription Key; US hosting takes only the former. [as-of 2026-12-22] [text-1222]
- **SDKs.** The documented clients are the Anthropic and OpenAI SDKs; no MiniMax SDK was found in the pages read. [text]
- **Token counting.** `POST /anthropic/v1/messages/count_tokens` [as-of 2026-12-22]. [anthropic-1222]
- **Model ids.** Capitalised `MiniMax-` names with the version, and a `-Highspeed` suffix for the faster build of M4 [as-of 2026-12-22] (`-highspeed` on the retired M2.x ids). [text-1222]

## Feature parity

First-party; the field-by-field reference is in the maker README. What the pages read establish: [text, pricing]

- **Reasoning and effort.** [as-of 2026-12-22] M4, M4 Highspeed and M3.1 Flash always think, reject a request that
  disables thinking and take an `effort` of `low`, `medium`, `high`, `xhigh` or `max`, defaulting to `max`. M3 can turn
  thinking off and has no depth tuning. [matrix-1222, anthropic-1222]
- **Tools.** Supported on both protocols. [as-of 2026-12-22] The Anthropic and Responses references accept only `tool_choice: auto`. [anthropic-1222, resp-1222]
- **Structured output.** Not covered by the pages read.
- **Caching.** Automatic prefix caching, plus explicit `cache_control` on the Anthropic endpoint (maker README). An earlier reading gave a 512-token minimum; the caching page read [as-of 2026-12-22] states none. [cache-1222]
- **Batch.** Not found in the pages read.
- **Priority.** A `priority` service tier costs 1.5 times standard. [pricing] [as-of 2026-12-22] Only M3 among MiniMax's models supports it. [matrix-1222]
- **Sampling.** [as-of 2026-10-31] On M3.1 Flash and M3 (and M4 and M4 Highspeed [as-of 2026-12-22] [matrix-1222]), `temperature` and `top_p` have no effect; the models always use 1 and 0.95. [openai-ref-1031]
- **Long context.** 1M tokens on M4, M4 Highspeed, M3.1 Flash and M3 [as-of 2026-12-22]. [matrix-1222]
- **Vision.** Text, image and video input on M4, M4 Highspeed, M3.1 Flash and M3 [as-of 2026-12-22] [matrix-1222]. The models page calls M3 and M3.1 Flash multimodal, and the text-generation page lists text, image and video input for M3.1 Flash [as-of 2026-10-31]; the maker README records no image input on M2.x and no audio input. [models-intro, text]
- **Streaming.** Supported on both protocols (maker README).
- **Ignored fields.** On the Anthropic endpoint `top_k`, `stop_sequences`, `mcp_servers`, `context_management` and `container`; on the OpenAI endpoint the penalties and `logit_bias` (maker README).

## Pricing

[as-of 2026-12-22] Pay-as-you-go, per million tokens (input, output, cache read): M4 $0.80, $3.10, $0.05 ($1.20, $4.65, $0.075 on US
hosting); M4 Highspeed $1.60, $6.20, $0.10 ($2.40, $9.30, $0.15 on US hosting). [pricing-1222]

Per token on pay-as-you-go with separate rates by model and context band: M3 lists $0.30 per million input tokens up to 512k and $0.60 above, with output from $1.20 to $2.40 and cache reads from $0.06 to $0.12, all shown after a "Permanent 50% off" discount. [as-of 2026-10-31] M3.1 Flash lists a flat $0.15 input, $0.60 output and $0.015 cache read, with no context band; the page no longer lists M2.7, M2.5 or M2.1. The priority tier, on M3, multiplies rates by 1.5. Other services bill separately: web search at $0.01 per request, speech recognition at $0.38 per hour, text-to-speech from $60 to $100 per million characters, image generation per image and video from $0.08 to $0.13 per second. Per-model prices are in the model files. [pricing, pricing-1031, models-intro]

## Limits and data

- **Rate limits.** Requests and tokens per minute (input and output combined). [as-of 2026-12-22] One cell of 200
  requests and 10 million tokens a minute spans M4, M4 Highspeed, their US routes, M3.1 Flash, M3 and `DeepSeek-Flash`;
  sharing is not stated. Speech synthesis is at 60 requests a minute and voice design at 20; video is 20 to 300. The page
  offers a business-team email for higher limits. [limits-1222]
- **Regions.** The international host `api.minimax.io`; the maker README records a China host, `api.minimax.cn`, from an earlier reading. [as-of 2026-12-22] `api-us.minimax.io` serves M4 and M4 Highspeed by partners, with decryption and inference in the US. [matrix-1222]
- **Retention and training.** The MiniMax API Privacy Policy (effective 2026-03-30, read in a browser because it renders by script) names Nanonoble Pte. Ltd. in Singapore as controller and says the personal data it covers is stored in a US data centre. It sets no fixed retention period (data is kept as long as needed or permitted by law) and says personal data is not used for training to profile or target consumers; it does not say whether API inputs and outputs are used to train models. [privacy, api-privacy] [as-of 2026-12-22] Zero data retention is on by default for the US-hosting endpoint; no such option was found for `api.minimax.io`. [matrix-1222]

## Notes for agents and harnesses

- **Anthropic endpoint for thinking.** MiniMax recommends it because it returns thinking blocks and interleaved thinking, and the full history, thinking included, must be kept across tool turns (maker README). [text]
- **Thinking switches differ by model.** [as-of 2026-12-22] `disabled` is an error on M4, M4 Highspeed and M3.1 Flash
  and turns thinking off on M3; a harness that sends one setting to all of them gets two behaviours. [anthropic-1222]
- **Effort.** [as-of 2026-12-22] M4, M4 Highspeed and M3.1 Flash take five effort levels (`max` by default; `none` is
  not supported); M3 has no depth tuning. [matrix-1222]
- **Token limits include thinking.** A small `max_tokens` can end a reply with no text (maker README).
- **Plan keys differ.** The maker README records that a Subscription Key does not work as an Open Platform key, so a deployment that uses both plan-only and pay-as-you-go models holds two keys.
- **Training use of API content is unstated.** The API privacy policy covers personal data and gives no rule for training on prompts and outputs, and no zero-retention option was found [api-privacy] except the US-hosting default [as-of 2026-12-22] [matrix-1222].
- **M2.7 is retired.** [as-of 2026-12-22] The model list marks it retired; its retirement notice says that pay-as-you-go requests
  stop working from 2026-11-18 and that plan requests under the old name go to M3.1 Flash, so a harness that pins M2.7 on a
  plan gets a different model. [model-list-1222]

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| text | https://platform.minimax.io/docs/guides/text-generation | L | 2026-10-03 |
| models-intro | https://platform.minimax.io/docs/guides/models-intro | L | 2026-10-03 |
| pricing | https://platform.minimax.io/docs/guides/pricing-paygo | L | 2026-10-03 |
| limits | https://platform.minimax.io/docs/guides/rate-limits | L | 2026-10-03 |
| privacy | https://www.minimax.io/privacy-policy-v2.html | L | 2026-10-03 |
| api-privacy | https://platform.minimax.io/protocol/privacy-policy | L | 2026-10-03 |
| text-1031 | https://platform.minimax.io/docs/guides/text-generation | L | 2026-10-31 |
| pricing-1031 | https://platform.minimax.io/docs/guides/pricing-paygo | L | 2026-10-31 |
| limits-1031 | https://platform.minimax.io/docs/guides/rate-limits | L | 2026-10-31 |
| model-list | https://platform.minimax.io/docs/faq/models | L | 2026-10-31 |
| launch | https://www.minimax.io/blog/minimax-m31f | L | 2026-10-31 |
| openai-ref-1031 | https://platform.minimax.io/docs/api-reference/text-openai-api | L | 2026-10-31 |
| text-1222 | https://platform.minimax.io/docs/guides/text-generation.md | L | 2026-12-22 |
| anthropic-1222 | https://platform.minimax.io/docs/api-reference/text-anthropic-api.md | L | 2026-12-22 |
| resp-1222 | https://platform.minimax.io/docs/api-reference/responses-create.md | L | 2026-12-22 |
| matrix-1222 | https://platform.minimax.io/docs/guides/text-models-matrix.md | L | 2026-12-22 |
| models-1222 | https://platform.minimax.io/docs/guides/models-intro.md | L | 2026-12-22 |
| model-list-1222 | https://platform.minimax.io/docs/faq/models.md | L | 2026-12-22 |
| pricing-1222 | https://platform.minimax.io/docs/pricing/overview.md | L | 2026-12-22 |
| limits-1222 | https://platform.minimax.io/docs/guides/rate-limits.md | L | 2026-12-22 |
| cache-1222 | https://platform.minimax.io/docs/api-reference/text-prompt-caching.md | L | 2026-12-22 |
| release-1222 | https://platform.minimax.io/docs/release-notes/models.md | L | 2026-12-22 |
