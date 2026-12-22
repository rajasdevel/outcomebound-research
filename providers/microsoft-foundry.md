---
last_checked: 2026-10-03
volatility: VOLATILE (a provider's catalogue, deployment types, hosting options, quotas and meters change month to month; the quota model changed after 2026-05-07)
kind: cloud platform
sources:
  - https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry
  - https://learn.microsoft.com/en-us/azure/foundry/concepts/foundry-models-overview
  - https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure
  - https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability
  - https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/deployment-types
  - https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/endpoints
  - https://learn.microsoft.com/en-us/azure/foundry/foundry-models/quotas-limits
  - https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/reasoning
  - https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/prompt-caching
  - https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/openai/data-privacy
  - https://learn.microsoft.com/en-us/azure/foundry/responsible-ai/claude-models/data-privacy
  - https://learn.microsoft.com/en-us/azure/foundry/how-to/fireworks/enable-fireworks-models
  - https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry
  - https://platform.claude.com/docs/en/build-with-claude/overview
  - https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages
  - https://platform.claude.com/docs/en/build-with-claude/prompt-caching
  - https://prices.azure.com/api/retail/prices
  - https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/gpt-6-1-terra-now-generally-available-in-microsoft-foundry-build-agents-that-see/4567769
  - https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/decisions
  - https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision (read 2026-10-28)
  - https://commandline.microsoft.com/microsoft-decision-1-model-foundry/ (read 2026-10-28)
---

# Microsoft Foundry

cloud platform; Microsoft's model, agent and tooling service on Azure, formerly Azure AI Foundry and, before that, Azure AI Studio. One Azure resource holds projects, model deployments, agents, tracing and access control. Microsoft sells the Azure OpenAI models and a selection of other makers' models itself ("Foundry Models sold by Azure"), and lists more than 10,000 further models from partners and the community, among them Anthropic's Claude, which Anthropic sells and operates through the Azure Marketplace. Microsoft lists the successor names itself: the Assistants API became the Responses API (Agents v2), monthly `api-version` parameters became stable `/openai/v1/` routes, and the old hub-based projects live on in a classic portal. Everything below was read on 2026-10-03 from Microsoft and Anthropic documentation (class L) unless it says otherwise. This file replaces the earlier Azure and Claude-on-Foundry notes.

## Models offered

Two catalogue categories decide who supports and bills a model (L). Models sold by Azure are hosted and operated by Azure, billed on the Azure subscription and covered by Azure's service agreements. Partner and community models are supported by their provider; for Claude, a partner model, Microsoft's overview page directs help requests to Microsoft Support. A third route, Fireworks on Foundry, runs open-weight models on Fireworks AI's infrastructure inside a Foundry project (see the last bullets below).

- **OpenAI (sold by Azure).** [GPT-6.1 Sol](../models/openai/gpt-6.1-sol.md), [GPT-6 Astra](https://github.com/rajasdevel/outcomebound-research/blob/6ebf4b829a0740d2ddec3e2248df950949a7cd4e/models/openai/gpt-6-astra.md), GPT-6 Sol, [GPT-6 Luna](../models/openai/gpt-6-luna.md), GPT-5.6 Sol, [Terra](../models/openai/gpt-5.6-terra.md) and [Luna](../models/openai/gpt-5.6-luna.md), with GPT-5.5, 5.4 (including mini, nano and pro), 5.3 Codex, 5.2, 5.1, 5, GPT-4.1, o-series, Sora, image, audio and embedding models, a preview `gpt-chat-latest` and the open-weight [gpt-oss-120b](../models/openai/gpt-oss-120b.md) and [gpt-oss-20b](../models/openai/gpt-oss-20b.md) (both preview, chat completions only, 131,072-token window).
- **Anthropic (Marketplace, two hosting options).** [Claude Fable 5.1](../models/anthropic/claude-fable-5-1.md), Fable 5, [Opus 5.5](../models/anthropic/claude-opus-5-5.md), [Opus 5](https://github.com/rajasdevel/outcomebound-research/blob/f94513eeb32cac69bbaea45662c64128d628289e/models/anthropic/claude-opus-5.md), [Sonnet 5.5](../models/anthropic/claude-sonnet-5-5.md), [Sonnet 5](https://github.com/rajasdevel/outcomebound-research/blob/f94513eeb32cac69bbaea45662c64128d628289e/models/anthropic/claude-sonnet-5.md), [Haiku 4.5](../models/anthropic/claude-haiku-4-5.md), Opus 4.8 and earlier. Mythos models are listed as invitation only. The hosting split is under API surface.
- **xAI (listed by Microsoft as SpaceXAI).** [Grok 4.6](../models/xai/grok-4.6.md) (preview, 200,000-token window, up to 128,000 output, image input, tool calling, JSON), with Grok 4.3, 4.20, 4.1 Fast, 4 and Code Fast 1; some need registration. Grok 4.7 was not on Microsoft's list as read.
- **Moonshot AI.** [Kimi K2.7 Code](../models/moonshot/kimi-k2.7-code.md) (preview, 262,144-token window, image input), Kimi K2.6 and K2.5.
- **Mistral.** [Mistral Large 3](../models/mistral/mistral-large-3.md) and [Mistral Medium 3.5](../models/mistral/mistral-medium-3-5.md) (both preview), with document-AI and OCR models.
- **DeepSeek.** DeepSeek-V4-Pro (1,000,000-token window, 384,000 output; matches [DeepSeek V4-Pro](../models/deepseek/deepseek-v4-pro.md) only if Microsoft's unversioned name means the 0813 build, which the page does not say), DeepSeek-V4-Flash and a preview V4-Flash-0731, V3.2 and V3.2-Speciale.
- **Others.** Cohere (Command A, Command A+ preview, Embed 4, Rerank 4, Parse), Meta (Llama 4 Maverick, Llama 3.3 70B), Microsoft's MAI-Thinking and MAI-Image, Phi and a model router, Black Forest Labs FLUX, and Hugging Face models on managed compute.
- **Fireworks on Foundry.** Microsoft's Fireworks page (updated 2026-10-02) lists catalogue models with `FW-` ids. Pay-per-token: [Kimi K3](../models/moonshot/kimi-k3.md) (Global Standard), [GLM-5.3](../models/zai/glm-5.3.md), [GLM-5.3-Flash](../models/zai/glm-5.3-flash.md) (Global Standard), [MiniMax M3](../models/minimax/MiniMax-M3.md), [Nemotron 3 Ultra](../models/other/nemotron-3-ultra.md) (NVFP4), [DeepSeek V4 Pro](../models/deepseek/deepseek-v4-pro.md), V4 Flash 0731, [V4.1 Flash](../models/deepseek/deepseek-flash.md) (Global Standard), GLM-5.2 and Nemotron 3.5 Lightning; Kimi K2.6, K2.7 Code and [Inkling](../models/other/inkling.md) had pay-per-token retiring on 2026-09-25 and keep provisioned throughput only. Provisioned throughput only: [Gemma 4 31B](../models/google/gemma-4-31b-it.md) and [26B A4B](../models/google/gemma-4-26b-a4b-it.md), [gpt-oss-120b](../models/openai/gpt-oss-120b.md) and 20b, several Qwen3.5 and Qwen3.6 sizes, MiniMax M2.5, older Kimi, DeepSeek and GLM builds and others. Whether the unversioned "DeepSeek V4 Pro" here is the 0813 build is not stated.
- **Not found on Microsoft's lists:** Qwen3.8, Gemini models and Gemma 4 sizes other than 31B and 26B A4B.

**GPT-6.1 Terra [as-of 2026-10-27].** Microsoft lists the model in Global Standard and Data Zone Standard deployments. Data Zone inference can run anywhere in the selected US, EU or APAC zone. A catalogue entry does not establish access or quota for a subscription. Microsoft's prompt-cache page documents `30m` as the only minimum TTL for its GPT-5.6-and-later route, unlike the `12h` option on OpenAI's direct Responses API. L [terra-catalog-oct27] [terra-regions-oct27] [cache-oct27].

Microsoft's launch announcement lists these Standard prices in USD per million tokens. Column order is input, cache read, cache write and output. Long and short context are Microsoft's categories. L [terra-price-oct27].

| Deployment | Short context | Long context |
| --- | --- | --- |
| Global | $1 / $0.05 / $1.25 / $5 | $2 / $0.10 / $2.50 / $7.50 |
| US Data Zone | $1.10 / $0.055 / $1.375 / $5.50 | $2.20 / $0.11 / $2.75 / $8.25 |
| EU Data Zone | $1.20 / $0.06 / $1.50 / $6 | $2.40 / $0.12 / $3 / $9 |
| APAC Data Zone | $1.20 / $0.06 / $1.50 / $6 | $2.40 / $0.12 / $3 / $9 |

A public Retail Prices API query for SKU text `6.1-terra` returned no entries on 2026-10-27; this does not disprove the launch table or establish a subscription bill. Rates and deployment access can change. L [retail-oct27].

Microsoft also documents the Decisions API with GPT-6 Luna, rolling out in its supported regions except East US 2. It does not establish Terra as a Decisions model. L [decisions-oct27].

**Microsoft-Decision-1 [as-of 2026-10-28].** Microsoft's own decision model, announced on 2026-10-09, is in the catalogue of models sold by Azure as version 1, with the API type Decision and no preview mark. It takes text only, up to 32K tokens. Foundry serves it at `/providers/microsoft/v1/systemone` on the resource endpoint, with the deployment name as `model`, on Global Standard deployments and, in selected regions, Data Zone Standard; authentication is Microsoft Entra ID or an API key. Microsoft's announcement gives $0.042 per million input tokens with no output charge, and names OpenRouter as a second route. The decision-model study is in [../practices/decision-models.md](../practices/decision-models.md). L [decision1-howto-oct28] [decision1-catalog-oct28] [decision1-post-oct28].

## API surface

- **One OpenAI-shaped endpoint for most models.** `https://<resource>.openai.azure.com/openai/v1/` takes the deployment name in the `model` field, with no `api-version` query parameter. Microsoft says the Responses API works with Azure OpenAI models and with sold-by-Azure models that support it (DeepSeek, Llama and Grok are named); a model that does not support it returns 400 and takes Chat Completions instead. A Foundry project endpoint and the `azure-ai-projects` 2.x client wrap the same models. Deployments are aliases: a name, a model and version, a capacity type, a content-filter setting and a rate setting.
- **Claude endpoint.** `https://{resource}.services.ai.azure.com/anthropic/v1/*` with Anthropic's Messages shape; the request uses the deployment name as the model. Anthropic's SDKs support Foundry in C#, Go, Java, PHP, Python and TypeScript; the Ruby SDK has no native Foundry support. Response headers carry `request-id` and `apim-request-id` for support.
- **Auth.** Resource API keys (full access to the resource, which Microsoft advises replacing with keyless access in production) or Microsoft Entra ID tokens with RBAC roles such as Foundry User.
- **Claude hosting options.** Chosen when deploying, and shown as separate model versions in the portal (for example version 1 on Anthropic, version 2 on Azure). Hosted on Azure is an Anthropic-operated service on Azure infrastructure: Global Standard and US Data Zone Standard, and only these models: Opus 5.5, Opus 5, Opus 4.8, Sonnet 5.5 (Global only), Sonnet 5 and Haiku 4.5. Hosted on Anthropic runs on Anthropic's infrastructure, Global Standard only, and is the only option for Fable 5.1, Fable 5, the Mythos models, Opus 4.7, 4.6 and 4.5, and Sonnet 4.6 and 4.5. The Default settings choice picks hosted on Azure where both exist, so a deployment called `claude-opus-5` can be either.
- **Id naming.** OpenAI deployments default to the model id (`gpt-6-sol`); Claude deployments default to `claude-opus-5-5` style ids; sold-by-Azure partner models use catalogue names such as `Kimi-K2.7-Code` or `grok-4.6`. A custom deployment name replaces any of them in requests.
- **Instant access (preview)** lets a supported model be called by name without creating a deployment.
- **Fireworks on Foundry** is generally available but an administrator must register the `Fireworks.EnableDeploy` feature on the subscription first, and deploying needs the Foundry Owner role on the project. Deployments return a chat-completions endpoint; Microsoft says the Responses API for these models goes through the Foundry project endpoint and SDK.

## Feature parity

- **Reasoning controls.** GPT-6 and GPT-6.1 list reasoning effort and verbosity; GPT-5.6 supports reasoning, and Microsoft notes that Chat Completions with function tools needs `reasoning_effort` set to `none` for these models, so tool calling goes through the Responses API. `gpt-chat-latest` has a fixed non-zero reasoning level that `reasoning_effort` does not change. Claude's thinking and effort are listed as available on Foundry (Anthropic's overview).
- **Tools and server-side features.** For OpenAI models: functions, parallel tool calls, computer use, a preview multi-agent orchestration mode, and, for GPT-6.1 Sol, tools through the Responses API only. For Claude hosted on either option: tool search, bash, memory, text editor, citations, PDF support, and the MCP connector (beta). Not supported on Foundry under either hosting: the Admin, Compliance and Models APIs, Message Batches, the advisor tool, Managed Agents, server-side fallback, and the `computer_toolset_20260801` and `browser_toolset_20260801` toolsets (beta computer-use versions remain). Not supported when hosted on Azure, returning 400 by design: code execution, web search and web fetch versions after `web_search_20250305` and `web_fetch_20250910`, Agent Skills, programmatic tool calling and the Files API.
- **Structured output.** Listed for the GPT-6, GPT-5.6, GPT-5.5 and gpt-oss families; JSON response format for the Mistral, DeepSeek, Grok 4.6 and other partner entries; Anthropic's overview marks Claude structured outputs available on Foundry.
- **Prompt caching.** For OpenAI models, an `implicit` default mode plus, from GPT-5.6, `prompt_cache_key`, `prompt_cache_options.mode` (`implicit` or `explicit`), a 30-minute `ttl` (the only value) and `prompt_cache_breakpoint` blocks on both Responses and Chat Completions. A request can create up to four cache writes; the cache considers up to the latest 50 breakpoints; the prefix must reach 1,024 tokens; more than about 15 requests per minute on one key and prefix can miss. Models before GPT-5.6 charge nothing extra to write the cache; GPT-5.6 and later can. Provisioned (PTU-M) deployments do not support breakpoints. Anthropic's caching page says Claude caches on Foundry are isolated per workspace, as on Anthropic's own API, and its Foundry page says the `usage` object matches the other platforms. Fireworks deployments document prompt caching keyed by an `x-session-affinity` header, the `user` field or `prompt_cache_key`.
- **Batch.** Global Batch and Data Zone Batch deployment types give a 50 percent discount and a 24-hour turnaround. In the region table Microsoft updated on 2026-09-04, the batch tabs list nothing newer than `gpt-5.4` and `gpt-5.4-mini`: no GPT-5.5, GPT-5.6 or GPT-6 model has a batch type there. The GPT-6, GPT-6.1 and GPT-5.6 models all appear under Global and Data Zone Standard, all but GPT-6 Luna appear under the provisioned types, and none appears under the regional Standard type. Anthropic's Message Batches API is unsupported for Claude.
- **Long context.** The GPT-6 and GPT-5.6 families list 1,050,000-token windows with 922,000 input and 128,000 output. GPT-6 and GPT-5.6 standard deployments price short and long requests separately by input length per request. 1M windows apply to Claude Fable 5.1, Fable 5, Opus 5.5 to 4.6, Sonnet 5.5, 5 and 4.6 on Foundry.
- **Vision, audio, streaming.** Text and image input with text output for the GPT-6 and GPT-5.6 entries; streaming is listed. Claude supports images and PDFs.
- **Other differences.** Anthropic's page on mid-conversation system messages lists the Claude API, Bedrock and Google Cloud as supported and does not list Foundry. Foundry returns none of Anthropic's `anthropic-ratelimit-*` headers.

## Pricing

- **Standard (pay per token).** Billed through the Azure subscription for sold-by-Azure models. Global Standard launches first and is the lowest price; Data Zone and regional types come later (L).
- **Deployment types.** Global, Data Zone and regional-geography versions of Standard, Provisioned (reserved capacity in PTUs) and Batch (50 percent discount, 24-hour turnaround); a Developer type for evaluating fine-tuned models with a 24-hour life and no service agreement. Global Standard also supports request-level Flex processing (lower cost, delay-tolerant) and Priority processing (faster, pay as you go).
- **Observed meters.** The Azure Retail Prices API carries separate meters for Standard, Data Zone, Priority Processing and Flex, with short- and long-context categories and cache-write meters for GPT-5.6 and GPT-6. On several GPT-5.6 and GPT-6 meters read in eastus2, the Data Zone price was 1.1 times the Global one, and a Flex meter was half the matching Standard meter for one SKU checked; other SKUs were not compared.
- **Claude.** Billed through Azure Marketplace in Claude Consumption Units, metered hourly and invoiced monthly in arrears; there is no prepaid balance or commitment (Anthropic's page).
- **Other partner models.** Pay per token through the subscription or the Marketplace depending on the offer.
- **Fireworks on Foundry.** Pay per token (Global or Data Zone Standard, depending on the model) or provisioned throughput billed per unit-hour; the Retail Prices API lists these under an "Azure Fireworks Models" product, and in eastus2 its provisioned Data Zone unit was 1.1 times the Global one.

## Limits and data

- **Quotas.** Since after 2026-05-07 Foundry tracks quota per subscription for onboarded models (it started with Realtime Translate and Realtime Transcribe, with other models to follow; the portal's Quota page shows the scope per model): Global Standard deployments of one model and version share one pool across all Regions, and Data Zone Standard deployments share a pool per data zone. Models not yet onboarded are limited per Region, per subscription and per deployment type. For sold-by-Azure models outside Azure OpenAI the default is 400,000 tokens per minute, 1,000 requests per minute and 300 concurrent requests (FLUX image models aside). Fireworks pay-per-token deployments have separate Global Standard and Data Zone Standard pools with a default of 10 million tokens per minute per region and subscription for enterprise customers, shared across Fireworks models, with adaptive limits that Fireworks enforces below that. A resource holds up to 32 deployments, a Region and subscription up to 100 resources. GPT-6 and GPT-5.6 deployments need quota requests below subscription tiers 5 and 6, which have quota by default. Quota increases are processed for sold-by-Azure, Azure OpenAI and Anthropic models; other partner models are not given increases.
- **Regions and processing.** Global types may process in any Azure region. Data Zone types process within the US, EU or Asia-Pacific zone. Standard and regional types process within the chosen geography and may move between its regions. Data at rest stays in the chosen geography, including the abuse-monitoring store.
- **Sold-by-Azure data handling.** Microsoft states that prompts, completions, embeddings and training data are not available to other customers or to OpenAI and other model providers, and are not used to train or improve their models or Microsoft products without permission. The models are stateless, but stateful features (the Responses API, stored completions, files, batch) persist data in the customer's resource in the same geography, encrypted at rest with an option for customer-managed keys. Abuse monitoring can sample prompts and completions for automated review and, when needed, human review by authorized Microsoft staff; approved customers can have storage and human review turned off, which shows as `ContentLogging` set to false on the resource. Preview models may follow different practices.
- **Claude data handling.** Anthropic is the independent processor for Claude on both hosting options. Hosted on Azure, prompts and completions are processed on Azure infrastructure with data at rest in the selected geography, and only usage metadata and content flagged by Anthropic's safety systems go to Anthropic, where staff review on an exceptions basis. Hosted on Anthropic, data may be processed outside Azure and outside the selected Region. Anthropic recommends an activity log kept on at least a rolling 30-day basis.
- **Fireworks data handling.** Data is shared between Microsoft and Fireworks AI. Microsoft states that Fireworks on Foundry is outside its EU Data Boundary commitments, has no FedRAMP authorization, is not for payment-card data and is not available in Azure Government; its Data Zone deployments run in six US regions.
- **Rate-limit signals.** HTTP 429 with backoff. For Claude there are no Anthropic rate-limit headers.

## Notes for agents and harnesses

- Where a feature is missing the failure is a 400, and a deployment name alone does not reveal the hosting option, so record which version a Claude deployment uses. Claude Code detects a deployment hosted on Azure and trims its feature set (Anthropic's page).
- The deployment name, not the model id, goes in requests; quotas, content filters and capacity belong to the deployment.
- Anthropic's page says Claude on Foundry follows the Claude API's deprecation and retirement schedule; for Google Cloud the same source says Google sets the dates.
- A GPT-5.6 or later request that combines Chat Completions, function tools and any effort other than `none` is rejected; the Responses API is the documented path for tool calling.
- No batch type exists for the GPT-5.6 and GPT-6 families as of the 2026-09-04 table; asynchronous bulk work on them has only Global or Data Zone Standard, Flex (listed for GPT-5.6 Sol) or provisioned types.
- Microsoft notes that GPT-6 Astra may apply stronger safety controls when its systems detect elevated risk, including changed classifier thresholds and system-generated safety instructions added to the prompt; a prompt can therefore reach the model with text the caller did not send.
- Microsoft's timeout guidance: up to 29 minutes for reasoning models and for non-streaming requests, up to 60 seconds for streaming requests to non-reasoning models.
- `/openai/v1/` is implicit-versioned; code that still sends `api-version` follows the older route family. Custom header passthrough is limited to 10 headers (more returns HTTP 431) and Microsoft says future API versions will not pass custom headers through.
- A deployment's data zone, not the resource's region alone, decides where inference runs.

## Sources

Read 2026-10-03 (class L unless noted):

- What is Microsoft Foundry <https://learn.microsoft.com/en-us/azure/foundry/what-is-foundry> (updated 2026-09-24); Foundry Models overview and endpoints pages (frontmatter)
- Foundry Models sold by Azure <https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure> (2026-09-21); region availability by deployment category (page updated 2026-09-04); deployment types
- Quotas and limits; Azure OpenAI reasoning models; prompt caching
- Data, privacy and security for models sold by Azure; data, privacy and security for Claude models (2026-06-29)
- Fireworks on Foundry <https://learn.microsoft.com/en-us/azure/foundry/how-to/fireworks/enable-fireworks-models> (updated 2026-10-02)
- Anthropic: Claude in Microsoft Foundry <https://platform.claude.com/docs/en/build-with-claude/claude-in-microsoft-foundry>, the features overview, mid-conversation system messages <https://platform.claude.com/docs/en/build-with-claude/mid-conversation-system-messages> and prompt caching <https://platform.claude.com/docs/en/build-with-claude/prompt-caching>
- Azure Retail Prices API <https://prices.azure.com/api/retail/prices>, queried for `serviceName eq 'Foundry Models'` in eastus2

Partial checks, read 2026-10-27 (L):

- [terra-catalog-oct27] <https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure>.
- [terra-regions-oct27] <https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability>.
- [cache-oct27] <https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/prompt-caching>.
- [terra-price-oct27] <https://techcommunity.microsoft.com/blog/azure-ai-foundry-blog/gpt-6-1-terra-now-generally-available-in-microsoft-foundry-build-agents-that-see/4567769> (L, read 2026-10-27).
- [retail-oct27] <https://prices.azure.com/api/retail/prices> (L, query read 2026-10-27).
- [decisions-oct27] <https://learn.microsoft.com/en-us/azure/foundry/openai/how-to/decisions> (L, read 2026-10-27).

Partial checks, read 2026-10-28 (L):

- [decision1-howto-oct28] <https://learn.microsoft.com/en-us/azure/foundry/foundry-models/how-to/use-foundry-models-microsoft-decision>, page dated 2026-10-07.
- [decision1-catalog-oct28] <https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure>, updated 2026-10-08.
- [decision1-post-oct28] <https://commandline.microsoft.com/microsoft-decision-1-model-foundry/>, dated 2026-10-09.
