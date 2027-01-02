---
last_checked: 2027-01-02
volatility: VOLATILE (a provider's catalogue, prices, limits and feature support change often)
kind: router or gateway
sources:
  - https://docs.requesty.ai/quickstart
  - https://docs.requesty.ai/features/reasoning
  - https://docs.requesty.ai/features/auto-caching
  - https://docs.requesty.ai/features/api-limits
  - https://docs.requesty.ai/features/in-flight-rate-limits
  - https://docs.requesty.ai/features/fallback-policies
  - https://docs.requesty.ai/features/managed-policies
  - https://docs.requesty.ai/features/auto-routing
  - https://docs.requesty.ai/features/eu-routing
  - https://docs.requesty.ai/features/free-models
  - https://docs.requesty.ai/features/billing
  - https://docs.requesty.ai/features/bring-your-own-keys
  - https://docs.requesty.ai/features/data-privacy
  - https://docs.requesty.ai/features/structured-outputs
  - https://docs.requesty.ai/features/image-understanding
  - https://docs.requesty.ai/features/pdf-support
  - https://docs.requesty.ai/features/streaming
  - https://docs.requesty.ai/features/batch
  - https://docs.requesty.ai/changelog/inference-api
  - https://router.requesty.ai/v1/models
  - https://router.requesty.ai/v1/models/managed
  - https://www.requesty.ai/pricing
  - https://www.requesty.ai/security
  - https://www.requesty.ai/model/openai/gpt-6.1-terra
---

# Requesty

router or gateway

Requesty is a hosted gateway: one endpoint in front of several hundred models from many providers. It adds routing policies, help with prompt caching, spend limits, analytics, guardrails and regional endpoints. Applications call it with an OpenAI-compatible or Anthropic-compatible client. All of this page was read on 2027-01-02 from Requesty's own pages (class L). No request was sent, so runtime behavior is `UNVERIFIED`.

## Models offered

Requesty advertises more than 600 models from more than 35 providers. Its public model list needs no key. On 2027-01-02 it had 843 chat entries, and the same model has one entry for each provider and region. [quick, models]

- **Recent models in that list:** [Claude Opus 5.6](../models/anthropic/claude-opus-5-6.md), [Claude Sonnet 5.6](../models/anthropic/claude-sonnet-5-6.md), [Claude Fable 5.2](../models/anthropic/claude-fable-5-2.md), [GPT-6.3 Astra](../models/openai/gpt-6.3-astra.md), [Gemini 4 Neon](../models/google/gemini-4-neon.md), [Gemini 4 Carbon](../models/google/gemini-4-carbon.md) and [Kimi K3.2 Flash](../models/moonshot/kimi-k3.2-flash.md). [models]
- **The id styles differ.** Opus 5.6 is `anthropic/claude-opus-5-6`, but Fable 5.2 is `anthropic/claude-fable-5.2`. Copy an id from the list and do not build it from a pattern. [models]
- **Free models.** Four open-weight models cost nothing: one Gemma 4 and three Nemotron models. Requesty says that the set changes, and that a removed model returns 404. Some providers keep prompts of free models or train on them. [free, models]
- **Decision models.** TypeSafe's Jev models run through a separate endpoint, `/v1/systemone` or `/v1/decisions`. [changes]

## API surface

- **Protocols.** Chat Completions and Responses at `https://router.requesty.ai/v1`. For the Anthropic SDK, the base URL is `https://router.requesty.ai`, with no path, because the SDK adds `/v1/messages`. [quick]
- **Regional endpoints.** The EU, the US and Asia-Pacific have their own hosts: `router.eu.requesty.ai`, `router.us.requesty.ai` and `router.ap.requesty.ai`. They take the same key. [eu]
- **Auth.** A bearer key. Inference keys are for model calls. A management key works on `https://api-v2.requesty.ai/v1/manage`, which rejects inference keys with 403. [quick]
- **Model names.** There are three forms. `provider/model` pins one provider. A bare name such as `claude-sonnet-5-5` is a managed policy, for which Requesty selects the provider and the failover. `policy/<name>` is a policy that the customer made. If both kinds have one name, the customer's policy wins. [quick, managed]
- **Which model answered.** Since 2026-10-22 the `model` field of a response holds the `provider/model` that served it. [changes]
- **Usage.** A response that does not stream carries usage and its cost in US dollars. A stream needs `stream_options: {"include_usage": true}`. [quick]
- **Size.** The limit for a request body is 50 MB for chat, messages, responses, embeddings, image generation and speech. It is 32 MB for transcriptions, 20 MB for image edits and 20 MiB for videos. If a prompt is clearly too long for the model, Requesty itself refuses it with 400. [changes]

## Feature parity

- **Effort on OpenAI models.** Requesty forwards each level that the model supports, so GPT-6 models get `max` unchanged. A level that the model lacks moves up to the nearest supported one, or down if nothing higher exists. Only for models with no list of levels does `max` become `high`. [reason]
- **Effort on `/v1/messages`.** An OpenAI model called through this endpoint cannot get `xhigh` or `max`. There, `thinking.budget_tokens` sets the effort, up to `high`. [reason]
- **Effort on Claude.** The reasoning page still has a table that turns an effort into a token budget: 1,024 for `none`, `min` and `low`, 8,192 for `medium`, 16,384 for `high` and the output limit less one for `max`. By that table, `none` does not switch thinking off (inference). The table has no row for `xhigh`, and its examples are old models. The model list gives `low` to `max` for Opus 5.6. Which of the two a current Claude model gets on Chat Completions is `UNVERIFIED`. The effort that Claude Code sends for each message is forwarded. [reason, models, changes]
- **Effort on Gemini.** On Vertex, an effort becomes a budget: for `none` and `min`, 0 on Flash and Flash Lite models and 128 on Pro models; 1,024 for `low`, 8,192 for `medium`, 24,576 for `high` and the output limit for `max`. Google AI Studio follows the OpenAI rules. [reason]
- **Reasoning in a tool loop.** Chat Completions puts a `reasoning_signature` in each assistant message. Send it back unchanged. If it is missing, earlier reasoning can be lost, and Gemini reports no error. [reason]
- **Reasoning text.** For Claude and DeepSeek it comes back in `reasoning_content`. OpenAI does not share its reasoning tokens. Since March 2026 Chat Completions also passes on the reasoning that OpenAI's Responses API returns, such as summaries. [reason, changes]
- **Prompt caching.** `"requesty": {"auto_cache": true}` adds breakpoints for providers that need them, such as Anthropic. With no flag, the result depends on the client: Cline, Roo Code, Forge, Open WebUI, Hermes and Pi get caching. Providers that cache on their own do so with or without the flag. The caller can also set `cache_control`. [cache]
- **Structured output.** Do not assume `json_object` everywhere. One page says both that all models take it and that most do. The model list sets `supports_output_json_object` to false for 108 of its 843 entries. Some of these are decision or image models, but `together/step-5` and `fireworks/qwen4-max` are there too. For a schema, look at `supports_output_json_schema`. The page prints both field names without `output_`. [struct, models]
- **Images, PDFs and streaming.** Chat Completions takes images, as a URL or as data, for models with vision. PDFs work there and on Messages. Answers can stream. [image, pdf, stream]
- **Long context.** The model list gives the window of each entry, up to 2 million tokens. The pages read name no extra limit in tokens for the gateway. [models]
- **Batch.** Requesty has no batch API and no batch discount. Calls to the batch paths of OpenAI and Anthropic return 404. Models with the suffix `:flex` are cheaper and slower. [batch]
- **Tools.** Since 2026-12-25 Chat Completions also takes tool search and deferred tools. Requesty drops them for Gemini and for upstreams that use Chat Completions. [changes]
- **Routing.** A policy can use a fallback chain, weights, latency or an automatic choice. The automatic choice is in beta. It sends the first user message to a decision model and keeps the chosen model for the session. [fb, rate, auto]
- **Fallback retries.** The limits are 5 retries for one model and 35 for the whole policy, and each model needs at least 1. An invalid request or a failed login goes to the next model at once. Failed attempts cost nothing. [fb]

## Pricing

The customer pays the provider's list price plus 5%. Requesty adds the fee when credit is bought, so US$100 of credit costs US$105. Credit does not expire. At zero balance, a paid model returns 402. [billing]

Customers can use their own provider keys on pay-as-you-go and on Enterprise, but not on the Free plan. This works for eight providers: OpenAI, Anthropic, Amazon Bedrock, Azure AI Foundry, Google AI, Vertex AI, Mistral AI and xAI. The provider then sends its own bill, and Requesty charges a fee in percent of that cost. The page for GPT-6.1 Terra says that the 5% covers this case too. [byok, price, terra]

Free models have a limit for each organization: 200 requests a day and 20 a minute, or 1,000 and 60 after a payment. The Enterprise plan has a custom price. Single sign-on, audit logs and full role-based access need it. [free, price]

## Limits and data

- **Rate limits.** Requesty limits the requests that are open at the same time, and not the requests per minute. Without an enterprise or invoice contract, the limit is the balance in dollars, rounded up, times 5, 10 or 15. The factor grows with the total that the customer has spent. Above the limit, Requesty returns 429 and does not queue or retry. [flight]
- **Spend caps.** Each key and each service account can have a monthly limit. [rate]
- **Retention.** Prompt and output logs are off by default for new organizations and new keys, and can be turned on for each key. They then stay for up to 30 days, encrypted, in the EU. Metadata is always kept. [sec, privacy]
- **Zero retention.** An administrator can block logs for the whole organization. This does not limit what the model provider keeps. A second setting rejects models that do not meet a retention rule. [privacy]
- **Training.** Requesty says that it does not train on requests or responses. Each provider has its own rule, which the model list shows. [quick, privacy]
- **Regions.** The EU host keeps Requesty's processing and storage in Frankfurt. The model can still run elsewhere. For EU inference, use an EU model too, for example a name that ends in `@eu`. An administrator can restrict the organization to one region. [eu]
- **Compliance and encryption.** Requesty holds SOC 2 Type I, and its Type II audit is in progress. On request it signs a data processing agreement under the GDPR. It states TLS 1.2 or higher for traffic and AES-256 for stored data. [sec]

## Notes for agents and harnesses

- **Old effort advice is out of date.** On 2026-10-03 the reasoning page sent `max` to OpenAI models as `high`. It now forwards `max` where the model supports it, so the same request can use more reasoning and cost more (inference). [reason]
- **Budget for the fee.** Add 5% to list prices when you compare routes. Own keys do not remove it. [billing, terra]
- **A low balance is a low limit.** US$5 of credit allows 25 open requests. A harness that starts many agents can get 429 from Requesty itself, and a fallback to another provider does not raise that limit (inference). [flight]
- **Bare names can move.** A managed policy can send the same name to different providers. Use `provider/model` when a test needs one fixed route, and log the `model` field. [managed, changes]
- **Claude caching.** Set `auto_cache` or `cache_control` explicitly. The default depends on the client that Requesty detects. [cache]

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| quick | https://docs.requesty.ai/quickstart | L | 2027-01-02 |
| reason | https://docs.requesty.ai/features/reasoning | L | 2027-01-02 |
| cache | https://docs.requesty.ai/features/auto-caching | L | 2027-01-02 |
| rate | https://docs.requesty.ai/features/api-limits | L | 2027-01-02 |
| flight | https://docs.requesty.ai/features/in-flight-rate-limits | L | 2027-01-02 |
| fb | https://docs.requesty.ai/features/fallback-policies | L | 2027-01-02 |
| managed | https://docs.requesty.ai/features/managed-policies | L | 2027-01-02 |
| auto | https://docs.requesty.ai/features/auto-routing | L | 2027-01-02 |
| eu | https://docs.requesty.ai/features/eu-routing | L | 2027-01-02 |
| free | https://docs.requesty.ai/features/free-models | L | 2027-01-02 |
| billing | https://docs.requesty.ai/features/billing | L | 2027-01-02 |
| byok | https://docs.requesty.ai/features/bring-your-own-keys | L | 2027-01-02 |
| privacy | https://docs.requesty.ai/features/data-privacy | L | 2027-01-02 |
| struct | https://docs.requesty.ai/features/structured-outputs | L | 2027-01-02 |
| image | https://docs.requesty.ai/features/image-understanding | L | 2027-01-02 |
| pdf | https://docs.requesty.ai/features/pdf-support | L | 2027-01-02 |
| stream | https://docs.requesty.ai/features/streaming | L | 2027-01-02 |
| batch | https://docs.requesty.ai/features/batch | L | 2027-01-02 |
| changes | https://docs.requesty.ai/changelog/inference-api | L | 2027-01-02 |
| models | https://router.requesty.ai/v1/models | L | 2027-01-02 |
| models-managed | https://router.requesty.ai/v1/models/managed | L | 2027-01-02 |
| price | https://www.requesty.ai/pricing | L | 2027-01-02 |
| sec | https://www.requesty.ai/security | L | 2027-01-02 |
| terra | https://www.requesty.ai/model/openai/gpt-6.1-terra | L | 2027-01-02 |
