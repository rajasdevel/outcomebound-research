---
last_checked: 2026-10-03
volatility: VOLATILE (a provider's catalogue, prices, limits and feature support change often)
kind: router or gateway
sources:
  - https://vercel.com/docs/ai-gateway/models-and-providers/auto-routing (read 2026-12-27)
  - https://vercel.com/changelog/auto-routing-now-available-on-ai-gateway (read 2026-12-27)
  - https://ai-gateway.vercel.sh/v1/models (read 2026-12-27)
  - https://vercel.com/docs/ai-gateway/models-and-providers/session-affinity (read 2026-12-27)
  - https://vercel.com/docs/ai-gateway/models-and-providers/automatic-caching (read 2026-12-27)
  - https://vercel.com/docs/ai-gateway/security-and-compliance/zdr (read 2026-12-25)
  - https://vercel.com/docs/ai-gateway/token-pass (read 2026-12-25)
  - https://vercel.com/docs/ai-gateway/token-pass/models-and-routing (read 2026-12-25)
  - https://vercel.com/changelog/glm-5-4-from-z-ai-is-now-available-on-vercel-token-pass (read 2026-12-25)
  - https://vercel.com/changelog/batch-processing-now-available-on-ai-gateway (read 2026-12-24)
  - https://vercel.com/docs/ai-gateway/models-and-providers/batch-processing (read 2026-12-24)
  - https://vercel.com/docs/ai-gateway/token-pass/models-and-routing (read 2026-12-07)
  - https://vercel.com/changelog/amazon-ergo-1-0-is-now-available-in-token-pass (read 2026-12-07)
  - https://vercel.com/ai-gateway/models/amazon/ergo-1.0 (read 2026-12-07)
  - https://vercel.com/docs/ai-gateway/token-pass (read 2026-12-07)
  - https://vercel.com/changelog/agents-can-now-manage-ai-gateway-through-vercel-mcp (read 2026-11-28)
  - https://vercel.com/docs/ai-gateway
  - https://vercel.com/docs/ai-gateway/models-and-providers
  - https://vercel.com/docs/ai-gateway/pricing
  - https://vercel.com/docs/ai-gateway/security-and-compliance/zdr
  - https://vercel.com/docs/ai-gateway/models-and-providers/reasoning
  - https://vercel.com/docs/ai-gateway/models-and-providers/automatic-caching
  - https://vercel.com/docs/ai-gateway/rate-limits
  - https://vercel.com/docs/ai-gateway/sdks-and-apis
  - https://vercel.com/ai-gateway/models/gpt-6.1-terra
  - https://vercel.com/ai-gateway/models/gpt-6.1-terra-fast
  - https://vercel.com/changelog/amazon-ergo-1-0-is-now-available-in-token-pass (read 2026-12-22)
---

# Vercel AI Gateway

router or gateway

Vercel AI Gateway is a managed gateway, run by Vercel, that sits in front of many model providers and gives an application one key, one bill, request logs, spend budgets and provider failover. It can be called from any infrastructure, not only from Vercel deployments, and is available on all Vercel plans. It is one of the managed counterparts to the self-run proxy in [litellm.md](litellm.md) and the marketplace-style router in [openrouter.md](openrouter.md). [home]

## Models offered

The catalogue covers many makers, and a model can be served by several providers, including its own maker, a cloud and an inference host. The docs give `anthropic/claude-opus-5`, `anthropic/claude-sonnet-5` and `openai/gpt-6-astra` as example ids, and the ZDR changelog links name Claude Opus 5.5 and Sonnet 5.5 as available. Makers in this library that the pages read name or imply include [Anthropic](../models/anthropic/README.md), [OpenAI](../models/openai/README.md), [Google](../models/google/README.md), [xAI](../models/xai/README.md), [DeepSeek](../models/deepseek/README.md), [Alibaba](../models/alibaba/README.md), [Moonshot](../models/moonshot/README.md), [MiniMax](../models/minimax/README.md), [Meta](../models/meta/README.md) and [Mistral](../models/mistral/README.md). The pages also use `spacexai/grok-4.5` as an example id, and list "SpaceXAI" as a provider; whether that is a new name for xAI is not stated in the pages read. The live list is `GET https://ai-gateway.vercel.sh/v1/models`, which needs no key and returns ids, context windows, prices and reasoning controls; `GET /v1/models/{creator}/{model}/endpoints` returns per-provider price, supported parameters, uptime, throughput and latency. The gateway also serves image, video, speech, transcription, realtime, embedding and reranking models. [models, home, zdr]

**GPT-6.1 Terra [as-of 2026-11-03].** The gateway lists an OpenAI route at $1 input, $0.05 cached input, $1.25 cache write and $5 output per million tokens. Its Fast listing is $2, $0.10, $2.50 and $10 respectively. The standard listing also shows Azure at the same displayed rates. The listed US and EU inference options, account access and realized billing were not tested. L [terra-nov03] [terra-fast-nov03].

**Amazon Ergo 1.0 in Token Pass [as-of 2026-12-07].** Vercel lists `amazon/ergo-1.0`
with five providers on its model page. They are Bedrock, Morph, Inference.net,
Boundless, and Pareto Inference. The Bedrock route uses Global cross-Region inference
by default and US Geo through the `geo-us` endpoint. Vercel added Ergo to Token Pass
on 2026-12-04. By default, requests for featured models go first to `token-pass`
while Token Pass credit remains. Vercel says Wafer currently serves this route.
With a standard API key or OIDC token, an `order` or `only` setting that omits
`token-pass` routes to the named providers and bills AI Gateway credits. The
standard credential can also fall back to the normal provider chain. A Token Pass
key uses only the Token Pass provider and fails if the settings omit it.
Default provider order without Token Pass, account access,
and realized billing are UNVERIFIED. L [refresh-dec7-4].
[as-of 2026-12-22] The Token Pass announcement lists Ergo 1.0 with Zero Data Retention. L
[refresh-dec5-10]
([announcement](https://vercel.com/changelog/amazon-ergo-1-0-is-now-available-in-token-pass), read
2026-12-22).

**Token Pass plans [as-of 2026-12-25].** Hobby and Pro teams can buy one of two monthly plans.
Enterprise teams cannot subscribe. Token Pass costs $5 per team and covers up to $100 of usage at
list prices. Token Pass Plus costs $20 and covers up to $200. Vercel scales the first charge and
the first allowance by the number of days before the renewal. All featured models share one
allowance, and its value depends on the model. If a team uses the full monthly allowance of the $5
plan on one model, it covers $100 of GLM 5.3, $75 of GLM 5.4 or $25 of Kimi K3. The $5 plan also
has a fixed five-hour window, which can use at most 20 percent of the monthly allowance. The window
starts on the first request for a featured model when no window is active. Token Pass Plus has no
such window. A team loses any balance that is left when the billing period ends. L
[refresh-dec25-4]

- *GLM 5.4.* On 2026-12-24, Vercel announced this model for the two plans, with the id `zai/glm-5.4`.
  L [refresh-dec25-5]
- *Fallback.* With a standard credential, a request goes to other providers and uses AI Gateway
  credits if the allowance or the window is used up, or if the Token Pass provider returns an error.
  This works only if the team has enough AI Gateway credits and another provider can serve the
  request.
  Vercel does not guarantee zero data retention at the other providers by default. A team can enforce
  it with the team-wide ZDR setting. A Token Pass key does not fall back. It returns 429 at the window
  limit, 403 when the monthly allowance is used up, and the provider error if the Token Pass provider
  fails. L [refresh-dec25-6]

**Auto Routing [as-of 2026-12-27].** On 2026-12-26 Vercel announced a public beta of the model id
`vercel/auto`. A decision model estimates how hard a request is, on four levels. The gateway then puts
the suitable target models in order, by capability and price, and tries them in that order. Vercel
chooses the targets. A team can only narrow them, with its allowlists for models and providers. On
2026-12-27 the public model list named three targets: `google/gemini-4-neon`, `openai/gpt-6.2-sol` and
`google/gemini-helium`. Vercel changes the targets when new models come out, and it advises a direct
model id for work that needs one fixed model, such as evaluations. Runtime behavior is UNVERIFIED. L
[refresh-dec27-1]

- *Conversations.* By default the gateway keeps a conversation on one model and one provider for a
  limited time, so that the prompt cache stays useful. While this choice holds, the rating of a later
  user message can only change the target to a stronger one. A tool result then causes no decision
  call and leaves the model as it is. After the choice expires, all targets are possible again, also
  cheaper ones. L [refresh-dec27-2]
- *Model changes through the message text.* The gateway also looks for a wish to change models in the
  user message. It can go one target up or down, or to the strongest target, but not to a model that
  the user names. A wish for more reasoning effort can also change the model, and the effort setting
  stays the same. If session affinity is on and the request has a session ID, the choice holds for
  later turns, until the user asks for the automatic choice again. A `prompt_cache_key` alone does not
  count as a session ID here. In a product that sends the text of its users to `vercel/auto`, a user
  can thus change the model and the cost (inference). L [refresh-dec27-3]
- *Cost.* There is no fee for the routing itself, but one request can cause two charges: the target
  model and the decision model, `vercel/decision`. A decision call that takes longer than 1.5 seconds
  is not used, but it is still billed. The logs show the cost of a late call, and the response
  metadata does not. The public model list has no entry for `vercel/decision`, and this sweep found no
  price for it. L [refresh-dec27-4]
- *Data.* The gateway sends the decision call only to providers with zero data retention that do not
  train on prompts. For the call to the target model, neither is required by default. To require both
  there, a team that can use ZDR sets `zeroDataRetention: true` and `disallowPromptTraining: true` on
  the request, or turns on the two team-wide settings. L [refresh-dec27-5]
- *Limits.* The id accepts only language-model requests over HTTP. It does not work in batch jobs,
  over WebSocket or with BYOK keys. A client on the AI SDK needs version 6 or later. L
  [refresh-dec27-6]

## API surface

- **Protocols.** Several formats share one key, one set of model ids and one routing layer: the AI SDK (`@ai-sdk/gateway`, and Vercel's Python AI SDK in public beta), OpenAI Chat Completions (`https://ai-gateway.vercel.sh/v1/chat/completions`), the OpenAI Responses API and the provider-neutral OpenResponses format (both at `/v1/responses`), Anthropic Messages (`/v1/messages`, base URL `https://ai-gateway.vercel.sh`), and a Cohere-compatible Rerank API. Embeddings use `/v1/embeddings`. [sdk]
- **Auth.** An AI Gateway API key as a bearer token (the Messages format also accepts `x-api-key`), or, on Vercel deployments, an OpenID Connect token. Your own provider keys can be added (BYOK). [sdk, home]
- **Model ids.** `creator/model-name`, for example `anthropic/claude-sonnet-5`. [models]
- **Gateway options.** Gateway-specific settings travel in `providerOptions.gateway` in the request body (an `extra_body` field in the OpenAI and Anthropic Python SDKs); the TypeScript OpenAI SDK needs the field spread in because its types do not declare it. Examples are `zeroDataRetention`, `caching` and provider ordering. [sdk, zdr]
- **Agents.** A Vercel CLI command (`vercel ai-gateway setup`) configures supported coding agents to route through the gateway. [sdk]

## Feature parity

Which features pass depends on the request format, and the pages say to check per-model support in the catalogue rather than assume it. [sdk]

- **Reasoning and effort.** The catalogue's `reasoning_options` field lists, per model, an effort list, a token-budget range or a toggle; a missing entry means unspecified, not unsupported. Each format has its own field: AI SDK 7 `reasoning` (which does not accept `max`), Chat Completions `reasoning_effort` or a nested `reasoning` object (the nested one wins when both are sent), Messages `thinking` plus `output_config.effort`, Responses `reasoning.effort`. The gateway translates across makers. For OpenAI reasoning models the shared translation maps `max` to `xhigh`. For Claude 4.7 and later it sets adaptive thinking, mapping `minimal` to `low` and `max` to `xhigh`; for Claude 4.6 `minimal` becomes `low` and `xhigh` and `max` become `max`; for Claude 4.5 and earlier (budget-based) the effort becomes a share of maximum output tokens (about 10 percent for `minimal`, 20 for `low`, 50 for `medium` and 80 for both `high` and `xhigh`), clamped to 1,024 to 64,000 tokens; for Gemini 3 and later `low` stays `low` and every other level becomes `high`; for Gemini 2.5 fixed budgets apply (0 for `none`, the model's minimum for `minimal`, 1,024 for `low`, 8,192 for `medium`, 24,576 for `high`, `xhigh` and `max`). A token-budget request to an OpenAI reasoning model is turned into a named effort, so no exact cap is enforced, and Claude 4.7 and later do not accept token budgets. Setting `output_config.effort` or `providerOptions.anthropic.effort` bypasses the shared translation and keeps native `max`. Provider-specific options override a top-level `reasoning` value and are never merged with it. The page says a successful request does not prove the effort level was honoured, and that a positive reasoning-token count shows only that reasoning happened. [reason]
- **Tools, structured output, vision.** Tool calling, structured output (`output` in the AI SDK, `response_format`, `output_config.format` or `text.format`, by format) and image input are available on each format, with different payload shapes that must not be copied between formats. Whether a given model supports them is in the catalogue. [sdk]
- **Prompt caching [as-of 2026-12-27].** With `caching: 'auto'` the gateway marks the prompt for
  models that accept cache markers. Without it, the gateway adds no markers, so Anthropic models need
  `caching: 'auto'` or manual markers. The id `vercel/auto` turns the setting on by itself, and a
  virtual model can contain it. OpenAI, Google and DeepSeek models also cache prompts that have no
  markers. L [refresh-dec27-7]
  - *Positions.* Batch jobs have other rules than the ones given here. For Anthropic (direct, on
    Vertex AI and on Bedrock), MiniMax and Alibaba, the gateway sets two `cache_control` markers. One
    is on the last message. The other is on the message just ahead of the newest user message, or on
    the system message if there is none. Other models get one breakpoint, at the second of these
    positions: GPT-5.6 and later (on OpenAI, Azure and Bedrock), and, on Bedrock, Ergo 1.0, Kimi K3,
    Kimi K3.1 Pro Highspeed, GLM 5.3 and GLM 5.4. If the request has its own breakpoint for these
    models, the gateway adds none. `cache_anchor_items` (Responses format) can add one more marker.
    [refresh-dec27-7]
  - *Lifetime.* An Anthropic entry lasts five minutes by default. `cache_ttl: '1h'` (Responses format)
    selects one hour. The write then costs more, and the read costs the same. [refresh-dec27-7]
  - *Session affinity.* This is on by default. For each model in a session, the gateway stores the
    provider that accepted a request, for a limited time. It tries that provider first for the next
    request to the same model, before the providers in `order` or the result of `sort`. It does not
    add a provider that `only` or a compliance setting excludes, and it does not put a key of Vercel
    before the BYOK keys, or the reverse. The client can send a session ID, for example in the
    `x-session-id` or `x-session-affinity` header. Both headers also go on to the provider, which can
    use them to find its cache. If there is no ID, the gateway can make one from the first messages
    and the tools, for models with prompt caching and for prompts that are long enough to cache. To
    keep a strict `order`, set `sessionAffinity: false` in `providerOptions.gateway`. A cache hit is
    not guaranteed. L [refresh-dec27-8]
- **Batch [as-of 2026-12-24].** Vercel announced batch processing in beta on 2026-12-22. It accepts
  the AI SDK, the OpenAI Batch API (OpenAI models only) and the Anthropic Message Batches API. A batch
  holds at most 1,000 requests for one model and has a 24-hour window. If AI Gateway bills the batch,
  Anthropic, Google and OpenAI batches cost 50 percent of the standard token price, and batches of
  SpaceXAI (Grok) models cost 80 percent. With BYOK, the model provider bills the team directly at its
  own batch rates, and the keys must be set at team level. The job runs on the batch API of the model
  provider, so the gateway does not route it to Amazon Bedrock or Google Vertex AI.
  L [refresh-dec24-12]
  - *No zero data retention.* The provider stores the inputs and results of a batch. The gateway
    rejects a batch at submission if the request sets `zeroDataRetention: true`, or if the team
    enforces ZDR or Audited ZDR. Such work needs synchronous requests. L [refresh-dec24-13]
- **Long context and streaming.** Context windows are per model in the catalogue. Streaming (server-sent events) is available on all compatible endpoints. [sdk, models]
- **Web search.** The gateway lists a web-search option under models and providers; its behaviour was not read. [models]

## Pricing

The gateway states no markup and no platform fee on tokens, including for BYOK: the customer pays the provider's list price from prepaid AI Gateway Credits, with auto top-up available. The payment processor's fees are the customer's; enterprise teams can be invoiced. Some models are priced below list for all teams, and custom volume discounts exist. Every team gets a monthly free credit that applies to a subset of models, with lower per-model rate limits; buying credits moves the team to the paid tier and ends the free credit. BYOK needs the paid tier, and a failed BYOK request that falls back to Vercel's credentials is billed to credits. Add-on charges apply when a capability is enabled: custom reporting ($0.075 per 1,000 tag, user or quota-entity writes and $5 per 1,000 queries), a team-wide provider allowlist ($0.10 per 1,000 successful requests, Pro and Enterprise), team-wide zero data retention (the current fee and the teams that can use ZDR are under Limits and data), and trace drains ($0.05 per 1,000 traces and $0.50 per GB of egress, Pro and Enterprise, billed as Drains usage on the plan rather than from credits). Budgets can cap spend per team, project, key or member; a hit budget returns 402 with `quota_for_entity_exceeded`. Budgets cover spend on Vercel's own credentials only (BYOK spend is metered separately), and the overview calls them soft caps. Prices per model are on the catalogue and a model page shows differences between providers. [price, rate, home]

## Limits and data

- **Rate limits.** The free tier has a lower, per-model limit; the paid tier has none from the gateway, so only the upstream provider's limits apply, also with BYOK. A 429 may come from either side and may carry the provider's own body; some carry `retry-after`. The page gives no numbers and says limits change, and custom limits are available on request. A BYOK request that fails can fall back to the gateway's own credentials, which are rate-limited and billed to credits. [rate]
- **Retention and training.** The gateway says it keeps no prompts or outputs and deletes data once a request completes. By default it does not route on a provider's retention policy; the decision call of `vercel/auto` is an exception [as-of 2026-12-27] [refresh-dec27-5]. The ZDR list read on 2026-10-03 names, among others, Anthropic, Azure, Baseten, Bedrock, DeepInfra, Fireworks, Google Vertex AI, Groq, Mistral, Nebius, OpenAI, Together AI and xAI. [zdr]
- **Zero data retention (ZDR) [as-of 2026-12-25].** A team can set `zeroDataRetention: true` on a
  request or turn on the team-wide setting. Either one enforces ZDR, also for fallback providers.
  L [refresh-dec25-16]
  - *Teams.* ZDR is available to paid Pro and Enterprise teams. Hobby teams and Pro trial teams can use
    it if they have purchased AI Gateway credits or an active Token Pass. Free credits do not count.
    [refresh-dec25-14]
  - *Fee.* The per-request setting has no fee. The team-wide setting costs $0.10 per 1,000 requests
    that AI Gateway bills. This includes a billed request that does not complete normally, for example
    because the provider blocks the response for safety reasons. While Token Pass credit remains, the
    fee does not apply to requests that the Token Pass provider serves. It does apply to requests that
    fall back to regular AI Gateway billing. [refresh-dec25-15]
  - *Requests with the provider keys of Vercel.* The gateway skips a provider that has no ZDR agreement
    for the model, or whose policy is unknown. If no provider remains, the request fails with HTTP 400
    and the type `no_zdr_providers_available`. Requests to Claude Fable models fail, because these
    models have no ZDR on any provider. A request with a tool that the gateway runs fails with 400 if
    the vendor of the tool has no ZDR commitment. [refresh-dec25-16] A tool that the provider runs,
    such as its own web search, does not block the request, and a separate service can keep the data.
    The gateway does not count the short-lived prompt cache of a provider as retention.
    [refresh-dec25-17]
  - *BYOK keys.* The gateway skips these keys under ZDR by default. A team that has its own ZDR
    agreement with a provider can mark the key as ZDR-compliant. The coverage of each model and
    tool then depends on that agreement, which Vercel does not check. [refresh-dec25-17]
  - *Prompt training.* ZDR and the setting against prompt training are separate. A team that needs both
    must turn on both. [refresh-dec25-17]
- **Regions.** The docs index mentions regional inference under security and compliance; the page was not read, so region options are `UNVERIFIED`. [home]

## Notes for agents and harnesses

- **Format follows the client.** The SDKs page points Claude Code and Anthropic SDK users to the Messages format for native feature support, and OpenAI SDK users to Chat Completions or Responses. The reasoning, cache and structured-output fields differ between formats, and the page says payloads are not to be copied between them. [sdk]
- **Effort translation is lossy.** The shared translation collapses Gemini 3 efforts to `low` or `high` and maps `max` to `xhigh` for OpenAI models and Claude 4.7 and later. The reasoning page names the native option (`output_config.effort` or `providerOptions.anthropic.effort`) as the way to keep an exact level, and a provider-options entry per provider for requests that can fall back to another provider. [reason]
- **Claude caching is off unless asked for.** Without `caching: 'auto'` or manual markers, Anthropic prompts are not cached through the gateway. `vercel/auto` or a virtual model can turn the setting on for the client [as-of 2026-12-27] [refresh-dec27-7]. The automatic markers sit at the tail, so a client that rewrites the middle of the prompt (summarising or pruning) loses cache reads unless it sets an anchor, and the caching page says a strictly one-shot workload pays the write premium with no read to recover it. [cache]
- **Routing is visible in the response.** The overview describes setting a provider order and reading the response metadata to see which provider served a request; [as-of 2026-12-25] in a successful response under ZDR, the `routing.skippedProviderAttempts` list in the gateway metadata shows each provider that ZDR removed and the reason. L [home] [refresh-dec25-16]
- **Usage shows that reasoning happened, not how much was asked for.** Anthropic counts thinking tokens as output tokens with no separate breakdown. [reason]
- **Budgets are soft caps.** The overview links to soft-cap budget semantics for cases that need zero overshoot, and BYOK spend does not count toward budgets. [home]
- **Gateway changes through Vercel MCP [as-of 2026-11-28].** Vercel says clients with
  team-level access and the required AI Gateway permissions can create, update or restore
  virtual models, add or update team-wide routing rules, and set spending budgets for
  teams, projects and members. A client can keep the same virtual model ID when the
  underlying model or settings change. Exact permissions per operation and behavior
  on a live account are UNVERIFIED. L [refresh-nov28-vercel-mcp].

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| home | https://vercel.com/docs/ai-gateway | L | 2026-10-03 |
| models | https://vercel.com/docs/ai-gateway/models-and-providers | L | 2026-10-03 |
| price | https://vercel.com/docs/ai-gateway/pricing | L | 2026-10-03 |
| zdr | https://vercel.com/docs/ai-gateway/security-and-compliance/zdr | L | 2026-10-03 |
| reason | https://vercel.com/docs/ai-gateway/models-and-providers/reasoning | L | 2026-10-03 |
| cache | https://vercel.com/docs/ai-gateway/models-and-providers/automatic-caching | L | 2026-10-03 |
| rate | https://vercel.com/docs/ai-gateway/rate-limits | L | 2026-10-03 |
| sdk | https://vercel.com/docs/ai-gateway/sdks-and-apis | L | 2026-10-03 |

- [terra-oct27] <https://vercel.com/ai-gateway/models/gpt-6.1-terra> (L, read 2026-10-27).
- [terra-fast-oct27] <https://vercel.com/ai-gateway/models/gpt-6.1-terra-fast> (L, read 2026-10-27).

Partial check, read 2026-11-03 (L):

- [terra-nov03] <https://vercel.com/ai-gateway/models/gpt-6.1-terra>.
- [terra-fast-nov03] <https://vercel.com/ai-gateway/models/gpt-6.1-terra-fast>.

Partial check, read 2026-12-27 (L), for the Auto Routing and Prompt caching blocks:

- <https://vercel.com/docs/ai-gateway/models-and-providers/auto-routing> and the
  [announcement](https://vercel.com/changelog/auto-routing-now-available-on-ai-gateway).
- <https://vercel.com/docs/ai-gateway/models-and-providers/session-affinity>.
- <https://vercel.com/docs/ai-gateway/models-and-providers/automatic-caching>.
- The public model list, <https://ai-gateway.vercel.sh/v1/models>.
