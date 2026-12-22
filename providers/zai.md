---
last_checked: 2026-10-03
volatility: VOLATILE (a provider's catalogue, prices, limits and feature support change often)
kind: first-party lab API
sources:
  - https://docs.z.ai/guides/llm/glm-5.4 (read 2026-12-07)
  - https://docs.z.ai/guides/overview/migrate-to-glm-new.md (read 2026-12-07)
  - https://docs.z.ai/guides/overview/overview
  - https://docs.z.ai/guides/overview/pricing
  - https://docs.z.ai/guides/llm/glm-5.3.md
  - https://docs.z.ai/api-reference/llm/chat-completion.md
  - https://docs.z.ai/guides/capabilities/struct-output.md
  - https://docs.z.ai/legal-agreement/privacy-policy.md
  - https://docs.z.ai/llms.txt
  - https://docs.z.ai/guides/llm/glm-5.4 (read 2026-12-22)
  - https://docs.z.ai/guides/overview/migrate-to-glm-new.md (read 2026-12-22)
  - https://docs.z.ai/api-reference/llm/chat-completion (read 2026-12-22)
  - https://docs.z.ai/guides/capabilities/thinking (read 2026-12-22)
  - https://docs.z.ai/guides/capabilities/thinking-mode (read 2026-12-22)
  - https://docs.z.ai/guides/overview/pricing (read 2026-12-22)
  - https://docs.z.ai/devpack/overview (read 2026-12-22)
  - https://docs.z.ai/devpack/latest-model (read 2026-12-22)
  - https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-zai-glm-5-4.html (read 2026-12-22)
---

# Z.ai (Zhipu) API

first-party lab API

Zhipu AI, trading under the name Z.ai, trains the GLM models and sells them through its own platform (z.ai, API at `https://api.z.ai/api`). The platform serves text, vision, speech, image and video models over three request protocols, and sells a separate GLM Coding Plan subscription for coding tools alongside pay-as-you-go API access. The privacy policy says its group companies and service providers are typically located in Singapore, where the services are generally provided. [models, privacy, glm53]

## Models offered

The October 3 overview named GLM-5.3 as the flagship (1M-token context, 128K output) and GLM-5.3-Flash (a native multimodal model) with a faster GLM-5.3-FlashX at about 200 tokens a second. It also listed GLM-5.2 (1M), GLM-5.1, GLM-5, GLM-4.7 and GLM-4.6 (200K), GLM-4.5 (128K), free GLM-4.7-Flash and GLM-4.5-Flash, the GLM-4.6V vision model, GLM-OCR, the GLM-ASR-2512 speech model, and image and video generators (GLM-Image, CogView-4, CogVideoX-3). [models]

**GLM-5.4 [as-of 2026-12-22].** Z.ai names `glm-5.4` as its flagship. Its [model
guide](https://docs.z.ai/guides/llm/glm-5.4) (read 2026-12-22) lists video, image, text and file input, a 1M-token context and up
to 128K output tokens. The [API reference](https://docs.z.ai/api-reference/llm/chat-completion) (read 2026-12-22) shows how to send image blocks.
The [Coding Plan](https://docs.z.ai/devpack/overview) (read 2026-12-22) includes it. Thinking stays enabled, with `low`, `high`
or `max` effort and `max` as the default ([migration guide](https://docs.z.ai/guides/overview/migrate-to-glm-new.md), read 2026-12-22). The
[AWS card](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-zai-glm-5-4.html) (read 2026-12-22) lists the same three levels and default. Live access is
UNVERIFIED. L.

| Model file | API id | Note |
| --- | --- | --- |
| [GLM-5.4](../models/zai/glm-5.4.md) | `glm-5.4` | current flagship; multimodal input, reasoning always on [as-of 2026-12-22] |
| [GLM-5.3](../models/zai/glm-5.3.md) | `glm-5.3` | 1M context, 128K output, reasoning always on |
| [GLM-5.3-Flash](../models/zai/glm-5.3-flash.md) | `glm-5.3-flash` | native multimodal |
| [GLM-5.3-FlashX](../models/zai/glm-5.3-flashx.md) | `glm-5.3-flashx` | faster serving tier |
| [GLM-5.2](https://github.com/rajasdevel/outcomebound-research/blob/6ebf4b829a0740d2ddec3e2248df950949a7cd4e/models/zai/glm-5.2.md) | `glm-5.2` | earlier generation, 1M context; on the overview and in the chat reference |

The [Coding Plan overview](https://docs.z.ai/devpack/overview) (read 2026-12-22) says all plans support GLM-5.4, GLM-5.3 and GLM-5.3-Flash; current routing of older ids is UNVERIFIED [as-of 2026-12-22]. The lineage and licences are in the [maker README](../models/zai/README.md). Model ids are lower case. [models, chat-ref]

## API surface

- **Protocols.** Three, per the GLM-5.3 page: OpenAI Chat Completions (shown there at `https://api.z.ai/api/coding/paas/v4`), OpenAI Responses (`https://api.z.ai/api/v1`) and Anthropic Messages (`https://api.z.ai/api/anthropic`). The chat reference gives the base `https://api.z.ai/api`, and the maker README records `https://api.z.ai/api/paas/v4/` as the pay-as-you-go Chat Completions path and the `coding` path as the Coding Plan one. [glm53, chat-ref]
- **Auth.** An API key from the platform. [glm53]
- **SDKs.** An official Python SDK (`zai-sdk`) and a Java SDK; the OpenAI Python SDK works against the Chat Completions base URL. [glm53]
- **Reasoning parameters.** `thinking.type` of `enabled` or `disabled` (default `enabled`) and `reasoning_effort`, which starts with GLM-5.2. On the standard API, GLM-5.4, GLM-5.3 and GLM-5.3-Flash accept only `enabled` [as-of 2026-12-22] ([thinking guide](https://docs.z.ai/guides/capabilities/thinking), read 2026-12-22). The Coding Plan maps a request to disable thinking instead (see the notes for agents). [chat-ref]
- **Model ids.** Lower-case with the version (`glm-5.4`, `glm-5.3`, `glm-5.3-flash`). [models] `glm-5.4` is from the [model guide](https://docs.z.ai/guides/llm/glm-5.4), read 2026-12-22 [as-of 2026-12-22].

## Feature parity

First-party; the chat reference is the main source. [chat-ref]

- **Reasoning and effort.** GLM-5.4, GLM-5.3 and GLM-5.3-Flash take `low`, `high` and `max` (default `max`) and always think. On the standard API, GLM-5.2 takes `max`, `xhigh`, `high`, `medium`, `low`, `minimal` and `none`: `none` and `minimal` stop thinking, `low` and `medium` become `high`, and `xhigh` becomes `max` [as-of 2026-12-22] ([chat reference](https://docs.z.ai/api-reference/llm/chat-completion), read 2026-12-22). The maker README adds two things. On the Coding Plan endpoints, a request to disable thinking on GLM-5.3 becomes `low` and does not fail (read 2026-10-03). Before GLM-5.4, the `clear_thinking` default on the standard API drops earlier reasoning from context, and the Coding Plan default keeps it. [chat-ref, glm53] [as-of 2026-12-22] From GLM-5.4 the default keeps it, on all of Z.ai's own endpoints ([guide](https://docs.z.ai/guides/capabilities/thinking-mode), read 2026-12-22).
- **Tools.** Up to 128 functions per request; `tool_choice` accepts only `auto`; `tool_stream` (streaming of tool-call arguments) works on the GLM-5.4 ([as-of 2026-12-22], [reference](https://docs.z.ai/api-reference/llm/chat-completion), read 2026-12-22), 5.3, 5.2, 5.1, 5, 4.7 and 4.6 series, and is off by default. The [reference](https://docs.z.ai/api-reference/llm/chat-completion) (read 2026-12-22) lists function, retrieval and web-search tool types and states no split by model [as-of 2026-12-22]. [chat-ref]
- **Structured output.** `response_format: {"type": "json_object"}`, with the schema described in the system message; the page lists glm-5, 4.7, 4.6 and 4.5 as supporting it and describes validating the result in your own code afterwards. No constrained schema mode is documented. [struct] [as-of 2026-12-22] The [reference](https://docs.z.ai/api-reference/llm/chat-completion) (read 2026-12-22) supports `response_format` only on the GLM-5.4, 5.3-Flash and 5.3 series, so the two Z.ai pages are not in line.
- **Caching.** Implicit; cached input is typically 80 percent cheaper, and cache storage is free for a limited time. [pricing]
- **Batch.** Not found in the pages read.
- **Long context.** 1M tokens on GLM-5.4 ([as-of 2026-12-22], [guide](https://docs.z.ai/guides/llm/glm-5.4), read 2026-12-22), GLM-5.3, GLM-5.3-Flash and FlashX; `max_tokens` up to 131,072 with reasoning counted. [models, chat-ref]
- **Vision.** GLM-5.3-Flash is multimodal and the GLM-5.3 page says it takes text input only for now; separate vision, OCR and speech models exist. [models, glm53] [as-of 2026-12-22] GLM-5.4 takes video, image and file input ([guide](https://docs.z.ai/guides/llm/glm-5.4), read 2026-12-22).
- **Streaming.** Supported, including tool-argument streaming. [glm53, chat-ref]
- **Sampling.** `temperature` 0.0 to 1.0, default 1.0 on the GLM-5.x series. [chat-ref]

## Pricing

Per million tokens, with a free tier for two small models (GLM-4.7-Flash and GLM-4.5-Flash) and cheap Flash variants (GLM-4.7-FlashX from $0.07 per million input tokens); GLM-5.3 lists $1.40 per million input tokens on the page. Cached input is typically 80 percent off standard. Web search costs $0.01 per use. Vision, OCR, speech, image and video models bill per token, per unit or per output at fixed rates. The GLM Coding Plan is a subscription with a credit quota. Outside peak hours, a model uses half the usual credits. The peak window is 14:00–18:00 Singapore time (UTC+8) on weekdays, Monday through Friday. A separate, temporary offer halves the quota that GLM-5.3-Flash uses, between November 24 and December 24. It applies to plan quota, not to the per-token API price. The page gives no year for the offer and no rule for how the two discounts combine [as-of 2026-12-22] ([plan](https://docs.z.ai/devpack/overview), read 2026-12-22). Per-model prices are in the model files. [pricing, glm53]

[as-of 2026-12-22] GLM-5.4 lists $1.40 input, $0.26 cached input and $4.40 output per million tokens
([price list](https://docs.z.ai/guides/overview/pricing), read 2026-12-22). On the Coding Plan its credit multipliers are 4.6 input, 1.1 cached input and 16
output, against 6.9, 1.7 and 24 for GLM-5.3 ([plan](https://docs.z.ai/devpack/overview), read 2026-12-22).

## Limits and data

- **Rate limits.** The rate-limit page redirects to a console page that returned only navigation text, so per-model and per-tier numbers were not read. The maker README lists error codes 1302, 1305 and 1308 to 1321 as rate-related. [llms]
- **Regions.** The privacy policy says services are generally provided from Singapore, and no regional endpoints were found in the pages read. [privacy]
- **Retention and training.** For API services the policy states the company does not store the content customers or their end users provide or generate; data is processed in real time and not kept on its servers. Account personal data is retained as long as the account exists, and API customers' data is deleted after the terms end unless law requires otherwise. Data transfers follow legally recognised mechanisms without naming countries beyond Singapore. The policy mentions training on publicly available internet data and says nothing about training on customer content beyond the no-storage statement. No separate zero-retention programme is described, since the default statement already says content is not stored. [privacy]

## Notes for agents and harnesses

- **Effort mapping.** On the standard API, GLM-5.4, GLM-5.3 and GLM-5.3-Flash take only `low`, `high` and `max`, and any other value is an error. On the Coding Plan, `none`, `minimal` and `low` map to `low`, `medium` and `high` map to `high`, and `xhigh` and `max` map to `max`. So the same field behaves differently on the two routes. [chat-ref] [as-of 2026-12-22] ([thinking guide](https://docs.z.ai/guides/capabilities/thinking), read 2026-12-22)
- **Thinking cannot be disabled on GLM-5.4, GLM-5.3 or GLM-5.3-Flash.** On the standard API, `thinking.type: disabled` is an error. [chat-ref] ([thinking guide](https://docs.z.ai/guides/capabilities/thinking), read 2026-12-22) On the Coding Plan, the GLM-5.4 setup for Claude Code turns the off toggle into `low`, so the model still thinks lightly. An explicit effort takes priority over the toggle, and the default is `max` [as-of 2026-12-22] ([model switching](https://docs.z.ai/devpack/latest-model), read 2026-12-22). For GLM-5.3 and GLM-5.3-Flash, the maker README records that the plan turns a disable request into `low` (read 2026-10-03).
- **Preserved thinking.** [as-of 2026-12-22] From GLM-5.4, `clear_thinking` is false by default on all of Z.ai's own endpoints, so earlier reasoning stays. For earlier models, the route decides. The standard API default is true, which drops earlier reasoning. The Coding Plan endpoint default is false, which keeps it. A caller that keeps it must send each earlier `reasoning_content` back complete and unchanged, in the original order ([guide](https://docs.z.ai/guides/capabilities/thinking-mode), read 2026-12-22).
- **Tool choice.** Only `auto` is accepted, so a forced tool call needs another mechanism such as a prompt or application-side schema. [chat-ref]
- **JSON output is not enforced.** The platform documents prompting for a schema and validating the reply in the caller's own code. [struct]
- **Coding Plan versus API.** The GLM-5.3 page says users with a GLM Coding Plan subscription can for now reach the model only through the Chat Completions protocol; plan base URLs differ from the pay-as-you-go ones. [glm53]
- **Docs move.** Several documentation paths redirect or return 404; `llms.txt` is the index. [llms]

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| models | https://docs.z.ai/guides/overview/overview | L | 2026-10-03 |
| pricing | https://docs.z.ai/guides/overview/pricing | L | 2026-10-03 |
| glm53 | https://docs.z.ai/guides/llm/glm-5.3.md | L | 2026-10-03 |
| chat-ref | https://docs.z.ai/api-reference/llm/chat-completion.md | L | 2026-10-03 |
| struct | https://docs.z.ai/guides/capabilities/struct-output.md | L | 2026-10-03 |
| privacy | https://docs.z.ai/legal-agreement/privacy-policy.md | L | 2026-10-03 |
| llms | https://docs.z.ai/llms.txt | L | 2026-10-03 |
| g54 | https://docs.z.ai/guides/llm/glm-5.4 | L | 2026-12-22 |
| g54-migrate | https://docs.z.ai/guides/overview/migrate-to-glm-new.md | L | 2026-12-22 |
| g54-api | https://docs.z.ai/api-reference/llm/chat-completion | L | 2026-12-22 |
| g54-thinking | https://docs.z.ai/guides/capabilities/thinking | L | 2026-12-22 |
| g54-mode | https://docs.z.ai/guides/capabilities/thinking-mode | L | 2026-12-22 |
| g54-price | https://docs.z.ai/guides/overview/pricing | L | 2026-12-22 |
| g54-plan | https://docs.z.ai/devpack/overview | L | 2026-12-22 |
| g54-switch | https://docs.z.ai/devpack/latest-model | L | 2026-12-22 |
| g54-aws | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-zai-glm-5-4.html | L | 2026-12-22 |
