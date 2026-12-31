---
last_checked: 2026-10-03
volatility: VOLATILE (a provider's catalogue, prices, limits and feature support change often)
kind: first-party lab API
sources:
  - https://docs.qwencloud.com/changelog/models (read 2026-12-31)
  - https://docs.qwencloud.com/changelog/model-deprecation (read 2026-12-31)
  - https://docs.qwencloud.com/changelog/model-deprecations/2345 (read 2026-12-31)
  - https://docs.qwencloud.com/changelog/model-deprecations/2353 (read 2026-12-31)
  - https://docs.qwencloud.com/changelog/model-deprecations/qwen3.5-legacy-models (read 2026-12-31)
  - https://www.alibabacloud.com/help/en/model-studio/model-depreciation (read 2026-12-31)
  - https://docs.qwencloud.com/developer-guides/speech/qwen-audio-live (read 2026-12-31)
  - https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live (read 2026-12-31)
  - https://docs.qwencloud.com/developer-guides/speech/tts-models (read 2026-12-31)
  - https://docs.qwencloud.com/developer-guides/getting-started/model-prices (read 2026-12-31)
  - https://www.alibabacloud.com/help/en/model-studio/models
  - https://www.alibabacloud.com/help/en/model-studio/regions
  - https://www.alibabacloud.com/help/en/model-studio/rate-limit
  - https://www.alibabacloud.com/help/en/model-studio/privacy-notice
  - https://docs.qwencloud.com/developer-guides/getting-started/first-api-call
  - https://docs.qwencloud.com/developer-guides/getting-started/pricing
  - https://docs.qwencloud.com/changelog (read 2026-10-31)
  - https://docs.qwencloud.com/developer-guides/getting-started/model-prices (read 2026-10-31)
  - https://docs.qwencloud.com/developer-guides/speech/tts-models (read 2026-10-31)
  - https://docs.qwencloud.com/developer-guides/speech/realtime-streaming (read 2026-10-31)
  - https://www.alibabacloud.com/help/en/model-studio/models (read 2026-12-22)
  - https://www.alibabacloud.com/help/en/model-studio/qwen4-max (read 2026-12-22)
  - https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b (read 2026-12-22)
  - https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live (read 2026-12-22)
  - https://docs.qwencloud.com/changelog/models (read 2026-12-22)
  - https://docs.qwencloud.com/developer-guides/speech/qwen-audio-live (read 2026-12-22)
  - https://docs.qwencloud.com/developer-guides/getting-started/model-prices (read 2026-12-22)
  - https://docs.qwencloud.com/developer-guides/getting-started/pricing (read 2026-12-22)
  - https://docs.qwencloud.com/developer-guides/getting-started/regions (read 2026-12-22)
  - https://docs.qwencloud.com/api-reference/chat/openai-chat (read 2026-12-22)
  - https://docs.qwencloud.com/developer-guides/text-generation/thinking (read 2026-12-22)
  - https://docs.qwencloud.com/developer-guides/tool-calling/web-search (read 2026-12-22)
  - https://docs.qwencloud.com/developer-guides/text-generation/structured-output (read 2026-12-22)
  - https://docs.qwencloud.com/developer-guides/run-and-scale/explicit-cache-qwen4 (read 2026-12-22)
  - https://docs.qwencloud.com/developer-guides/getting-started/text-generation-models (read 2026-12-22)
---

# Alibaba Cloud Model Studio

first-party lab API

Alibaba trains the Qwen models and sells them through Model Studio, its model-serving service on Alibaba Cloud, and through QwenCloud, a second site (qwencloud.com, docs at docs.qwencloud.com) that serves the same hosted models. The two documentation sites agree on most facts and differ in places, so this file names the site behind each fact. Besides Qwen, the Model Studio catalogue also carries models from other labs. You pick a region and a deployment scope, and the key is held in an environment variable named `DASHSCOPE_API_KEY`. [models, regions, first-call]

## Models offered

[as-of 2026-12-22] The Model Studio models page (updated 2026-12-17) lists flagship text models `qwen4-max`, `qwen3.7-plus` and `qwen3.8-flash`; omni models (`qwen3.8-omni-flash`, a realtime variant and `qwen3.5-omni-plus`); image and video generation models; speech synthesis, recognition and speech-to-speech models (`qwen-audio-3.1-live` among them); embeddings and a reranker; and third-party text models that include `deepseek-v4-pro-0813`, `deepseek-v4.1-flash-1214`, `glm-5.4`, a GLM-5.3 entry, `kimi-k3.1-pro` and `MiniMax-M2.5`. That short list no longer shows `qwen3.8-max` [models-1222]. The open-weight Qwen models (the 2.4T and 27B 3.8 models, Flash-Next, Coder-Next) have model files but the page lists no hosted id for the 2.4T and Flash-Next weights; the maker README says QwenCloud hosts a 27B model and says Coder-Next's hosted endpoint retires on 2026-10-10. [models]

| Model file | Served here as |
| --- | --- |
| [Qwen4-Max](../models/alibaba/qwen4-max.md) | `qwen4-max`; [as-of 2026-12-22] per-token, priced by deployment scope; released 2026-11-16 [changelog-1222, ms-max-1222] |
| [Qwen4-35B-A3B](../models/alibaba/qwen4-35b-a3b.md) | `qwen4-35b-a3b`, hosted under the same id as the open weights; [as-of 2026-12-22] per-token, priced by deployment scope; 2026-12-04 [changelog-1222, ms-35b-1222] |
| [Qwen-Audio-4-Live](../models/alibaba/qwen-audio-4-live.md) | `qwen-audio-4-live` on `/api-ws/v1/live`, Singapore and Beijing; [as-of 2026-12-31] billed per second, with a lower rate in standby; 2026-12-30 [changelog-1231, live-1231, ms-live-1231, prices-1231] |
| [Qwen-Audio-4-TTS](../models/alibaba/qwen-audio-4-tts.md) | `qwen-audio-4-tts` over WebSocket and HTTP, Singapore and Beijing; [as-of 2026-12-31] billed per input character; 2026-12-30 [changelog-1231, tts-1231, prices-1231] |
| [Qwen-Audio-3.1-Live](../models/alibaba/qwen-audio-3.1-live.md) | `qwen-audio-3.1-live` on `/api-ws/v1/live`, Singapore and Beijing; [as-of 2026-12-22] billed per second of session; Model Studio says only the workspace-specific host works [ms-live-1222, live-1222, prices-1222] |
| [Qwen3.8-Max](../models/alibaba/qwen3.8-max.md) | `qwen3.8-max`; dated snapshot `qwen3.8-max-0902` on QwenCloud |
| [Qwen3.7-Plus](../models/alibaba/qwen3.7-plus.md) | `qwen3.7-plus` |
| [Qwen3.8-Flash](../models/alibaba/qwen3.8-flash.md) | `qwen3.8-flash` |
| [Qwen3.8-Omni-Flash](../models/alibaba/qwen3.8-omni-flash.md) | `qwen3.8-omni-flash` |
| [Qwen3.8-27B](../models/alibaba/qwen3.8-27b.md) | hosted on QwenCloud per the maker README; not on the Model Studio page read |
| [Qwen3-Coder-Next](../models/alibaba/qwen3-coder-next.md) | 2026-10-10 was the announced QwenCloud retirement date. See the card for current scope |
| [Qwen3.8-2.4T-A95B](../models/alibaba/qwen3.8-2.4t-a95b.md), [Qwen3.8-Flash-Next](../models/alibaba/qwen3.8-flash-next.md) | open weights; no hosted id found on the page read |
| [DeepSeek V4 Pro](../models/deepseek/deepseek-v4-pro.md) | `deepseek-v4-pro-0813` |
| [DeepSeek Flash](../models/deepseek/deepseek-flash.md) | `deepseek-v4.1-flash` |
| [Kimi K3](../models/moonshot/kimi-k3.md) | `kimi-k3` |
| [Qwen-Audio-3.1-Realtime-Flash](../models/alibaba/qwen-audio-3.1-realtime-flash.md) | `qwen-audio-3.1-realtime-flash` on QwenCloud's realtime API; [as-of 2026-10-31] added 2026-10-27 [changelog-1031] |
| [Qwen-Audio-3.1-TTS-Plus](../models/alibaba/qwen-audio-3.1-tts-plus.md), [Qwen-Audio-3.1-TTS-Flash](../models/alibaba/qwen-audio-3.1-tts-flash.md) | `qwen-audio-3.1-tts-plus` and `qwen-audio-3.1-tts-flash` on QwenCloud's speech synthesis API, Singapore and China North 2 (Beijing); [as-of 2026-10-31] added 2026-10-21 and 2026-10-12 [changelog-1031, tts-1031, tts-rt-1031] |

The maker README records that a bare id is an alias and a dated id a snapshot, and that the bare `qwen3.8-max` moved to the 0902 snapshot on 2026-09-05; the Model Studio page as updated 2026-09-28 showed only the bare name and said nothing about aliases. The lineage is in the [maker README](../models/alibaba/README.md). [models]

[as-of 2026-10-31] QwenCloud's changelog adds deployment scopes to served models: `qwen3.8-flash` in US (Virginia) on 2026-10-03 and in the EU scope in Germany (Frankfurt) and the Hong Kong (China) scope on 2026-10-27; `qwen3.8-max` and `qwen3.7-flash` in US (Virginia) on 2026-10-08; and `glm-5.3` in US (Virginia) on 2026-10-26. The 2026-10-12 to 2026-10-27 entries also add the Qwen-Audio 3.1 TTS models, the audio-generation model `qwen-audio-3.1-tts-next` and the realtime model above [changelog-1031]. Speech synthesis bills differently by model: `qwen-audio-3.1-tts-flash` by input and output tokens, the other Qwen-Audio TTS models by input characters [prices-1031].

[as-of 2026-12-31] **Two end dates for old names.** From its date, a request to one of these names fails. QwenCloud says that the real time can differ from the notice.

| End | Names | Replacement that Alibaba names |
| --- | --- | --- |
| 2027-01-19 | `qwen3.5-plus` with its two dated snapshots, `qwen3.5-397b-a17b` | `qwen3.8-flash` |
| 2027-03-01 | `qwen-max`, `qwen-long` | `qwen4-max` |
| 2027-03-01 | `qwen-plus`, `qwen-plus-latest` | `qwen3.7-plus` |
| 2027-03-01 | `qwen-flash`, `qwen3-coder-flash`, `qwen3.5-flash`, `qwen3.5-122b-a10b`, `qwen3-vl-plus` | `qwen3.8-flash` |
| 2027-03-01 | `qwen3.5-27b` | `qwen3.8-27b` |
| 2027-03-01 | `qwen3.5-35b-a3b` | `qwen4-35b-a3b` |
| 2027-03-01 | `qwen3-omni-flash` | `qwen3.8-omni-flash` |
| 2027-03-01 | `qwen3-tts-flash`, `cosyvoice-v3-plus` | `qwen-audio-3.1-tts-flash` |
| 2027-03-01 | `glm-5` | `glm-5.4` |
| 2027-03-01 | `kimi-k2.5`, `MiniMax-M2.5` | `kimi-k3.1-pro` |

The table leaves out other models of the March notice, among them more dated snapshots, Llama 4, and older speech, image and video models. `qwen3.6-flash` ends on the same day, but only in the US deployment scope. The March notice includes Coding Plan and Token Plan, and new purchases for its models ended on 2026-12-30. A third notice ends reserved throughput, dedicated deployment and fine-tuning for a list of models on 2027-06-01. Search your configuration for the bare names `qwen-max`, `qwen-plus` and `qwen-flash`: the replacement has another name, so the old name does not move to it (inference). [retire-list-1231, retire-2345-1231, retire-35-1231, retire-2353-1231, ms-retire-1231]

## API surface

- **Protocols.** An OpenAI-compatible Chat Completions endpoint, `https://maas.qwencloudapi.com/compatible-mode/v1` on QwenCloud. The maker README records that the service also speaks the OpenAI Responses protocol, Alibaba's native DashScope protocol and an Anthropic Messages endpoint at `https://maas.qwencloudapi.com/apps/anthropic`, which offers only `/v1/messages` and no model-list call. [first-call] [as-of 2026-12-22] QwenCloud base URLs take the form `{region}.maas.qwencloudapi.com` plus `/compatible-mode/v1`, `/apps/anthropic` or `/api/v1`; a key works only in its own region, and the host without a region is Singapore [regions-qc-1222].
- **Endpoints by site.** Model Studio documents three endpoint types: a workspace-dedicated host (`{WorkspaceId}.{region}.maas.aliyuncs.com`, advised for production because of higher concurrency), the DashScope host (`dashscope-intl.aliyuncs.com`, described as legacy, with no new features after 2026-09-30) and a trial host not meant for production. The page gives the workspace host a 3,600-second timeout against 600 seconds on the DashScope host. [regions]
- **Auth.** An API key from the console, exported as `DASHSCOPE_API_KEY`; QwenCloud keys start `sk-ws-`. [first-call]
- **SDKs.** The QwenCloud quick start shows the OpenAI SDKs in Python and Node.js and plain HTTP, and says other languages (Java, Go, PHP, C#) can use the compatible endpoint with standard HTTP clients. [first-call]
- **Regions.** Six: China (Beijing, `cn-beijing`), Singapore (`ap-southeast-1`), Germany (Frankfurt, `eu-central-1`), Japan (Tokyo, `ap-northeast-1`), China (Hong Kong, `cn-hongkong`) and US (Virginia, `us-east-1`). Beijing is mainland-only, Singapore international-only, and the other four offer a Global scope and a regional one. [regions]
- **Model ids.** Lower-case family and version (`qwen3.8-max`), with a date or `-0902` style suffix for snapshots. [models]

## Feature parity

First-party; the points below are what the sites document, with the long list in the maker README. [first-call, rate]

- **Reasoning and effort.** `enable_thinking` switches thinking on hybrid models, `thinking_budget` caps reasoning tokens, and `reasoning_effort` on QwenCloud takes [as-of 2026-12-22] `low`, `high`, `xhigh` (default `high`; `medium` runs as `high`) for `qwen4-max` and `qwen4-35b-a3b`, and `low`, `medium`, `xhigh` (default `xhigh`) for Qwen3.8-Max; per the maker README, Model Studio's thinking page named it only for Omni-Flash. In thinking mode the thinking guide caps `max_tokens` at 32,768, counting only the reply (the API reference says that for `qwen4-max` it bounds reasoning plus answer, up to 262,144 [chat-1222, thinking-1222]), while `max_completion_tokens` covers reasoning plus reply. Thinking tokens bill as output. (Maker README.)
- **Tools.** OpenAI-format function calling, with built-in web search, web extractor, code interpreter, image search, PDF parsing and web fetch as `tools` entries on Responses; `required` tool choice is not supported in thinking mode (maker README). [as-of 2026-12-22] `enable_search` turns on web search only, on Chat Completions and DashScope. Its `agent` and `agent_max` strategies are not supported on the Qwen4 models or on Qwen3.8-Max, Max-0902, Flash, 2.4T-A95B and 27B; the guide gives `web_search` on Responses or Anthropic Messages for these. The API reference also lists the strategies `turbo` (default) and `max` without naming their models, so their use here is UNVERIFIED [chat-1222]. The guide has a table for each region [search-1222].
- **Structured output.** JSON Object mode everywhere; strict JSON Schema mode on a short list ([as-of 2026-12-22] `qwen4-max`, Qwen3.8-Max and Flash among them, not `qwen4-35b-a3b` [so-1222]), and a model in thinking mode may not produce valid JSON (maker README).
- **Caching.** Implicit caching is automatic; explicit caching takes `cache_control` blocks, at least 1,024 tokens, five minutes from the last hit on the 3.x models (maker README). [as-of 2026-12-22] `qwen4-max` and `qwen4-35b-a3b` add automatic breakpoints, a `5m` or `1h` lifetime and their own write and read prices [explicit4-1222]. [pricing]
- **Batch.** A 50 percent discount for asynchronous work, on certain models; batch calls bypass real-time rate limits though queuing applies. [as-of 2026-12-22] The 50 percent rate belongs to Batch File. Batch Chat waits for the result, lists the real-time price and has a limited-time 50 percent discount. `qwen4-max` batch prices are given for Beijing only [pricing-1222]. [pricing, rate]
- **Long context.** 1M tokens and 131,072 output on the 3.8 models (maker README). [as-of 2026-12-22] `qwen4-max` has 1M context, 131,072 output without thinking and 262,144 for thinking plus answer [models-qc-1222]; the hosted `qwen4-35b-a3b` has 1M context [ms-35b-1222].
- **Vision, audio, video.** Image and video input on the lead models, and separate generation and speech models. [models]
- **Streaming.** Advised to avoid timeouts; some models require it (maker README).

## Pricing

Per million tokens with input and output priced separately, and tiered pricing that bills every token in a request at the tier its size matches, not incrementally. Image models bill per image, video per second, speech per character, second or token by model, and embeddings per million input tokens. Batch File is 50 percent off, context caching discounts reused prompts by a model-specific amount, and the two discounts cannot be combined on one request. Failed calls are not charged and do not use free quota. New users get a free quota; the pricing guide read does not give its size or duration. Top-ups do not raise rate limits. Per-model prices are in the model files. [pricing, rate] [as-of 2026-12-22] `qwen4-max` and `qwen4-35b-a3b` have no input-length tiers in the pages read, and their price depends on the deployment scope (International, Global or Beijing; `qwen4-max` also US) [pricing-1222, ms-35b-1222]. `qwen-audio-3.1-live` is billed per second of session, and a backend model that QwenCloud calls is billed per token on top [prices-1222]. [as-of 2026-12-31] `qwen-audio-4-live` has the same two parts, and its standby seconds cost half of the active rate [prices-1231].

## Limits and data

- **Rate limits.** Counted per primary account, so all sub-accounts, workspaces and API keys add up; each model has its own requests-per-minute and tokens-per-minute quotas, with per-second smoothing and a burst guard ("request rate increased too quickly") that can reject traffic under both caps. Recovery is typically within a minute. Limits for the 3.8 Max and Flash models are "dynamic" in the Singapore and Beijing rows, and 30,000 requests and 5,000,000 tokens per minute each in the US (Virginia) Global row (Flash has the same figure in the Frankfurt Global row). Topping up does not change limits; a higher quota is requested through a business manager or the console. [rate]
- **Regions and residency.** The region sets where the service is accessed and where static data (including inputs and outputs) is stored; the deployment scope sets where inference runs, so storage and compute can differ. [regions]
- **Retention and training.** Alibaba states it will never use customer data for model training. It stores data from model and application calls in line with regulations and points to the service agreement for retention periods, which the notice does not give. SOC 2 compliance with an unqualified opinion is stated. No zero-data-retention option was found. [privacy]

## Notes for agents and harnesses

- **Two doc sites.** Parameter support can differ between Model Studio and QwenCloud (the `reasoning_effort` example above), so a result read on one site does not establish behaviour on the other's endpoint.
- **Aliases move.** A bare id can move to a new snapshot on a stated date, so a measurement or pipeline that names the bare id spans different weights before and after. (Maker README.)
- **Thinking switches.** `enable_thinking` goes at the top level of the body on QwenCloud, via `extra_body` in the OpenAI SDK; the open-weight cards show it inside `chat_template_kwargs`, which is the self-hosted form (maker README).
- **Effort and budget do not combine** for `qwen3.8-max` (maker README) [as-of 2026-12-22] or for the Qwen4 models on QwenCloud [chat-1222].
- **Porting from 3.8 to 4.** [as-of 2026-12-22] `medium` and `high` both run as `high`, which is the new default [chat-1222].
- **Anthropic-format clients.** The endpoint has no model-list route, so a client that discovers models needs ids supplied by hand, and temperature is accepted up to but not including 2 (maker README).
- **Account-wide limits.** Because every key under one account shares a quota, one noisy job can starve another; the burst guard can trip below the stated numbers. [rate]
- **Scope and residency.** A Global deployment scope may run inference outside the storage region. [regions]
- **Other labs' models.** DeepSeek, Zhipu, Moonshot and MiniMax models run here under Alibaba's terms and limits, not those labs' own, so their API behaviour and data terms need checking on this route. [models, privacy]

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| models | https://www.alibabacloud.com/help/en/model-studio/models | L | 2026-10-03 |
| regions | https://www.alibabacloud.com/help/en/model-studio/regions | L | 2026-10-03 |
| rate | https://www.alibabacloud.com/help/en/model-studio/rate-limit | L | 2026-10-03 |
| privacy | https://www.alibabacloud.com/help/en/model-studio/privacy-notice | L | 2026-10-03 |
| first-call | https://docs.qwencloud.com/developer-guides/getting-started/first-api-call | L | 2026-10-03 |
| pricing | https://docs.qwencloud.com/developer-guides/getting-started/pricing | L | 2026-10-03 |
| changelog-1031 | https://docs.qwencloud.com/changelog | L | 2026-10-31 |
| prices-1031 | https://docs.qwencloud.com/developer-guides/getting-started/model-prices | L | 2026-10-31 |
| tts-1031 | https://docs.qwencloud.com/developer-guides/speech/tts-models | L | 2026-10-31 |
| tts-rt-1031 | https://docs.qwencloud.com/developer-guides/speech/realtime-streaming | L | 2026-10-31 |
| models-1222 | https://www.alibabacloud.com/help/en/model-studio/models | L | 2026-12-22 |
| ms-max-1222 | https://www.alibabacloud.com/help/en/model-studio/qwen4-max | L | 2026-12-22 |
| ms-35b-1222 | https://www.alibabacloud.com/help/en/model-studio/qwen4-35b-a3b | L | 2026-12-22 |
| ms-live-1222 | https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live | L | 2026-12-22 |
| changelog-1222 | https://docs.qwencloud.com/changelog/models | L | 2026-12-22 |
| live-1222 | https://docs.qwencloud.com/developer-guides/speech/qwen-audio-live | L | 2026-12-22 |
| prices-1222 | https://docs.qwencloud.com/developer-guides/getting-started/model-prices | L | 2026-12-22 |
| pricing-1222 | https://docs.qwencloud.com/developer-guides/getting-started/pricing | L | 2026-12-22 |
| regions-qc-1222 | https://docs.qwencloud.com/developer-guides/getting-started/regions | L | 2026-12-22 |
| chat-1222 | https://docs.qwencloud.com/api-reference/chat/openai-chat | L | 2026-12-22 |
| thinking-1222 | https://docs.qwencloud.com/developer-guides/text-generation/thinking | L | 2026-12-22 |
| search-1222 | https://docs.qwencloud.com/developer-guides/tool-calling/web-search | L | 2026-12-22 |
| so-1222 | https://docs.qwencloud.com/developer-guides/text-generation/structured-output | L | 2026-12-22 |
| explicit4-1222 | https://docs.qwencloud.com/developer-guides/run-and-scale/explicit-cache-qwen4 | L | 2026-12-22 |
| models-qc-1222 | https://docs.qwencloud.com/developer-guides/getting-started/text-generation-models | L | 2026-12-22 |
| changelog-1231 | https://docs.qwencloud.com/changelog/models | L | 2026-12-31 |
| retire-list-1231 | https://docs.qwencloud.com/changelog/model-deprecation | L | 2026-12-31 |
| retire-2345-1231 | https://docs.qwencloud.com/changelog/model-deprecations/2345 | L | 2026-12-31 |
| retire-2353-1231 | https://docs.qwencloud.com/changelog/model-deprecations/2353 | L | 2026-12-31 |
| retire-35-1231 | https://docs.qwencloud.com/changelog/model-deprecations/qwen3.5-legacy-models | L | 2026-12-31 |
| ms-retire-1231 | https://www.alibabacloud.com/help/en/model-studio/model-depreciation | L | 2026-12-31 |
| live-1231 | https://docs.qwencloud.com/developer-guides/speech/qwen-audio-live | L | 2026-12-31 |
| ms-live-1231 | https://www.alibabacloud.com/help/en/model-studio/qwen-audio-live | L | 2026-12-31 |
| tts-1231 | https://docs.qwencloud.com/developer-guides/speech/tts-models | L | 2026-12-31 |
| prices-1231 | https://docs.qwencloud.com/developer-guides/getting-started/model-prices | L | 2026-12-31 |
