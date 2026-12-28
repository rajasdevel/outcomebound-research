---
last_checked: 2026-10-03
volatility: VOLATILE (a provider's catalogue, prices, limits and feature support change often)
kind: first-party lab API
sources:
  - https://developers.openai.com/api/docs/deprecations (read 2026-12-28)
  - https://developers.openai.com/api/docs/deprecations#update-to-openais-self-serve-fine-tuning (read 2026-12-20)
  - https://developers.openai.com/api/reference/resources/admin/subresources/organization (read 2026-12-07)
  - https://developers.openai.com/api/docs/guides/health-alerts (read 2026-12-03)
  - https://developers.openai.com/api/docs/models
  - https://developers.openai.com/api/docs/models/gpt-6-astra
  - https://developers.openai.com/api/docs/guides/latest-model
  - https://developers.openai.com/api/docs/guides/rate-limits
  - https://developers.openai.com/api/docs/guides/your-data
  - https://developers.openai.com/api/docs/pricing
  - https://developers.openai.com/api/docs/guides/batch
  - https://developers.openai.com/api/docs/guides/structured-outputs
  - https://developers.openai.com/api/docs/libraries
  - https://developers.openai.com/api/docs/models/gpt-oss-120b
  - https://developers.openai.com/api/docs/models/gpt-oss-20b
  - https://developers.openai.com/api/docs/models/chat-latest
  - https://developers.openai.com/api/docs/guides/decisions
  - https://developers.openai.com/api/docs/guides/ultrafast-mode
  - https://developers.openai.com/api/docs/changelog
  - https://developers.openai.com/api/docs/models/gpt-6.1-sol
  - https://developers.openai.com/api/docs/guides/fast-mode
  - https://developers.openai.com/api/docs/deprecations
  - https://developers.openai.com/api/docs/guides/chatgpt-api-credits (read 2026-10-31)
  - https://developers.openai.com/api/docs/models/all (read 2026-11-03)
  - https://developers.openai.com/api/docs/guides/tools-connectors-mcp (read 2026-11-03)
  - https://developers.openai.com/blog/designing-failover-across-openai-model-providers (read 2026-11-03)
  - https://developers.openai.com/api/reference/overview (read 2026-11-03)
  - https://developers.openai.com/api/reference/workload-identity-federation (read 2026-11-03)
  - https://developers.openai.com/api/reference/resources/uploads/methods/create (read 2026-11-03)
  - https://openai.com/index/introducing-gpt-6-2-astra-sol/ (read 2026-11-24)
  - https://developers.openai.com/api/docs/models/gpt-6.2-astra (read 2026-11-24)
  - https://developers.openai.com/api/docs/models/gpt-6.2-sol (read 2026-11-24)
  - https://developers.openai.com/api/docs/guides/latest-model (read 2026-11-24)
  - https://developers.openai.com/api/docs/pricing (read 2026-11-24)
  - https://developers.openai.com/api/docs/guides/background (read 2026-11-24)
  - https://developers.openai.com/api/docs/models/all (read 2026-11-24)
  - https://developers.openai.com/api/docs/changelog (read 2026-11-24)
  - https://developers.openai.com/api/docs/changelog.md (read 2026-12-22)
  - https://developers.openai.com/api/docs/pricing.md (read 2026-12-22)
  - https://developers.openai.com/api/docs/deprecations.md (read 2026-12-22)
  - https://developers.openai.com/api/docs/models/gpt-6.3-astra.md (read 2026-12-22)
  - https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra.md (read 2026-12-22)
  - https://developers.openai.com/api/docs/guides/prompt-caching.md (read 2026-12-22)
  - https://developers.openai.com/api/docs/guides/flex-processing.md (read 2026-12-22)
  - https://developers.openai.com/api/docs/guides/fast-mode.md (read 2026-12-22)
  - https://developers.openai.com/api/docs/guides/background.md (read 2026-12-22)
  - https://developers.openai.com/api/docs/guides/persistent-reasoning.md (read 2026-12-22)
  - https://developers.openai.com/api/docs/models/gpt-6.3-astra (read 2026-12-22)
  - https://developers.openai.com/api/docs/guides/persistent-reasoning (read 2026-12-22)
  - https://developers.openai.com/api/docs/changelog (read 2026-12-22)
---

# OpenAI API

first-party lab API

OpenAI trains the GPT models and serves them through its own platform at developers.openai.com, with two generative text endpoints, Responses and Chat Completions, a Batch API, and separate model families for images, speech, embeddings and moderation. Chat Completions is the request shape that most other providers imitate when they call themselves OpenAI-compatible; here it is the original, and the Responses API is the one OpenAI steers reasoning models to. [models, latest]

## Models offered

**GPT-6.3 Astra in the API [as-of 2026-12-22].** OpenAI released `gpt-6.3-astra` in Responses and
Chat Completions on 2026-12-11. Its model page lists a 1,050,000-token context window, 922,000
maximum input tokens, 128,000 maximum output tokens and fixed reasoning effort of `low`, `medium`,
`high`, `xhigh` or `max`. L [refresh-dec19-1]
([model page](https://developers.openai.com/api/docs/models/gpt-6.3-astra) and
[changelog](https://developers.openai.com/api/docs/changelog), read 2026-12-22).

The GPT-6.2 guide leads with GPT-6.2 Astra and GPT-6.2 Sol [as-of 2026-11-24] L [gpt62-guide]. The API catalogue still lists GPT-6 Astra and GPT-6.1 Sol [gpt62-catalogue]. Terra has a 1,050,000-token window, 128,000 maximum output tokens and image input [terra-oct27]. The model catalogue also lists specialist models (a cybersecurity set and a life-sciences model, GPT-Rosalind), image generation, realtime, transcription and speech models; embeddings and moderation models are linked from the page's navigation. The main model overview does not list the two open-weight gpt-oss models; the all-models catalogue lists both [as-of 2026-11-03] L [models-all-nov03]. They also have their own model pages. [models, astra, oss120, oss20] The latest-model guide now covers GPT-6.3 Astra [as-of 2026-12-22] [guide63-dec22].

| Model file | API id | Note |
| --- | --- | --- |
| [GPT-6.3 Astra](../models/openai/gpt-6.3-astra.md) | `gpt-6.3-astra` | complex coding, visual design and research; released 2026-12-11 [as-of 2026-12-22] [changelog-dec22, astra63-dec22] |
| [GPT-6.2 Astra](../models/openai/gpt-6.2-astra.md) | `gpt-6.2-astra` | general availability from 2026-11-17, for demanding work [gpt62-launch, gpt62-changelog] |
| [GPT-6.2 Sol](../models/openai/gpt-6.2-sol.md) | `gpt-6.2-sol` | general availability from 2026-11-17, for everyday work and agents [gpt62-launch, gpt62-changelog] |
| [GPT-6 Astra](https://github.com/rajasdevel/outcomebound-research/blob/6ebf4b829a0740d2ddec3e2248df950949a7cd4e/models/openai/gpt-6-astra.md) | `gpt-6-astra` | $10 in, $1 cached, $50 out per Mtok on its page |
| [GPT-6.1 Sol](../models/openai/gpt-6.1-sol.md) | `gpt-6.1-sol` | listed on the catalogue as near-Astra at lower cost |
| [GPT-6.1 Terra](../models/openai/gpt-6.1-terra.md) | `gpt-6.1-terra` | visual reasoning, computer use and writing [as-of 2026-10-27] L [terra-oct27] |
| GPT-6 Sol | `gpt-6-sol` | existing API model page lists GPT-6.1 Sol as a successor |
| [GPT-6 Luna](../models/openai/gpt-6-luna.md) | `gpt-6-luna` | the efficient, high-volume model; Decisions is generally available [as-of 2026-10-27] [decisions-oct27] |
| [Chat Latest](../models/openai/chat-latest.md) | `chat-latest` | rolling Instant alias; snapshot updated 2026-11-24 [as-of 2026-11-25] L [api-nov25] |
| GPT-5.6 Sol | `gpt-5.6-sol` | previous generation |
| [GPT-5.6 Terra](../models/openai/gpt-5.6-terra.md) | `gpt-5.6-terra` | previous generation |
| [GPT-5.6 Luna](../models/openai/gpt-5.6-luna.md) | `gpt-5.6-luna` | previous generation |
| [GPT-Live-1.2](../models/openai/gpt-live-1.2.md) | `gpt-live-1.2` | voice with live video input (video needs WebRTC), from 2026-12-18 [as-of 2026-12-22] [changelog-dec22] |
| [GPT-Image-2.6 Sunburst](../models/openai/gpt-image-2.6-sunburst.md), [GPT-Image-2.6 Flare](../models/openai/gpt-image-2.6-flare.md) | `gpt-image-2.6-sunburst`, `gpt-image-2.6-flare` | image generation and editing, from 2026-11-04 [as-of 2026-12-22] [changelog-dec22] |
| [gpt-oss-120b](../models/openai/gpt-oss-120b.md), [gpt-oss-20b](../models/openai/gpt-oss-20b.md) | `gpt-oss-120b`, `gpt-oss-20b` | open-weight models with a 131,072-token window and no price on their model pages; hosted availability and endpoint support are UNVERIFIED [as-of 2026-11-03] L [oss120-nov03, oss20-nov03] |

The lineage, knowledge cutoffs and the effort levels each model accepts are in the [maker README](../models/openai/README.md). [astra]

## API surface

- **Protocols.** Its own two: Responses (`/v1/responses`) and Chat Completions (`/v1/chat/completions`), plus Batch, Files, embeddings, moderation, image, audio and Realtime endpoints. The Assistants API shut down on 2026-08-26; the replacements are Responses and Conversations. Its entries in the retention table are historical. [as-of 2026-10-09] L [deprecations-oct09, changelog-oct09] The GPT-6 models take Chat Completions, Responses and Batch, and not Realtime, Assistants or fine-tuning. [your-data, astra]
- **GPT-6.2 endpoints and tools [as-of 2026-11-24].** Both model ids are available in Responses, Chat Completions and Batch. Use Responses for tool calling and the Multi-agent beta. The model pages list streaming, structured outputs, image input and prompt caching. L [gpt62-guide, gpt62-astra-api, gpt62-sol-api]
- **Live [as-of 2026-11-24].** The separate Live API serves [GPT-Live 1.1](../models/openai/gpt-live-1.1.md)
  and [GPT-Live 1](https://github.com/rajasdevel/outcomebound-research/blob/6ebf4b829a0740d2ddec3e2248df950949a7cd4e/models/openai/gpt-live-1.md) over WebRTC, WebSocket, and SIP. WebRTC can
  keep a session connected in standby with the active model paused. L,
  [API changelog](https://developers.openai.com/api/docs/changelog#nov-19) and
  [Live sessions guide](https://developers.openai.com/api/docs/guides/live-conversations#configure-standby).
  The API also serves [GPT-Live-1.2](../models/openai/gpt-live-1.2.md), whose video input needs WebRTC, and has
  deprecated `gpt-live-1` (shutdown 2027-06-01) [as-of 2026-12-22] [changelog-dec22, deprecations-dec22].
- **Healthcare configurations [as-of 2026-11-25].** On 2026-11-24, OpenAI added
  `gpt-6.2-astra-healthcare`, `gpt-6.2-sol-healthcare`, `gpt-6-astra-healthcare` and
  `gpt-6.1-sol-healthcare` to Responses. The configurations use a harness for clinical
  questions. When they use web search, it uses a dedicated index of medical sources.
  OpenAI lists promotional rates through at least 2026-12-31. L [api-nov25, prices-nov25]
  On 2026-12-11 OpenAI added configurations for GPT-6.3 Astra, GPT-6.1 Terra and GPT-6 Luna in Responses, for eligible customers [as-of 2026-12-22] [changelog-dec22].
- **Endpoint limits by model.** In Chat Completions, GPT-6 Astra, GPT-6.1 Sol and GPT-6.1 Terra accept no tools [as-of 2026-10-27] L [guide-oct27], and GPT-6 Sol and GPT-6 Luna accept tools only with `reasoning_effort: "none"`. Tool calling with reasoning on needs the Responses API. [latest]
- **Decisions [as-of 2026-10-27].** Generally available at `POST /v1/decisions`, currently with `gpt-6-luna`; it supports up to 400 questions and shared-input caching. L [decisions-oct27].
  Shared text/image input is judged through `predicate`, `choice` and `score` questions. It returns
  typed answers, including possible refusals; a generated JSON object or tool request uses Responses
  instead. L [decisions-oct09]. See [decision models](../practices/decision-models.md).
- **Responses MCP [as-of 2026-11-03].** OpenAI says `connector_id` is deprecated for models released after 2026-09-01; existing models retain connector support. In Responses, use `server_url` for a remote MCP server or `tunnel_id` for a private server through Secure MCP Tunnel. OpenAI requests approval before data is shared by default. For authenticated servers, Responses does not retain the supplied `authorization` value; send it on each creation request. L [mcp-nov03].
- **Auth [as-of 2026-11-03].** The API accepts a bearer API key or a short-lived workload identity federation token. The API reference documents `OpenAI-Organization` and `OpenAI-Project` headers for users with multiple organisations or legacy user keys that access projects. Federation tokens use a mapped service account and cannot call Admin API endpoints. L [api-overview-nov03, federation-nov03].
- **SDKs.** Official clients for JavaScript, Python, .NET, Java, Go and Ruby. Microsoft publishes separate Azure OpenAI client libraries for .NET, JavaScript, Java and Go. [libraries]
- **Model ids.** Plain names with no vendor prefix (`gpt-6-astra`, `gpt-6.1-sol`). The Astra page lists one snapshot and no dated id. [astra, models]

### Self-serve fine-tuning shutdown [as-of 2026-12-20]

OpenAI shut down the self-serve fine-tuning API and its dashboard tab on December
15, 2026. The listed endpoints return HTTP 410, including endpoints for jobs
and checkpoint permission management. Existing checkpoint permissions remain
in place. Existing fine-tuned models remain usable for inference until their
base models shut down. L [refresh-dec20-5].

## Feature parity

For a first-party API, parity means differences between endpoints and between OpenAI's own models, and the maker README records what other routes (Amazon Bedrock, Microsoft Foundry) list. [latest]

- **Persistent reasoning beta [as-of 2026-12-22].** In Responses, GPT-6.3 Astra can work on one turn
  under a deadline. Set `reasoning.experimental.persistent.deadline` to `"24h"` (no other value works),
  include the hosted `clock` tool and leave out `reasoning.effort`. The deadline is not a hard stop:
  queue time in background mode and time spent waiting for tools count toward it, and OpenAI can finish a model
  step that began before it. If the time ends before the next step, the response is `incomplete` with the
  reason `reasoning_deadline_exceeded`. The mode does not support the Conversations API, the `truncation`
  parameter or multi-agent in Responses. Account access and runtime behavior are UNVERIFIED.
  L [refresh-dec19-2] ([guide](https://developers.openai.com/api/docs/guides/persistent-reasoning),
  read 2026-12-22).
- **GPT-6.2 limits and effort [as-of 2026-11-24].** Each model takes text and images and returns text. Each lists 1,050,000 context tokens, 922,000 maximum input tokens and 128,000 maximum output tokens. OpenAI recommends `medium` to start and `low` to replace `none` or `minimal`. The GPT-6.2 guide lists the sampling parameters to omit. L [gpt62-astra-api, gpt62-sol-api, gpt62-guide]
- **Reasoning and effort [as-of 2026-11-03].** Astra and 6.1 Sol support `low`, `medium`, `high`, `xhigh` and `max`, but not `none`; 6.1 Terra, GPT-6 Sol and Luna also support `none`. With effort above `none`, remove `temperature`, `top_p` and `top_logprobs`, also `logprobs` in Chat Completions or `message.output_text.logprobs` from `include` in Responses. Reasoning summaries are opt-in; the reasoning guide says raw reasoning is not returned for its reasoning models. The maker README has the persisted-reasoning and `configuration_update` details. L [guide-nov03, reasoning-nov03] GPT-6.3 Astra takes `low` to `max`, or, in the Responses API, persistent reasoning (beta) with effort unset [as-of 2026-12-22] [astra63-dec22, persistent-dec22].
- **Tools.** In the Responses API the model page lists web search, file search, image generation, code interpreter, hosted shell, apply patch, skills, computer use, MCP and tool search for Astra. The maker README describes programmatic tool calling, async tool calling and a multi-agent mode; the multi-agent support list does not cover every model. [astra]
- **Structured output [as-of 2026-11-03].** `response_format: {type: "json_schema"}` in Chat Completions and `text.format` in Responses use a supported JSON Schema subset; strict mode also constrains function calls. The guide's `response_format` section says first use of a schema adds latency for fine-tuned models and not for other models; other examples in the same guide state the first-use latency without that qualification. Runtime behaviour is UNVERIFIED. Refusals and incomplete responses need separate handling. JSON mode aims for valid JSON rather than schema adherence. L [structured-nov03]
- **Caching [as-of 2026-11-03]; read rates [as-of 2026-12-22].** Cached input costs 10 percent of input on most GPT-5.6 and later models, GPT-6 Astra and GPT-6 Luna included, and 5 percent on GPT-6.3 Astra, GPT-6.2 Astra, GPT-6.1 Sol and GPT-6.1 Terra, among others [cache-dec22, pricing-dec22]. For GPT-5.6 and later in Responses, `ttl` selects a minimum cache lifetime of 30 minutes or 12 hours, not a deletion deadline. Explicit mode writes only selected eligible breakpoints; without one it neither reads nor writes the cache. Implicit mode selects an eligible message ending and can also use explicit breakpoints. L [pricing-nov03, cache-nov03]. The maker README has more cache details.
- **Batch [as-of 2026-11-03].** The Batch API covers Responses, Chat Completions, legacy Completions, embeddings, moderation and image generation and edit requests at half price with a 24-hour completion window, up to 50,000 requests and 200 MB per file. Unfinished requests in an expired batch are cancelled; output files are deleted 30 days after completion. L [batch-nov03]
- **Long context [as-of 2026-11-03].** The Astra page lists a 1,050,000-token context window and 128,000 maximum output tokens; it does not state 922,000 as a universal input limit. Requests above 272,000 input tokens bill at the long-context rate (see Pricing). L [astra-nov03, pricing-nov03]
- **Vision.** Image input on the lead models; image generation as separate models. [models, astra] The current image models are [Sunburst](../models/openai/gpt-image-2.6-sunburst.md) and [Flare](../models/openai/gpt-image-2.6-flare.md); GPT-6.3 Astra also takes audio and reads video in Responses [as-of 2026-12-22] [changelog-dec22].
- **Streaming.** Listed as supported on the Astra page. [astra]

## Pricing

**GPT-6.2 [as-of 2026-11-24].** Standard short-context rates per million tokens are $8 input, $0.40 cached input and $40 output for Astra, and $2 input, $0.10 cached input and $10 output for Sol. A request above 272,000 input tokens pays double the input and cache rates and 1.5 times the output rate on the whole request. Batch costs half and Fast costs twice the applicable Standard rate. Ultrafast costs three times Standard through 2027-02-28 and six times Standard from 2027-03-01, Pacific time. Both models launch without Flex. Eligible, non-streaming Standard Responses background requests in the public beta cost 30 percent less for a two-hour completion window and 40 percent less for an eight-hour window. L [gpt62-pricing, gpt62-guide, gpt62-background]

Per token with five pricing modes on one pricing page: Standard; Batch and Flex at 50 percent off most models; Fast, which the page says was the renamed Priority processing from 2026-07-30 and which it prices per model (the Astra page gives 2 times the applicable rate); and Ultrafast. **[as-of 2026-10-09]** Ultrafast costs 6 times Standard on both GPT-6 Astra and GPT-6.1 Sol. Sol short-context prices per Mtok are $12 input, $0.60 cached input, $15 cache write and $60 output; long-context prices are $24, $1.20, $30 and $90. L [pricing-oct09, ultrafast-oct09]. On Astra, requests above 272,000 input tokens pay 2 times the input and cached-input rates and 1.5 times the output rate. **[as-of 2026-12-22]** Cached input costs 10 percent of input on most GPT-5.6 and later models, GPT-6 Astra and GPT-6 Luna included, and 5 percent on GPT-6.3 Astra, GPT-6.2 Astra, GPT-6.1 Sol and GPT-6.1 Terra, among others [cache-dec22, pricing-dec22]. **[as-of 2026-10-27]** On supported Responses models, 30-minute writes cost 1.25 times input and 12-hour writes 2.5 times input, as total rates [pricing-oct27, cache-oct27]. Regional processing, which the page also calls data residency, adds 10 percent for models released on or after 2026-03-05, and FedRAMP endpoints take the same 10 percent from 2026-11-01 [as-of 2026-11-03] L [pricing-nov03]. Tools bill separately: web search $10 per 1,000 calls plus content tokens, file search $0.10 per GB-day (1 GB free) plus $2.50 per 1,000 calls, Hosted Shell and Code Interpreter containers $0.03 to $1.92 per 20-minute equivalent, depending on memory. Eligible container sessions bill per minute with a 5-minute minimum [as-of 2026-10-09] L [pricing-oct09]. The page now lists GPT-5.6 Sol at $5 input and $30 output at Standard up to 272,000 input tokens (cached input included), and $10 and $45 on the whole request above that, with no promotional rate for it [as-of 2026-12-22] [pricing-dec22]. It lists no general free tier or starter credit. Per-model prices are in the model files. [pricing]

**Tier changes [as-of 2026-12-22].** Flex is unavailable on GPT-6.3 Astra and GPT-6.2 Astra, among others, and OpenAI will not add it to future models. Discounted background windows (public beta) also include GPT-6.3 Astra, GPT-6.1 Terra and GPT-6 Luna. On every supported model they need a background Responses request without streaming, at Standard processing; with `service_tier: auto` the discount applies only if the API selects Standard. GPT-6.3 Astra has no Ultrafast tier. L [pricing-dec22, flex-dec22, background-dec22, guide63-dec22].

**API credits for ChatGPT subscribers [as-of 2026-11-03].** From 2026-10-28, an owner of an eligible, paid ChatGPT Pro or Business subscription can link it to an API organization that the same person owns and claim monthly API credits. The subscription must be at least seven days old and the linked accounts must use the same email address. The amounts are $100, $200 or $500 for the three Pro tiers, and $20 per paid Business Standard seat or $100 per paid Business Premium seat, with a pooled cap of $500 for each Business workspace each month. Unused credits expire at the end of the billing cycle. The first grant is prorated; a Business workspace that pays annually upfront receives a full year in one grant that expires at the end of the annual billing cycle, with a $6,000 cap per annual cycle. L [credits-nov03] The credits do not cover Codex use through API keys. When no free or purchased credit remains, requests fail with HTTP 429 and code `credit_balance_exhausted`. This is a subscription benefit, not a free API tier. L [changelog-oct31, credits-oct31]

**Legal configuration [as-of 2026-11-03].** The pricing page lists `gpt-6-astra-law` as a legal model configuration at $10 input, $1 cached input and $50 output per million tokens. It says the promotional price lasts at least through 2026-12-31. The listing does not establish its access, API compatibility, release date or whether it is a separate model. L [pricing-nov03].

**Decisions pricing [as-of 2026-10-27].** `/v1/decisions` with GPT-6 Luna costs $0.10 per Mtok of uncached input. Cache reads and writes use the standard Luna cache rates; output is not charged. Long-context input and regional processing multipliers apply. L [decisions-oct27].

## Limits and data

- **GPT-6.2 rate limits and residency [as-of 2026-11-24].** Both model pages list Standard Build, Launch and Grow rates of 5,000, 10,000 and 15,000 RPM, and 1 million, 4 million and 40 million TPM, respectively. Discounted background requests share a pool with Batch. Both models list US and EU residency for Standard, Fast and Batch. Ultrafast residency is US only. Approved organizations can use Zero Data Retention on eligible endpoints and features. L [gpt62-astra-api, gpt62-sol-api, gpt62-guide, gpt62-background]

- **Rate limits [as-of 2026-10-09].** Limits use requests, tokens or images per minute, with other
  time units for some models. Batch counts queued input tokens in a separate pool; some families
  share limits. The October 6 change replaces five numbered paid tiers with Build, Launch and Grow,
  reached after $5, $100 and $500 in total credit purchases. Their monthly usage ceilings are $500,
  $5,000 and $200,000. The rate guide also lists a Free usage ceiling of $100 for allowed geographies;
  this is not a grant of free credits or proof that a selected model supports Free. Standard Astra/Sol
  limits are 5,000/10,000/15,000 RPM and 1/4/40 million TPM. Ultrafast has a separate pool: Astra
  0.5/1/5 million TPM, Sol 1/4/40 million TPM. Organization limits and response headers are the
  operational source for a caller. L [rate-oct09, changelog-oct09, ultrafast-oct09].
- **Regions and residency [as-of 2026-11-03].** The data guide lists storage in the US, Europe, Australia, Canada, Japan, India, Singapore, South Korea, the UK and the UAE. It lists regional processing in the US and Europe, and in the UAE for selected endpoints and models. Non-US regions need approved abuse-monitoring controls and a Modified Retention amendment; the UAE requires additional approval. L [data-nov03]. Fast mode supports EU data residency on GPT-6.1 Sol, GPT-6.1 Terra and GPT-6 Luna, and not on GPT-6 Astra or GPT-6 Sol. GPT-6.3 Astra and GPT-6.2 Astra support US and EU residency with Fast mode [as-of 2026-12-22] [fast-dec22]. Ultrafast supports US residency or global processing on GPT-6 Astra, and US/EU residency or global processing on GPT-6.1 Sol. Eligibility and contractual requirements still apply. L [fast-oct09, ultrafast-oct09]
- **End of Fast mode with EU data residency for three older models [as-of 2026-12-28].** On January 11, 2027, OpenAI ends Fast mode (`service_tier: fast` or `priority`) with EU data residency for three models: GPT-5.4, GPT-5.4 mini and GPT-5.2. It names two replacements: keep the model and use Standard processing (`service_tier: default`), or move to the GPT-6.2 family. The page does not say what a Fast request with EU residency returns after that date. L [refresh-dec28-10].
- **Retention and training [as-of 2026-11-03].** API data is not used for training unless the customer opts in. Default abuse-monitoring logs are retained up to 30 days, with stated exceptions. Responses application state is retained for at least 30 days by default or with `store: true`; it is distinct from abuse logs. The Batch guide says output files are deleted 30 days after completion. The upload reference says `purpose=batch` files expire after 30 days by default and other uploaded files persist until deleted, unless an expiration policy is set. Zero Data Retention and Modified Abuse Monitoring need prior approval; ZDR forces `store` to false, but endpoint and feature exceptions apply. Data sent to an MCP server follows that server's retention policy. L [data-nov03, batch-nov03, uploads-nov03]. The retention table still has entries for Assistants logs and state, but that API is retired [as-of 2026-10-09] L [deprecations-oct09, changelog-oct09].

### Organization API settings [as-of 2026-12-07]

OpenAI documents Admin API controls for the organization profile, optional service tiers,
and creation of user-owned project keys and service-account keys. The service-tier setting
accepts a list of `flex`, `fast`, and `ultrafast`. An empty list allows only Standard.
`all` includes future tiers. Project settings and tier eligibility still apply. Key settings
control creation of new keys. Account access and live enforcement are UNVERIFIED.
L [refresh-dec7-1].

### Custom API health alerts [as-of 2026-12-03]

OpenAI documents custom health rules for error rates, prompt-cache hit rates, approaching a rate
limit, and capacity fallback from Fast to Standard. Rules can notify by email and eligible webhooks
when they trigger or resolve. The webhook carries a notification ID. Retrieving the measurement
and threshold requires an organization Admin API key, including for project-owned alerts.
Prompt-cache hit rate measures the share of input tokens served from cache. L [refresh-dec3-10].
Delivery and account access are UNVERIFIED.

## Notes for agents and harnesses

- **GPT-6.2 conversation state [as-of 2026-11-24].** Put stable developer guidance first in Responses `input`. The API appends top-level `instructions` after `input`. Keep the history prefix unchanged to retain reasoning items and cache eligibility. Certain model, user and organization changes can also cause reasoning items to be dropped. In eligible Zero Data Retention use, replay prior output items in order, including encrypted reasoning items. L [gpt62-guide]

- **Tools with reasoning need Responses [as-of 2026-11-03].** Tool calling on Astra, 6.1 Sol and 6.1 Terra requires Responses. GPT-6 Sol and Luna support function calling in Chat Completions only with effort `none`. L [guide-nov03]
- **Sampling parameters and effort `none`.** OpenAI's page says `temperature`, `top_p`, `top_logprobs` (and `logprobs` on Chat Completions) are removed once effort is above `none`. Its effort lists give Astra and 6.1 Sol no `none` and no GPT-6 model a `minimal`, so an effort map that sends `none` or `minimal` for a cheap setting fails on those two. [latest]
- **Effort mapping.** OpenAI's pages name levels from `none` to `max`, and each model accepts a subset. A generic low, medium or high setting uses names that exist here, but the same name on another vendor's scale is not the same amount of work; no source compares them.
- **Reasoning tokens count against the output cap.** The maker README records that they occupy the window and bill as output, and that a response that hits `max_output_tokens` can end with status `incomplete` before any visible text.
- **Stateless use needs replay.** With `store: false` or under ZDR, reasoning items carry encrypted content that goes back with the other output items (maker README).
- **Cost steps up past 272,000 input tokens** because the whole request reprices at the higher rate. [pricing]
- **Batch is half price** and uses a separate rate pool; the 24-hour window is a maximum and not a promise of speed. [batch]
- **Other hosts copy Chat Completions, not Responses.** A client written to the Responses API does not run unchanged on a host that only copies Chat Completions; the other provider's parity section says which it offers. [models]

**Provider failover [as-of 2026-11-03].** OpenAI advises testing each approved route for the needed model, API, tools, region, data controls, capacity and behaviour before failover. A switch does not itself resume an Agents API session or reconcile earlier actions. Retry only when the operation can be repeated safely; resolve uncertain tool actions before a restart. Its guidance excludes automatic switching for access errors, refusals, exhausted quota or credits, and unknown errors. These are vendor recommendations, not a measured availability guarantee. L [failover-nov03].

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| models | https://developers.openai.com/api/docs/models | L | 2026-10-03 |
| astra | https://developers.openai.com/api/docs/models/gpt-6-astra | L | 2026-10-03 |
| latest | https://developers.openai.com/api/docs/guides/latest-model | L | 2026-10-03 |
| rate | https://developers.openai.com/api/docs/guides/rate-limits | L | 2026-10-03 |
| your-data | https://developers.openai.com/api/docs/guides/your-data | L | 2026-10-03 |
| pricing | https://developers.openai.com/api/docs/pricing | L | 2026-10-03 |
| batch | https://developers.openai.com/api/docs/guides/batch | L | 2026-10-03 |
| structured | https://developers.openai.com/api/docs/guides/structured-outputs | L | 2026-10-03 |
| libraries | https://developers.openai.com/api/docs/libraries | L | 2026-10-03 |
| oss120 | https://developers.openai.com/api/docs/models/gpt-oss-120b | L | 2026-10-03 |
| oss20 | https://developers.openai.com/api/docs/models/gpt-oss-20b | L | 2026-10-03 |

Partial correction sources:

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| chat-oct09 | https://developers.openai.com/api/docs/models/chat-latest | L | 2026-10-09 |
| decisions-oct09 | https://developers.openai.com/api/docs/guides/decisions | L | 2026-10-09 |
| ultrafast-oct09 | https://developers.openai.com/api/docs/guides/ultrafast-mode | L | 2026-10-09 |
| pricing-oct09 | https://developers.openai.com/api/docs/pricing | L | 2026-10-09 |
| rate-oct09 | https://developers.openai.com/api/docs/guides/rate-limits | L | 2026-10-09 |
| changelog-oct09 | https://developers.openai.com/api/docs/changelog | L | 2026-10-09 |
| fast-oct09 | https://developers.openai.com/api/docs/guides/fast-mode | L | 2026-10-09 |
| deprecations-oct09 | https://developers.openai.com/api/docs/deprecations | L | 2026-10-09 |
| terra-oct27 | https://developers.openai.com/api/docs/models/gpt-6.1-terra | L | 2026-10-27 |
| decisions-oct27 | https://developers.openai.com/api/docs/guides/decisions | L | 2026-10-27 |
| guide-oct27 | https://developers.openai.com/api/docs/guides/latest-model | L | 2026-10-27 |
| pricing-oct27 | https://developers.openai.com/api/docs/pricing | L | 2026-10-27 |
| cache-oct27 | https://developers.openai.com/api/docs/guides/prompt-caching | L | 2026-10-27 |
| changelog-oct31 | https://developers.openai.com/api/docs/changelog | L | 2026-10-31 |
| credits-oct31 | https://developers.openai.com/api/docs/guides/chatgpt-api-credits | L | 2026-10-31 |
| models-all-nov03 | https://developers.openai.com/api/docs/models/all | L | 2026-11-03 |
| mcp-nov03 | https://developers.openai.com/api/docs/guides/tools-connectors-mcp | L | 2026-11-03 |
| pricing-nov03 | https://developers.openai.com/api/docs/pricing | L | 2026-11-03 |
| failover-nov03 | https://developers.openai.com/blog/designing-failover-across-openai-model-providers | L | 2026-11-03 |
| credits-nov03 | https://developers.openai.com/api/docs/guides/chatgpt-api-credits | L | 2026-11-03 |
| structured-nov03 | https://developers.openai.com/api/docs/guides/structured-outputs | L | 2026-11-03 |
| api-overview-nov03 | https://developers.openai.com/api/reference/overview | L | 2026-11-03 |
| federation-nov03 | https://developers.openai.com/api/reference/workload-identity-federation | L | 2026-11-03 |
| data-nov03 | https://developers.openai.com/api/docs/guides/your-data | L | 2026-11-03 |
| batch-nov03 | https://developers.openai.com/api/docs/guides/batch | L | 2026-11-03 |
| uploads-nov03 | https://developers.openai.com/api/reference/resources/uploads/methods/create | L | 2026-11-03 |
| cache-nov03 | https://developers.openai.com/api/docs/guides/prompt-caching | L | 2026-11-03 |
| guide-nov03 | https://developers.openai.com/api/docs/guides/latest-model | L | 2026-11-03 |
| astra-nov03 | https://developers.openai.com/api/docs/models/gpt-6-astra | L | 2026-11-03 |
| oss120-nov03 | https://developers.openai.com/api/docs/models/gpt-oss-120b | L | 2026-11-03 |
| oss20-nov03 | https://developers.openai.com/api/docs/models/gpt-oss-20b | L | 2026-11-03 |
| reasoning-nov03 | https://developers.openai.com/api/docs/guides/reasoning | L | 2026-11-03 |
| gpt62-launch | https://openai.com/index/introducing-gpt-6-2-astra-sol/ | L | 2026-11-24 |
| gpt62-astra-api | https://developers.openai.com/api/docs/models/gpt-6.2-astra | L | 2026-11-24 |
| gpt62-sol-api | https://developers.openai.com/api/docs/models/gpt-6.2-sol | L | 2026-11-24 |
| gpt62-guide | https://developers.openai.com/api/docs/guides/latest-model | L | 2026-11-24 |
| gpt62-pricing | https://developers.openai.com/api/docs/pricing | L | 2026-11-24 |
| gpt62-background | https://developers.openai.com/api/docs/guides/background | L | 2026-11-24 |
| gpt62-catalogue | https://developers.openai.com/api/docs/models/all | L | 2026-11-24 |
| gpt62-changelog | https://developers.openai.com/api/docs/changelog | L | 2026-11-24 |
| api-nov25 | https://developers.openai.com/api/docs/changelog | L | 2026-11-25 |
| prices-nov25 | https://developers.openai.com/api/docs/pricing#healthcare-model-configurations | L | 2026-11-25 |

Partial corrections, read 2026-12-22:

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| changelog-dec22 | https://developers.openai.com/api/docs/changelog.md | L | 2026-12-22 |
| deprecations-dec22 | https://developers.openai.com/api/docs/deprecations.md | L | 2026-12-22 |
| astra63-dec22 | https://developers.openai.com/api/docs/models/gpt-6.3-astra.md | L | 2026-12-22 |
| guide63-dec22 | https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra.md | L | 2026-12-22 |
| cache-dec22 | https://developers.openai.com/api/docs/guides/prompt-caching.md | L | 2026-12-22 |
| flex-dec22 | https://developers.openai.com/api/docs/guides/flex-processing.md | L | 2026-12-22 |
| fast-dec22 | https://developers.openai.com/api/docs/guides/fast-mode.md | L | 2026-12-22 |
| background-dec22 | https://developers.openai.com/api/docs/guides/background.md | L | 2026-12-22 |
| persistent-dec22 | https://developers.openai.com/api/docs/guides/persistent-reasoning.md | L | 2026-12-22 |
| pricing-dec22 | https://developers.openai.com/api/docs/pricing.md | L | 2026-12-22 |
