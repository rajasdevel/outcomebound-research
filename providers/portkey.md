---
last_checked: 2027-01-02
volatility: VOLATILE (the product has a new owner and name; plans, prices, limits and feature support change often)
kind: router or gateway
sources:
  - https://portkey.ai/
  - https://portkey.ai/docs/introduction/what-is-portkey
  - https://portkey.ai/docs/product/product-feature-comparison
  - https://portkey.ai/docs/product/ai-gateway
  - https://portkey.ai/docs/api-reference/inference-api/introduction
  - https://portkey.ai/docs/api-reference/inference-api/authentication
  - https://portkey.ai/docs/product/ai-gateway/universal-api
  - https://portkey.ai/docs/product/ai-gateway/virtual-keys
  - https://portkey.ai/docs/product/ai-gateway/caching
  - https://portkey.ai/docs/product/ai-gateway/cache-simple-and-semantic
  - https://portkey.ai/docs/product/ai-gateway/batches
  - https://portkey.ai/docs/product/ai-gateway/multimodal-capabilities/thinking-mode
  - https://portkey.ai/docs/product/ai-gateway/multimodal-capabilities/function-calling
  - https://portkey.ai/docs/product/ai-gateway/multimodal-capabilities/vision
  - https://portkey.ai/docs/product/ai-gateway/grpc
  - https://portkey.ai/docs/integrations/libraries/claude-code-gateway-compatibility
  - https://portkey.ai/docs/product/enterprise-offering/security-portkey
  - https://docs.portkey.ai/docs/aigw/api-reference/inference-api/introduction
  - https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-portkey-to-secure-ai-agents
  - https://www.paloaltonetworks.com/blog/2026/07/announcing-general-availability-of-prisma-airs-ai-gateway/
  - https://github.com/Portkey-AI/gateway
---

# Portkey

router or gateway

Portkey is an AI gateway: a hosted control plane with an open-source (MIT) gateway beside it. It translates between request formats, routes and retries across providers, applies guardrails and caching, and records logs. The customer brings the provider accounts, and the pages read describe no resale of tokens. [intro, repo]

**New owner and name.** Palo Alto Networks completed its purchase of Portkey on 2026-05-29. The product became generally available as Prisma AIRS AI Gateway on 2026-07-16. Portkey's home page now uses that name and offers a login and a contact link. [done, ga, home]

All of this page was read on 2027-01-02 (class L). No request was sent, so runtime behavior is `UNVERIFIED`.

## Models offered

Portkey offers what the connected providers offer. Its pages give different totals: more than 200, more than 250 and more than 1,600 models. They do not explain the difference. Private and local models work through a custom host URL. A maker in [../models/](../models/README.md) is reachable if Portkey supports its provider and the customer has an account there. [intro, uni, repo]

## API surface

- **Two sets of documents.** The older Portkey pages use the base URL `https://api.portkey.ai/v1`. The Prisma AIRS pages use `https://aigw.portkey.ai/v1`. No page read says whether an account or a key works on both. [api, airs]
- **Protocols.** Chat Completions, Responses and Anthropic Messages, each for any supported provider, with translation between them. Other endpoints cover images, audio, files, batches and decisions [uni]. Provider batches also take embeddings [batch].
- **Auth.** On the older address, the `x-portkey-api-key` header names the account. On the Prisma address, the key goes in the `Authorization` header. [auth, airs]
- **Provider credentials.** The Model Catalog holds them. It replaces the older virtual keys. [vk]
- **SDKs.** Python and JavaScript, the OpenAI SDK with another base URL, the Anthropic SDK for Messages, or plain REST. [api, uni]
- **Model ids.** `@provider-slug/model-name`. The slug names a provider in one workspace. [uni]
- **Open-source gateway.** `npx @portkey-ai/gateway` starts it locally, at `http://localhost:8787/v1`, with a console at `/public/`. It has routing and guardrails. Its latest release on GitHub is 1.15.2 of 2026-01-12. A 2.0 branch is a pre-release that brings the enterprise gateway into the open-source project. The enterprise gateway has its own version numbers. [repo, claude-code]

## Feature parity

- **Effort from Claude Code.** On `/v1/messages`, Portkey forwards `output_config`, which carries the effort, to Anthropic from enterprise gateway 2.19.0. It drops the field for Vertex AI [claude-code]. So the effort does not reach Claude there (inference).
- **Thinking on Chat Completions.** This is in beta. The caller turns off `strict_open_ai_compliance` and reads the thinking from `content_blocks`. The page names old models, and how it maps an effort level for current models is `UNVERIFIED`. [think]
- **Provider prompt caching.** Portkey forwards the caching fields of the provider. For Claude it also has `auto_caching` in the config, which adds a marker for the caller. A request with four markers of its own, or with another lifetime on its last block, can then fail with 400. Bedrock's Converse API is not covered. On Messages, Portkey removes `cache_control` when it converts the request for a provider other than Anthropic. [caching]
- **Response cache.** This is a different feature: it returns a stored answer. The simple mode needs an identical request. The semantic mode matches similar text and ignores the system prompt. It works only on Chat Completions and Completions, for requests under 8,191 tokens with at most four messages. [cache]
- **Response cache, lifetime.** An entry lives for 7 days, and `max_age` can set 60 seconds to 90 days. A `max_age` under 60 seconds gives 7 days, not 60 seconds. The header `x-portkey-debug: "false"` turns the cache off. [cache]
- **Response cache, plans.** Portkey's pages disagree. The cache page gives the simple mode to all plans and the semantic mode to select Enterprise plans. The plan table gives Dev only the simple mode, for one day, and gives Pro both modes with no time limit. [cache, plans]
- **Batch.** Only on Enterprise plans with a hybrid or self-hosted gateway. Provider batches cover OpenAI, Azure OpenAI, Bedrock and Vertex. Portkey's own batches work with any provider and give no discount. [batch]
- **Tools.** The caller sends functions in OpenAI's `tools` format, to models that support them. [tools]
- **Images and audio.** Chat Completions takes an image as a link or as base64 data. Speech-to-text and text-to-speech have their own endpoints. [vision, uni]
- **Streaming and long context.** Chat Completions can stream [uni]. No page read gives a context limit for the gateway, so the limit of the model applies (inference).
- **gRPC.** In beta, and only for self-hosted gateways on Enterprise plans. [grpc]
- **Guardrails.** There are fixed checks, checks by partners, and checks by a model that can also remove personal data. [plans]
- **Structured output.** No page read describes the translation between providers. `UNVERIFIED`.
- **Resilience.** Fallbacks, retries, timeouts, load balancing, a circuit breaker, conditional routing and canary tests. [gw]

## Pricing

Portkey sells the platform and not tokens. Its pricing page, `https://portkey.ai/pricing`, returned HTTP 404 on 2027-01-02. The documents still have a plan table [plans]:

| Plan | Price | Requests a month | Log retention |
| --- | --- | --- | --- |
| Open source | free, self-hosted | no limit | not stated |
| Dev | free | 10,000, with no overage | 3 days |
| Pro | US$49 a month | 100,000, then US$9 for each 100,000 up to 3 million | 30 days |
| Enterprise | custom | custom | custom |

Whether a new customer can still buy Dev or Pro is `UNVERIFIED`. Ask Palo Alto Networks before you plan with these prices.

## Limits and data

- **Rate limits.** The customer can set limits by cost, tokens or requests. No platform limit was found in the pages read. Provider limits apply behind the gateway. [gw]
- **Retention.** It depends on the plan. On request, Portkey turns on a mode that stores no request or response bodies. [intro, plans]
- **Training.** No page read states a rule on training with customer data. `UNVERIFIED`.
- **Security.** Portkey states ISO 27001, SOC 2, GDPR and HIPAA compliance, TLS 1.2 or higher, and AES-256 at rest. [sec]
- **Regions.** No page read lists regions or lets the customer choose one. To control where data goes, run the gateway in your own network (inference).
- **Deployment.** Enterprise customers can use Portkey's cloud, or run the gateway in their own network with Portkey's control plane. Portkey no longer sets up new air-gapped deployments. [plans]
- **Latency and uptime.** Portkey estimates 20 to 40 ms of added latency. For uptime its pages give three figures: 99.9%, 99.99% and 99.995%. These are vendor figures. [plans, intro, sec]

## Notes for agents and harnesses

- **Check which product you have.** Base URL and login header differ between the Portkey and Prisma AIRS documents. [api, airs]
- **Claude Code.** Set `ANTHROPIC_BASE_URL`, and do not set the Claude Code switches for Bedrock or Vertex. On those two, a field that the provider rejects gives a 400 with `Extra inputs are not permitted`. The page's fix is `CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1`. [claude-code]
- **Guardrails that rewrite text.** They change earlier turns. This can break the prompt cache on every turn and cause thinking errors in Claude Code. Portkey advises guardrails that block or flag. [claude-code]
- **The response cache hides variation.** A hit returns an old answer, and a semantic hit can return the answer to a different question. Turn it off for evaluations (inference). [cache]
- **Slugs are local.** `@provider-slug` has no meaning in another workspace. [uni]

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| home | https://portkey.ai/ | L | 2027-01-02 |
| done | https://www.paloaltonetworks.com/company/press/2026/palo-alto-networks-completes-acquisition-of-portkey-to-secure-ai-agents | L | 2027-01-02 |
| ga | https://www.paloaltonetworks.com/blog/2026/07/announcing-general-availability-of-prisma-airs-ai-gateway/ | L | 2027-01-02 |
| intro | https://portkey.ai/docs/introduction/what-is-portkey | L | 2027-01-02 |
| plans | https://portkey.ai/docs/product/product-feature-comparison | L | 2027-01-02 |
| gw | https://portkey.ai/docs/product/ai-gateway | L | 2027-01-02 |
| api | https://portkey.ai/docs/api-reference/inference-api/introduction | L | 2027-01-02 |
| auth | https://portkey.ai/docs/api-reference/inference-api/authentication | L | 2027-01-02 |
| airs | https://docs.portkey.ai/docs/aigw/api-reference/inference-api/introduction | L | 2027-01-02 |
| uni | https://portkey.ai/docs/product/ai-gateway/universal-api | L | 2027-01-02 |
| vk | https://portkey.ai/docs/product/ai-gateway/virtual-keys | L | 2027-01-02 |
| caching | https://portkey.ai/docs/product/ai-gateway/caching | L | 2027-01-02 |
| cache | https://portkey.ai/docs/product/ai-gateway/cache-simple-and-semantic | L | 2027-01-02 |
| batch | https://portkey.ai/docs/product/ai-gateway/batches | L | 2027-01-02 |
| think | https://portkey.ai/docs/product/ai-gateway/multimodal-capabilities/thinking-mode | L | 2027-01-02 |
| tools | https://portkey.ai/docs/product/ai-gateway/multimodal-capabilities/function-calling | L | 2027-01-02 |
| vision | https://portkey.ai/docs/product/ai-gateway/multimodal-capabilities/vision | L | 2027-01-02 |
| grpc | https://portkey.ai/docs/product/ai-gateway/grpc | L | 2027-01-02 |
| claude-code | https://portkey.ai/docs/integrations/libraries/claude-code-gateway-compatibility | L | 2027-01-02 |
| sec | https://portkey.ai/docs/product/enterprise-offering/security-portkey | L | 2027-01-02 |
| repo | https://github.com/Portkey-AI/gateway | L | 2027-01-02 |
