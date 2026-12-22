---
last_checked: 2026-10-03
volatility: VOLATILE (a provider's catalogue, prices, limits and feature support change often)
kind: first-party lab API
sources:
  - https://dev.meta.ai/docs/pricing-rate-limits (read 2026-12-20)
  - https://dev.meta.ai/docs
  - https://dev.meta.ai/docs/models
  - https://dev.meta.ai/docs/pricing-rate-limits
  - https://letsdatascience.com/news/meta-unveils-muse-spark-11-opens-developer-preview-4e60d164
  - https://dev.meta.ai/docs/models (read 2026-10-31)
  - https://dev.meta.ai/docs/pricing-rate-limits (read 2026-10-31)
  - https://dev.meta.ai/models/muse-wonder (read 2026-10-31)
  - https://dev.meta.ai/docs/muse-spark-open (read 2026-10-31)
  - https://dev.meta.ai/docs/muse-code/subscriptions (read 2026-10-31)
  - https://dev.meta.ai/docs/models (read 2026-12-22)
  - https://dev.meta.ai/docs/pricing-rate-limits (read 2026-12-22)
  - https://dev.meta.ai/docs/reasoning (read 2026-12-22)
  - https://dev.meta.ai/docs/muse-ember (read 2026-12-22)
  - https://dev.meta.ai/docs/media-understanding (read 2026-12-22)
  - https://dev.meta.ai/docs/structured-output (read 2026-12-22)
  - https://dev.meta.ai/docs/code-execution (read 2026-12-22)
  - https://dev.meta.ai/docs/muse-realtime-voice (read 2026-12-22)
  - https://dev.meta.ai/docs/muse-glimmer (read 2026-12-22)
  - https://dev.meta.ai/docs/protocols/messages (read 2026-12-22)
  - https://dev.meta.ai/docs/coding-agents (read 2026-12-22)
---

# Meta API

**API access [as-of 2026-12-20].** Meta removed `muse-spark-1.2-contributor` and
`muse-spark-1.3-contributor` from Model API and Muse Code pay-as-you-go on 2026-12-16.
Those requests fail. Use `muse-spark-1.2` or `muse-spark-1.3` in Standard mode.
Contributor mode remains available with a Muse Code subscription. [Meta pricing](https://dev.meta.ai/docs/pricing-rate-limits) (L, read 2026-12-20).

first-party lab API

Meta trains the Muse models and sells the hosted ones through the Meta Model API: developer site dev.meta.ai, base URL `https://api.meta.ai/v1`, opened as a developer preview in July 2026 according to a press report. The same API also serves image, video, speech and segmentation models. Muse Glimmer, the open-weight Muse model, is not served by this API; Meta's docs describe it as something you self-host. Meta's earlier Llama models are not part of this API and are out of scope for this library. [docs, models-1222]

## Models offered

[as-of 2026-12-22] The models page names nine lines. On the API: Muse Wonder (`muse-wonder-1.0`, Meta's most capable model, a preview), Muse Spark (versions 1.3, 1.2 and 1.1, with 1.3 recommended), Muse Ember (`muse-ember-1.1`, recommended, and `muse-ember-1.0`, both in Standard mode only), Muse Image (`muse-image-2.0` and `muse-image-1.0`), Muse Video (`muse-video-2.0`), Muse Voice Transcribe (`muse-voice-transcribe-1.0`, speech to text), Muse Realtime Voice (`muse-realtime-voice-1.0`, speech to speech) and SAM 3.1 (segmentation). The three reasoning lines (Wonder, Spark, Ember) take text, image, video, audio and PDF input, give text, and have a 1,048,576-token context; Meta warns that audio quality may be degraded on Muse Spark 1.3. Not on the API: Muse Spark Open (self-hosted or through outside providers), Muse Glimmer (self-hosted) and Muse Wonder Full (Muse Code only). Meta says availability can vary by country. A `GET /v1/models` call lists what the key can use. [models-1222, media]

| Model file | API id | Note |
| --- | --- | --- |
| [Muse Wonder](../models/meta/muse-wonder-1.0.md) | `muse-wonder-1.0` | preview; Standard mode only; no `-contributor` id |
| [Muse Wonder Full](../models/meta/muse-wonder-full-1.0.md) | none on the API | Muse Code Power Usage and Maximum Usage plans only |
| [Muse Spark 1.3](../models/meta/muse-spark-1.3.md) | `muse-spark-1.3` | Standard mode |
| [Muse Spark 1.2](../models/meta/muse-spark-1.2.md) | `muse-spark-1.2` | previous generation |
| [Muse Ember 1.1](../models/meta/muse-ember-1.1.md) | `muse-ember-1.1` | Standard mode; priced per token |
| [Muse Realtime Voice](../models/meta/muse-realtime-voice-1.0.md) | `muse-realtime-voice-1.0` | WebSocket; priced per session minute |
| [Muse Spark Open](../models/meta/muse-spark-open.md) | none | open weights (816B, 42B active); self-hosted or through outside providers |
| [Muse Glimmer 1.5 30B](../models/meta/muse-glimmer-1.5-30b.md) | none | open weights, self-hosted |
| [Muse Glimmer 30B](../models/meta/muse-glimmer-30b.md) | none | version 1.0, previous; open weights, self-hosted |

Muse Spark 1.1 and `muse-ember-1.0` are still listed on the models page and have no file here. The [maker README](../models/meta/README.md) has the lineage and records that Meta publishes no retirement date for Muse Spark 1.2 or 1.1. [models-1222]

## API surface

- **Protocols.** For the text reasoning models, three, per the overview: the Responses API at `https://api.meta.ai/v1` (recommended for agentic, multi-step work), an OpenAI-compatible Chat Completions endpoint and an Anthropic-compatible Messages API; the maker README records the Messages base as `https://api.meta.ai`. Muse Realtime Voice uses a WebSocket at `wss://api.meta.ai/v1/voice/realtime` instead [as-of 2026-12-22]. [docs, voice]
- **Auth.** A bearer token, kept in `MODEL_API_KEY`, sent to the base URL. The Realtime Voice socket takes the bare key inside its first message [as-of 2026-12-22]. [docs, voice]
- **SDKs.** The overview calls the API drop-in compatible with the OpenAI SDK, the Anthropic SDK and OpenAI-compatible agent CLIs; no Meta SDK was found. Meta also ships Muse Code, a terminal and CI coding agent built for Muse Spark. [docs]
- **Model ids.** Lower-case line name plus version, such as `muse-spark-1.3` or `muse-ember-1.1`; the former `-contributor` suffix is gone. [models-1222, maker README]
- **Compatibility limits.** The maker README records, for the Messages surface, that `thinking: disabled` returns 400, that `top_k`, `stop_sequences`, `container` and `inference_geo` return 400, that a named `tool_choice` is rejected, and that the surface is stateless.

## Feature parity

First-party, so the points are what the Meta API itself provides; the field-level detail is in the maker README. [docs, pricing]

- **Reasoning and effort [as-of 2026-12-22].** On Responses (`reasoning.effort`) and Chat Completions (`reasoning_effort`): levels `minimal` to `xhigh`, plus `max` for Muse Wonder, Muse Spark 1.3 and both Muse Ember versions; `none` returns HTTP 400 [reasoning]. On Messages (`thinking` with an optional `output_config.effort`) the guide lists only `low`, `medium`, `high` and `xhigh`; `thinking: {type: "disabled"}` returns HTTP 400, and `budget_tokens` is accepted but not turned into an effort [messages]. With no level set, Wonder and Ember run at `max` and every Spark version at `high` [as-of 2026-12-22] (maker README). [reasoning]
- **Tools.** Function tools, custom tools and a `web_search` grounding tool on Responses, with `tool_choice` limited to `auto` on Responses and Chat Completions (maker README). Web search grounding costs $2.50 per 1,000 queries. A `code_interpreter` tool on Responses runs code free of charge in a pilot until 2027-01-15 23:59 UTC [as-of 2026-12-22]. Realtime Voice reaches tools only through delegation. [pricing-1222, voice]
- **Structured output.** On the text reasoning models, `response_format` of type `json_schema` (Chat Completions), `text.format` (Responses) or `output_config.format` (Messages) [as-of 2026-12-22]. The Realtime Voice guide documents no such mode. [structured, voice, messages]
- **Caching.** Prefix caching is automatic, with a cached-input rate on the hosted text models. [pricing-1222]
- **Batch.** Not found in the pages read.
- **Long context.** 1,048,576 tokens on Wonder, Spark and Ember. Maximum output is 524,288 tokens on Muse Ember; for Muse Spark 1.3 the coding-agent page declares 131,072 [as-of 2026-12-22]. Only `muse-ember-1.0` charges more for long input. [ember, coding, pricing-1222]
- **Vision.** Image, video and PDF input on Muse Wonder, Muse Spark and Muse Ember (and audio, with the qualifier for Spark 1.3 above), with separate image and video generators. [models-1222]
- **Streaming.** Streaming tool-call arguments through the three protocols. [docs]

## Pricing

[as-of 2026-12-22] Pay-as-you-go prices in USD. The API has Standard mode only. [pricing-1222]

| Model | Input | Cached input | Output | Unit |
| --- | --- | --- | --- | --- |
| `muse-wonder-1.0` | 4.00 | 0.20 | 20.00 | per million tokens |
| `muse-spark-1.3`, `1.2`, `1.1` | 1.25 | 0.15 | 4.25 | per million tokens |
| `muse-ember-1.1` | 0.07 | 0.002 | 0.35 | per million tokens, any context length |
| `muse-ember-1.0`, up to 200K input tokens | 0.10 | 0.004 | 0.50 | per million tokens |
| `muse-ember-1.0`, above 200K (whole request) | 0.30 | 0.012 | 1.50 | per million tokens |

Other models bill per unit: Muse Realtime Voice $0.02 per minute of connected session time, silence included (a delegated model's tokens and searches are billed separately); Muse Voice Transcribe $0.18 per audio hour; Muse Image $0.01 per image; Muse Video $0.08 per second generated, and per second of input video; SAM 3.1 $2.50 per 1,000 images or $0.20 per 1,000 video frames. Web search grounding adds $2.50 per 1,000 queries. Meta's injected steering tokens are not billed. [pricing-1222] Muse Wonder Full has no per-token price; it comes with the Muse Code Power Usage ($50 a month) and Maximum Usage ($200 a month) plans. [wonder-page] The former `-contributor` ids, which traded lower prices for training on the content, no longer work. A press report from the July launch said new accounts received $20 in free credit; the pricing page read does not mention credit. [pricing-1222, launch]

## Limits and data

- **Rate limits.** [as-of 2026-12-22] Per team and per model: `muse-wonder-1.0`, the Muse Spark ids and the Muse Ember ids allow 3,000 requests and 4,000,000 tokens a minute. The maximum output of a request is reserved against the token limit while it runs. Muse Image allows 150 requests a minute, Muse Video 20, background submissions 600, and Muse Voice Transcribe 256 concurrent streams and 16,000 streams an hour. The page gives no limit figure for Muse Realtime Voice. [pricing-1222]
- **Regions.** A press report on the July launch (not Meta's docs) said the preview was open to U.S. developers; the docs read on 2026-10-03 name no country restriction and call Spark, Image, Voice Transcribe and SAM production-ready, but whether access is still limited by country was not verified. No regional endpoint was found. [as-of 2026-12-22] The models page says availability can vary by country and points to a Geographic Use Policy. [launch, docs, models-1222]
- **Retention and training.** [as-of 2026-12-22] In Standard mode, the only mode on the API, content is not used to train Meta models; Contributor mode, which allows training, exists only with a Muse Code subscription. A zero data retention option exists; code execution is not available with it. The pages read do not state how long content is otherwise retained or where it is stored. [pricing-1222, code]

## Notes for agents and harnesses

- **Effort mapping.** The API reasoning page names seven values, `none` to `max`; `none` is rejected, and `max` is available on `muse-wonder-1.0`, `muse-spark-1.3`, `muse-ember-1.1` and `muse-ember-1.0` [as-of 2026-12-22]. Set the level explicitly: the default is `max` on Wonder and Ember and `high` on Spark. `max` on Muse Wonder does not select Muse Wonder Full. (Maker README.)
- **Messages-format clients.** Disabling thinking returns 400, a named `tool_choice` is rejected and `stop_sequences` return 400, so a client library that sends these by default will not run unchanged. (Maker README.)
- **Muse Code plans change the data terms too.** Muse Code subscriptions default to Contributor mode, which lets Meta train on the content sent; the setting can be turned off. [subscriptions]
- **Local alternative.** Muse Glimmer runs on your own runtime rather than this API, with the Apache-2.0 weights; version 1.5 is the recommended one, and [its file](../models/meta/muse-glimmer-1.5-30b.md) lists what each runtime supports [as-of 2026-12-22]. [glimmer] [as-of 2026-10-31] Muse Spark Open (Muse Model License) runs through SGLang, vLLM, TensorRT-LLM, llama.cpp or MLX, or through outside hosts such as Baseten, Fireworks AI, Groq, Modal, Nebius, Together AI and OpenRouter; its BF16 weights need about 2 TB of GPU memory to serve. [spark-open-docs]

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| docs | https://dev.meta.ai/docs | L | 2026-10-03 |
| models | https://dev.meta.ai/docs/models | L | 2026-10-03 |
| pricing | https://dev.meta.ai/docs/pricing-rate-limits | L | 2026-10-03 |
| launch | https://letsdatascience.com/news/meta-unveils-muse-spark-11-opens-developer-preview-4e60d164 | A | 2026-10-03 |
| models-1031 | https://dev.meta.ai/docs/models | L | 2026-10-31 |
| pricing-1031 | https://dev.meta.ai/docs/pricing-rate-limits | L | 2026-10-31 |
| wonder-page | https://dev.meta.ai/models/muse-wonder | L | 2026-10-31 |
| spark-open-docs | https://dev.meta.ai/docs/muse-spark-open | L | 2026-10-31 |
| subscriptions | https://dev.meta.ai/docs/muse-code/subscriptions | L | 2026-10-31 |
| models-1222 | https://dev.meta.ai/docs/models | L | 2026-12-22 |
| pricing-1222 | https://dev.meta.ai/docs/pricing-rate-limits | L | 2026-12-22 |
| reasoning | https://dev.meta.ai/docs/reasoning | L | 2026-12-22 |
| ember | https://dev.meta.ai/docs/muse-ember | L | 2026-12-22 |
| media | https://dev.meta.ai/docs/media-understanding | L | 2026-12-22 |
| structured | https://dev.meta.ai/docs/structured-output | L | 2026-12-22 |
| code | https://dev.meta.ai/docs/code-execution | L | 2026-12-22 |
| voice | https://dev.meta.ai/docs/muse-realtime-voice | L | 2026-12-22 |
| glimmer | https://dev.meta.ai/docs/muse-glimmer | L | 2026-12-22 |
| messages | https://dev.meta.ai/docs/protocols/messages | L | 2026-12-22 |
| coding | https://dev.meta.ai/docs/coding-agents | L | 2026-12-22 |
