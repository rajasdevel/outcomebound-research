---
last_checked: 2026-10-03
volatility: VOLATILE (a provider's catalogue, prices, limits and feature support change often)
kind: first-party lab API
sources:
  - https://docs.mistral.ai/getting-started/models/models_overview/
  - https://docs.mistral.ai/getting-started/clients/
  - https://docs.mistral.ai/inference/regional-inference
  - https://docs.mistral.ai/inference/priority-tier
  - https://docs.mistral.ai/admin/billing-usage/usage-limits
  - https://help.mistral.ai/en/articles/698531-why-am-i-hitting-api-rate-limits-and-how-do-i-increase-them
  - https://help.mistral.ai/en/articles/347617-do-you-use-my-user-data-to-train-your-artificial-intelligence-models
  - https://help.mistral.ai/en/articles/455207-can-i-opt-out-of-my-input-or-output-data-being-used-for-training
  - https://help.mistral.ai/en/articles/347628-how-long-do-you-store-my-data
  - https://help.mistral.ai/en/articles/347629-where-do-you-store-my-data-or-my-organization-s-data
  - https://docs.mistral.ai/admin/monitor-comply/zero-data-retention
  - https://mistral.ai/pricing
  - https://docs.mistral.ai/getting-started/models/models_overview/ (read 2026-10-31)
  - https://docs.mistral.ai/models/mistral-large-4-0 (read 2026-10-31)
  - https://mistral.ai/news/mistral-large-4-oss/ (read 2026-10-31)
  - https://docs.mistral.ai/getting-started/changelog (read 2026-10-31)
  - https://docs.mistral.ai/inference/pricing (read 2026-10-31)
  - https://docs.mistral.ai/models/voxtral-mini-tts-3-0 (read 2026-10-31)
  - https://docs.mistral.ai/studio/audio/voice-agents/overview (read 2026-10-31)
  - https://docs.mistral.ai/llms/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/models/mistral-large-4-0/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/models/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/conversations/responses/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/model-lifecycle/llms.txt (read 2026-12-22)
  - https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/raw/main/README.md (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/conversations/reasoning/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/resources/release-notes/2026-12-21-voxtral-3-1-audio-family/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/studio/audio/text-to-speech/generate-speech/llms.txt (read 2026-12-22)
---

# Mistral API

first-party lab API

Mistral AI, a French company, trains its own models and sells them through its hosted API (its docs now say Mistral Studio; older URLs say La Plateforme) at `api.mistral.ai`, with a free plan, pay-as-you-go tiers and enterprise terms. Data is stored in the European Union by default, and regional endpoints exist for the EU and the US. The same weights, where open, are also published for self-hosting, and several of the models are resold on clouds. [models, where]

## Models offered

[as-of 2026-12-22] The models overview lists Mistral Large 4 (version 26.10), Mistral 5 Flash and Nano (public preview from 2026-12-17), Mistral Small 4, Ministral 3 in 14B, 8B and 3B sizes, third-party models (Z.ai GLM 5.4, GLM 5.3 and GLM 5.3 Flash, and DeepSeek V4.1 Flash 1017), OCR 4.1 and OCR 3, Voxtral 3.0 and 3.1 transcription and text-to-speech models and Voxtral Small, Codestral Embed, Mistral Embed, two safety models (Shieldstral and Mistral Moderation 2) and four Timestral time-series models, among other entries. Large 4's model page gives General Availability, with `mistral-large-latest` among its ids. The deprecation table gives Mistral Large 3 (25.12) and Mistral Medium 3.5 (26.04) a deprecation date of 2026-10-31 and a retirement date of 2027-04-30, with Large 4 as the alternative, and gives Codestral 2026-11-30 and 2026-12-31 with no alternative. [models-1222, release-m5-1222, large-4-1222] The 2026-10-31 reading recorded Large 4 in public preview under the Mistral Ecosystem Open Weight License, Apache 2.0 for Small 4 and Ministral 3, and MIT for the third-party models then listed. [models-1031, large-4]

[as-of 2026-12-22] A Voxtral 3.1 audio family went into public preview on 2026-12-21: three transcription models and Voxtral Mini TTS 3.1. The TTS model is served by `POST /v1/audio/speech` and the realtime WebSocket `wss://api.mistral.ai/v1/audio/speech/realtime`, at US$13 per million input characters. The transcription models are priced per minute: US$0.0035 (Mini), US$0.004 (Small) and US$0.008 (Mini Realtime). [index-1222, rel31-1222]

| Model file | Overview entry |
| --- | --- |
| [Mistral 5 Flash](../models/mistral/mistral-5-flash.md) | [as-of 2026-12-22] version 5.0, public preview, ids `mistral-5-flash` and `mistral-5-0-flash` |
| [Mistral 5 Nano](../models/mistral/mistral-5-nano.md) | [as-of 2026-12-22] version 5.0, public preview, ids `mistral-5-nano` and `mistral-5-0-nano` |
| [Mistral Large 4](../models/mistral/mistral-large-4.md) | Large 4, version 26.10, Mistral Ecosystem Open Weight License; ids `mistral-large-4` and `mistral-large-4-0`; public preview at 2026-10-31, General Availability [as-of 2026-12-22] |
| [Mistral Medium 3.5](../models/mistral/mistral-medium-3-5.md) | Medium 3.5, version 26.04, Modified MIT licence label; deprecated, retires 2027-04-30 |
| [Mistral Large 3](../models/mistral/mistral-large-3.md) | Large 3, version 25.12, Apache 2.0; deprecated, retires 2027-04-30 |
| [Mistral Small 4](../models/mistral/mistral-small-2603.md) | Small 4, version 26.03, Apache 2.0 (the file uses the date-style id) |
| [Voxtral TTS 3.1](../models/mistral/voxtral-mini-tts-3-1.md) | [as-of 2026-12-22] version 3.1, public preview from 2026-12-21, id `voxtral-mini-tts-3-1`, US$13 per million characters [rel31-1222] |
| [Voxtral TTS 3](../models/mistral/voxtral-mini-tts-3-0.md) | [as-of 2026-10-31] Voxtral TTS 3, version 3.0, Premier; public preview from 2026-10-20, id `voxtral-mini-tts-3-0`, US$13 per million characters [tts3, pricing-1031] |

[as-of 2026-12-22] Ids follow `name-major-minor`, a fixed version; Public Preview models use this form too, so the form does not show General Availability. A `name-major` alias points to the latest minor version of that major generation, and a `name-latest` alias points to the latest version across generations. Voxtral TTS does not follow this in the catalogue pages read: `voxtral-mini-tts-3` and `voxtral-mini-tts-latest` are listed with 3.0, and 3.1 has only its fixed id, `voxtral-mini-tts-3-1` (<https://docs.mistral.ai/models/voxtral-mini-tts-3-0>, read 2026-12-22). Which model the API serves for them is UNVERIFIED. Behaviour and price can change silently through an alias, and Mistral advises pinning a major-minor id. [lifecycle-1222] Models that are not in scope (Ministral, Codestral (deprecated [as-of 2026-12-22]), OCR, the Voxtral speech-to-text models, embeddings) have no file; [as-of 2026-12-22] Voxtral TTS 3 and 3.1 are in scope as voice actor models. The Voxtral 3 transcription models are priced per minute of input audio: US$0.0035 (Mini Transcribe 3), US$0.004 (Small Transcribe 3) and US$0.008 (Mini Transcribe Realtime 3) [pricing-1031].

[as-of 2026-10-31] **Voice Agents.** On 2026-10-20 the changelog adds Voice Agents, a managed real-time pipeline (capture, transcription, a chat model, speech and playback) driven by the Voice Agents SDK, with browser, custom-audio and telephony interfaces. It is billed per minute of conversation: US$0.04 with Mistral Small 4 and US$0.08 with larger models. It has no model id of its own and no card; the [maker README](../models/mistral/README.md) describes it [changelog-1031, voice-agents, pricing-1031]. The lineage and lifecycle rules are in the [maker README](../models/mistral/README.md).

## API surface

- **Protocol.** Its own REST API whose chat endpoint `POST /v1/chat/completions` is shaped like OpenAI's. The maker README lists `/v1/conversations`, `/v1/agents`, `/v1/batch`, `/v1/moderations` and `/v1/ocr`, and further endpoints for FIM (fill-in-the-middle) completions, embeddings, moderations, classifications, OCR, audio speech and transcriptions appear in the zero-retention page's list. The pages read do not call the API OpenAI-compatible, so a client built for another vendor's chat shape should be tested rather than assumed. [zdr, models]
- **Responses API.** [as-of 2026-12-22] A stateless endpoint in the OpenAI Responses format, in public preview since 2026-11-13. [responses-1222, index-1222]
- **Auth.** An API key, which the SDK examples read from `MISTRAL_API_KEY`. [clients]
- **SDKs.** Official Python (`pip install mistralai`, client class `Mistral`) and TypeScript SDKs; the docs strongly recommend them over raw HTTP and mention third-party SDKs for other languages. The `server` parameter (`server="eu"`) selects a regional endpoint from SDK v2.70 on. [clients, regional]
- **Endpoints by region.** Default global host `api.mistral.ai`; regional hosts `api.eu.mistral.ai` and `api.us.mistral.ai`. [regional]
- **Reasoning control.** `reasoning_effort`; for Small 4 and Medium 3.5 the maker README lists `none` and `high` as the accepted values. [as-of 2026-10-31] For Large 4 the model page lists `low`, `medium` and `high`. [large-4] [as-of 2026-12-22] The Mistral 5 weights cards give `low`, `high` and `max`; the hosted reasoning guide does not name Mistral 5 (see the [maker README](../models/mistral/README.md#api-surface)). [hf-m5-1222, reasoning-1222]

## Feature parity

First-party, so this is what the API itself offers; the parameter and tool list is in the maker README. [models]

- **Tools.** Function calling everywhere. The maker README lists web search, code interpreter, image generation, document library and custom connectors as built-in tools, with agents and conversations as stateful objects. On regional endpoints only function calling works among the tools, and Agents, Batch and the Files API are not available there. [regional]
- **Structured output.** `response_format` of `text`, `json_object` or `json_schema` (maker README).
- **Caching.** Cached input tokens cost up to 90 percent less. [pricing]
- **Batch.** A 50 percent discount; batch files are not covered by zero data retention. [pricing, zdr]
- **Priority.** Priority Tier routes requests through a priority queue at 1.75 times list price; it needs an entitlement and custom limits set with an account executive, and `service_tier: "auto"` falls back to standard when capacity runs out. [priority]
- **Long context, vision.** Per model card; Medium 3.5 and Large 3 are described as multimodal and Small 4 as a hybrid instruct, reasoning and coding model. [models]
- **Streaming.** Not covered by the pages read.
- **Moderation.** A separate moderation model and a `guardrails` block that can reject a request with HTTP 403 (maker README).

## Pricing

Per token, with input and output counted separately, plus separate units for OCR (per 1,000 pages), speech ([as-of 2026-12-22] transcription per minute, speech synthesis per million characters [rel31-1222]) and tool calls. Batch is 50 percent cheaper, cached input up to 90 percent cheaper, regional endpoints cost 1.1 times list on tokens and cache operations, and Priority Tier costs 1.75 times. A free plan includes a monthly API credit (the pricing page says $10) and limited Vibe access. A monthly spend cap can be set per organisation and per workspace, and reaching the organisation cap can suspend API access until the next month or until an admin raises it. Per-model list prices are on the model cards. [pricing, regional, priority, limits]

## Limits and data

- **Rate limits.** Three dimensions: requests per second, tokens per minute (input plus output) and tokens per month. Limits are per model. Tiers unlock on cumulative billed usage, not on prepaid credit: Free by default, Tier 1 on enabling pay-as-you-go, Tier 2 above 20 euros or dollars billed, Tier 3 above 100, Tier 4 above 500, and custom limits above 2,000 by contacting support. The help page says rate limits are set for the organisation and apply across all its workspaces, and that adding prepaid credit does not raise them. Audio has limits in audio seconds per minute and per month, and OCR in pages per minute. [tiers, limits]
- **Regions.** Data is stored in the EU by default; the EU and US regional endpoints process inference within that geography at a 10 percent premium, while control-plane data (account, keys, billing, analytics) stays outside the chosen region. Some features cause temporary transfers outside the EU (the help page points to the Trust Center for the subprocessor list), and Enterprise customers can ask for some of them to be switched off. [where, regional]
- **Preview models.** [as-of 2026-12-22] Public Preview models, Mistral 5 and the Voxtral 3 and 3.1 speech models among them, support neither Zero Data Retention nor opting out of data collection. [lifecycle-1222]
- **Retired ids.** [as-of 2026-12-22] A request fails with 400, or goes to the listed replacement and is billed at its price (403 if the tier lacks it). [lifecycle-1222]
- **Retention and training.** On the free plans, inputs and outputs may be used to train models by default; paid accounts can opt out in the Admin panel under Privacy (the API and Vibe toggles are separate), and the help page does not state the paid default. Retention periods are set by the privacy policy and the help pages list account and technical data periods rather than a prompt-retention figure. Zero data retention is available on paid plans for stateless calls (chat completions, FIM, embeddings, moderations, classifications, OCR, speech and transcription), on request and at Mistral's discretion, and does not cover agents, conversations, libraries, the Files API or batch files, nor Labs models. [as-of 2026-12-22] It also does not cover Public Preview models, so not the Voxtral speech models while they are in preview [lifecycle-1222]. Thumbs-up or thumbs-down feedback authorises use of the rated input and output on every plan. ZDR and the training opt-out are separate controls. [train, optout, retention, zdr]

## Notes for agents and harnesses

- **Free plan data use.** Content sent on a free key can be used for training by default; a paid account and the Admin-panel opt-out are the controls. [train]
- **Aliases move.** A `-latest` alias follows the latest version across generations, and a `-major` alias follows the latest minor version of its generation, so a harness that stores either can change behaviour and cost between runs; Mistral advises a major-minor id. [as-of 2026-12-22] [lifecycle-1222]
- **Effort mapping.** The accepted `reasoning_effort` values depend on the model: two values on Small 4 and Medium 3.5, so a three-level scale from another vendor needs a map. [as-of 2026-10-31] Large 4 lists three levels and no `none`; the launch post says `low` replaces the `none` mode, and what the API does with `none` was not tested. [large-4, large-4-post] (Maker README.)
- **Regional trade-off.** Choosing the EU or US endpoint removes Agents, Batch, Files and every built-in tool except function calling. [regional]
- **Spend cap.** A monthly cap can switch the API off until the next month, and the errors that follow are not transient. [limits]
- **Priority fallback.** With `service_tier: "auto"` the usage object reports which tier served the call. [priority]
- **Speech marking.** [as-of 2026-12-22] `watermarking: true` on a speech request marks the audio as AI-generated; it is off by default. [generate-1222]
- **Stateless ZDR.** Zero retention applies to stateless calls only, so an agent or conversation design that stores state on Mistral's side is outside it. [zdr]

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| models | https://docs.mistral.ai/getting-started/models/models_overview/ | L | 2026-10-03 |
| clients | https://docs.mistral.ai/getting-started/clients/ | L | 2026-10-03 |
| regional | https://docs.mistral.ai/inference/regional-inference | L | 2026-10-03 |
| priority | https://docs.mistral.ai/inference/priority-tier | L | 2026-10-03 |
| limits | https://docs.mistral.ai/admin/billing-usage/usage-limits | L | 2026-10-03 |
| tiers | https://help.mistral.ai/en/articles/698531-why-am-i-hitting-api-rate-limits-and-how-do-i-increase-them | L | 2026-10-03 |
| train | https://help.mistral.ai/en/articles/347617-do-you-use-my-user-data-to-train-your-artificial-intelligence-models | L | 2026-10-03 |
| optout | https://help.mistral.ai/en/articles/455207-can-i-opt-out-of-my-input-or-output-data-being-used-for-training | L | 2026-10-03 |
| retention | https://help.mistral.ai/en/articles/347628-how-long-do-you-store-my-data | L | 2026-10-03 |
| where | https://help.mistral.ai/en/articles/347629-where-do-you-store-my-data-or-my-organization-s-data | L | 2026-10-03 |
| zdr | https://docs.mistral.ai/admin/monitor-comply/zero-data-retention | L | 2026-10-03 |
| pricing | https://mistral.ai/pricing | L | 2026-10-03 |
| models-1031 | https://docs.mistral.ai/getting-started/models/models_overview/ | L | 2026-10-31 |
| large-4 | https://docs.mistral.ai/models/mistral-large-4-0 | L | 2026-10-31 |
| large-4-post | https://mistral.ai/news/mistral-large-4-oss/ | L | 2026-10-31 |
| changelog-1031 | https://docs.mistral.ai/getting-started/changelog | L | 2026-10-31 |
| pricing-1031 | https://docs.mistral.ai/inference/pricing | L | 2026-10-31 |
| tts3 | https://docs.mistral.ai/models/voxtral-mini-tts-3-0 | L | 2026-10-31 |
| voice-agents | https://docs.mistral.ai/studio/audio/voice-agents/overview | L | 2026-10-31 |
| release-m5-1222 | https://docs.mistral.ai/llms/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview/llms.txt | L | 2026-12-22 |
| large-4-1222 | https://docs.mistral.ai/llms/models/mistral-large-4-0/llms.txt | L | 2026-12-22 |
| models-1222 | https://docs.mistral.ai/llms/models/llms.txt | L | 2026-12-22 |
| index-1222 | https://docs.mistral.ai/llms.txt | L | 2026-12-22 |
| responses-1222 | https://docs.mistral.ai/llms/inference/conversations/responses/llms.txt | L | 2026-12-22 |
| lifecycle-1222 | https://docs.mistral.ai/llms/inference/model-lifecycle/llms.txt | L | 2026-12-22 |
| hf-m5-1222 | https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/raw/main/README.md | L | 2026-12-22 |
| rel31-1222 | https://docs.mistral.ai/llms/resources/release-notes/2026-12-21-voxtral-3-1-audio-family/llms.txt | L | 2026-12-22 |
| generate-1222 | https://docs.mistral.ai/llms/studio/audio/text-to-speech/generate-speech/llms.txt | L | 2026-12-22 |
| reasoning-1222 | https://docs.mistral.ai/llms/inference/conversations/reasoning/llms.txt | L | 2026-12-22 |
