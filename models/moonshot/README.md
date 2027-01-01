---
last_checked: 2026-10-03
volatility: MONITOR (lineage, guides and API behaviour change at each release)
sources:
  - https://platform.kimi.ai/docs/platform-changelog.md (read 2027-01-01)
  - https://platform.kimi.ai/docs/models.md (read 2027-01-01)
  - https://platform.kimi.ai/docs/models
  - https://www.kimi.ai/blog/kimi-k3-1-pro (read 2026-12-22)
  - https://platform.kimi.ai/docs/api/models-overview (read 2026-10-28)
  - https://vercel.com/changelog/kimi-k3-1-pro-and-kimi-k3-1-pro-highspeed-are-available-now-in-ai-gateway (read 2026-10-28)
  - https://platform.kimi.ai/docs/platform-changelog
  - https://platform.kimi.ai/docs/api/overview
  - https://platform.kimi.ai/docs/api/models-overview
  - https://platform.kimi.ai/docs/pricing/chat (read 2026-12-22)
  - https://platform.kimi.ai/docs/pricing/limits
  - https://platform.kimi.ai/docs/guide/kimi-k3-quickstart
  - https://platform.kimi.ai/docs/guide/kimi-k3-tool-calling-best-practice
  - https://platform.kimi.ai/docs/guide/kimi-k2-7-code-quickstart
  - https://platform.kimi.ai/docs/guide/kimi-k2-6-quickstart
  - https://platform.kimi.ai/docs/guide/use-reasoning-effort
  - https://platform.kimi.ai/docs/guide/use-thinking-models
  - https://platform.kimi.ai/docs/guide/use-tool-choice
  - https://platform.kimi.ai/docs/guide/use-dynamic-tool-loading
  - https://platform.kimi.ai/docs/guide/tool-call-repeat
  - https://platform.kimi.ai/docs/guide/response_format
  - https://platform.kimi.ai/docs/guide/use-partial-mode-feature-of-kimi-api
  - https://platform.kimi.ai/docs/guide/use-kimi-vision-model
  - https://platform.kimi.ai/docs/guide/context-caching
  - https://platform.kimi.ai/docs/guide/prompt-best-practice
  - https://platform.kimi.ai/docs/guide/benchmark-best-practice
  - https://platform.kimi.ai/docs/guide/claude-code-kimi
  - https://platform.kimi.ai/docs/guide/zero-data-retention
  - https://platform.kimi.ai/docs/guide/troubleshooting
  - https://platform.kimi.ai/docs/api/messages
  - https://www.kimi.ai/blog/kimi-k3
  - https://www.kimi.ai/blog/kimi-vendor-verifier
  - https://www.kimi.ai/blog
  - https://huggingface.co/moonshotai/Kimi-K3
  - https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE
  - https://huggingface.co/moonshotai/Kimi-K2.7-Code
  - https://huggingface.co/moonshotai/Kimi-K2.6
  - https://www.kimi.com/blog/kimi-k2-6.html
  - https://arxiv.org/html/2607.24653
  - https://www.aisi.gov.uk/blog/preliminary-assessment-of-kimi-k3s-cyber-capabilities
  - https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-moonshot-ai-kimi-k3.html
  - https://platform.kimi.ai/docs/models.md (read 2026-12-22)
  - https://platform.kimi.ai/docs/api/chat.md (read 2026-12-22)
  - https://platform.kimi.ai/docs/api/responses.md (read 2026-12-22)
  - https://platform.kimi.ai/docs/api/messages.md (read 2026-12-22)
  - https://platform.kimi.ai/docs/guide/context-caching.md (read 2026-12-22)
  - https://platform.kimi.ai/docs/guide/use-dynamic-tool-loading.md (read 2026-12-22)
  - https://platform.kimi.ai/docs/guide/use-tool-choice.md (read 2026-12-22)
  - https://platform.kimi.ai/docs/guide/tool-calling-best-practices.md (read 2026-12-22)
  - https://platform.kimi.ai/docs/guide/benchmark-best-practice.md (read 2026-12-22)
  - https://huggingface.co/moonshotai/Kimi-K3.1-Pro/raw/main/LICENSE (read 2026-12-22)
  - https://huggingface.co/moonshotai/Kimi-K3.1-Pro/raw/main/README.md (read 2026-12-22)
  - https://huggingface.co/api/models?author=moonshotai&sort=createdAt&direction=-1&limit=12 (read 2026-12-22)
  - https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges (read 2026-12-22)
  - https://www.kimi.ai/blog/kimi-k3-2-flash (read 2026-12-26)
  - https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart (read 2026-12-26)
  - https://platform.kimi.ai/docs/api/models-overview.md (read 2026-12-26)
  - https://vercel.com/changelog/kimi-k3-2-flash-now-available-on-ai-gateway (read 2026-12-26)
  - https://openrouter.ai/api/v1/models/moonshotai/kimi-k3.2-flash/endpoints (read 2026-12-26)
---

# Moonshot Kimi models

Moonshot AI trains the Kimi models and serves them through its API platform. Current and previous general generations have files here: [K3.1 Pro](kimi-k3.1-pro.md), its [Highspeed variant](kimi-k3.1-pro-highspeed.md), and [K3](kimi-k3.md). [K2.7 Code](kimi-k2.7-code.md) remains a separate coding class; [as-of 2026-12-22] Moonshot lists it, its Highspeed id
and K2.6 as deprecated [k1222-models]. K2.6 is retained in the lineage below, with no standalone file under the two-generation policy. The K3.1 catalogue and parameter changes were read on 2026-10-28; the older family research keeps its original dates. L [kimi-k31-models] [kimi-k31-parameters].

## Models and lineage

What Moonshot's changelog, model list, blog and model cards record ([kimi-changelog], [kimi-models], [kimi-blog-index]):

| Date | Release | Notes |
| --- | --- | --- |
| 2025-07 | Kimi K2 | Open-weight mixture-of-experts model; a `0905` revision followed in 2025-09. |
| 2025-11 | K2 Thinking | A reasoning model; the `kimi-k2` ids were retired on 2026-05-25. |
| 2026-01 | K2.5 | Retired from the API on 2026-08-31, together with the `moonshot-v1` models. |
| 2026-04-20 | K2.6 | General model with text, image and video input, thinking on by default and switchable, 256K context; 1T total parameters and 32B active. Deprecated; accounts registered before the new-account cutoff keep it (see [K2 access changes](#k31-release-and-k2-access-changes-as-of-2026-10-28)) [as-of 2026-12-22]. [k1222-models] |
| 2026-06 | K2.7 Code | Coding-focused model built on K2.6; thinking always on; a `kimi-k2.7-code-highspeed` id serves the same weights faster at twice the price. Public weights first appeared on 2026-06-11. Deprecated [as-of 2026-12-22]: new accounts cannot use it, and Moonshot plans to end service late in December 2026 (see [K2 access changes](#k31-release-and-k2-access-changes-as-of-2026-10-28)). [k1222-models, k1222-pricing] |
| 2026-07-16 | K3 | 2.8T total parameters, 104B active, 1M-token context, native vision; weights published 2026-07-27. On Amazon Bedrock from 2026-09-18. |
| 2026-10-23 | K3.1 Pro and Highspeed | Post-trained K3 successor, 1M context; API available; [weights and licence](kimi-k3.1-pro.md) public [as-of 2026-12-22] (Hugging Face repository created 2026-11-02). [k1222-hflist, k1222-lic] Vercel dates availability to October 23. L [kimi-k31-launch] [kimi-k31-release], read 2026-10-28. |

[as-of 2026-12-26] [Kimi K3.2 Flash](kimi-k3.2-flash.md), announced on 2026-12-22, opens a flash line and has a
file here. [as-of 2027-01-01] Moonshot's own API serves it now, and so do Amazon Bedrock and Fireworks
[refresh-jan1-4, refresh-jan1-5, refresh-jan1-6]. Vercel AI Gateway has offered it since December 25, and OpenRouter lists it too. Moonshot says that open weights will
follow. L [k1226-flash, k1226-quick], A [k1226-vercel, k1226-or]

How the models are classed here [as-of 2026-10-28]:

- **Kimi K, generations 3.1 and 3.** K3.1 Pro is current; K3 is the previous general generation. K2.6 is outside the two-generation file scope. L [kimi-k31-models].
- **Kimi K Flash, generation 3.2 [as-of 2026-12-26].** K3.2 Flash is the first model of this class. Moonshot places it beside K3.1 Pro, for frequent and routine work. [k1226-quick]
- **Kimi K Code, generation 2.7.** K2.7 Code has no successor: Moonshot has not released a K3 coding variant, and its pages describe K3 itself as the model for long-horizon coding.
- **Architecture.** K2.6 and K2.7 Code are one-trillion-parameter models with 384 experts, 8 chosen per token, and multi-head latent attention. K3 changes the attention (Kimi Delta Attention, a linear-attention layer, in 69 of 93 layers with gated latent attention in the rest) and uses 896 experts with 16 chosen per token. K3's weights are trained for 4-bit weights with 8-bit activations (MXFP4/MXFP8); K2.7 Code uses 4-bit integer weights [kimi-k3-hf] [kimi-k27-code-hf].
- **Licences.** K2.7 Code (and K2.6) use a modified MIT licence that adds one condition: a product with more than 100 million monthly users or more than $20 million a month in revenue must show the model's name in its interface. The K3 licence is custom: it allows use, copying, modification and resale, keeps the same name-display condition, and adds a rule for "Model as a Service" businesses (offering third parties meaningful control over inference or fine-tuning) with more than $20 million in revenue over twelve months, which must sign a separate agreement; internal use and use through Moonshot's own products or certified inference partners is exempt. This is a summary, not legal advice [kimi-k3-license]. [as-of 2026-12-22] K3.1 Pro has its own Kimi K3.1-Pro
  License with conditions of the same shape; see the [K3.1 Pro file](kimi-k3.1-pro.md) [k1222-lic].

## API surface

All from Moonshot's documentation read on 2026-10-03 ([kimi-api-overview], [kimi-model-params], [kimi-k3-quickstart]).

**Endpoints and ids**

- Base URL `https://api.moonshot.ai`. OpenAI Chat Completions and the OpenAI Responses format at `/v1`; the Anthropic Messages format at `/anthropic`. Authentication is a bearer key from the Kimi platform console.
- Ids: [as-of 2026-12-22] `kimi-k3.1-pro` and `kimi-k3.1-pro-highspeed` (Chat Completions, Responses and Messages)
  [k1222-chat, k1222-resp, k1222-msgs]; `kimi-k3` (the same three protocols); and the deprecated `kimi-k2.7-code`, `kimi-k2.7-code-highspeed` (same model as the previous, faster) and `kimi-k2.6`, which appear in the Chat Completions reference only, for accounts registered before the new-account cutoff [k1222-chat, k1222-resp, k1222-msgs, k1222-models]. Retired and returning 404: the `kimi-k2` series (2026-05-25), `kimi-k2.5` and `moonshot-v1` (2026-08-31). Claude Code reaches K3 through the alias `kimi-k3[1m]` on the Anthropic endpoint [kimi-claude-code].
- K3 is unlocked after a first top-up of at least one dollar; rate limits follow cumulative top-ups, from 1 concurrent request and 3 requests a minute at the lowest level to 100 and 300 at the top [kimi-limits].

**Limits and defaults**

- Context windows: 1,048,576 tokens for K3 and K3.1 Pro [as-of 2026-12-22] and 262,144 for K2.7 Code and K2.6. Output is bounded by the window minus the prompt; K3's `max_completion_tokens` defaults to 131,072 and can reach 1,048,576 [kimi-troubleshooting], and [as-of 2026-12-22]
  so does that of both K3.1 variants [k1222-chat].
- Sampling is fixed, as the [model-parameter rules below](#family-wide-behaviour) set out. The OpenAI SDK needs `extra_body` for the Kimi-specific `thinking` field; `partial` is a flag on an assistant message, not a top-level field [kimi-api-overview].
- Prices per million tokens: K3 $3.00 input, $15.00 output, $0.30 cached input, with cache writes at $3.00 for a five-minute lifetime or $6.00 for one hour. K2.7 Code $0.95, $4.00 and $0.19. K2.6 $0.95, $4.00 and $0.16. There are no context-length surcharges [kimi-pricing]. [as-of 2026-12-22] K3.1 Pro: $2 input, $10 output, $0.20
  cached, cache writes $2 (5 minutes) and $4 (1 hour). K3.1 Pro Highspeed: $4, $20, $0.20, writes $4 and $8
  [k1222-pricing].

**Features**

- Context caching is automatic for repeated prefixes. K3 and K3.1 [as-of 2026-12-22] entries live five minutes by default, or one hour if the request that first writes the entry asks for it (`prompt_cache_options.ttl` on Chat Completions and Responses, a top-level `cache_control` on the Messages format, where a
  request without it reads and writes with the five-minute lifetime [as-of 2026-12-22] [k1222-cc, k1222-msgs]). [as-of 2026-12-22] The entry keeps that lifetime: a hit renews it for the same duration, new text added to the prefix is written under it, and a different lifetime applies only after the entry expires. The guide also says the two lifetimes do not share entries; how these two statements combine is UNVERIFIED [k1222-cc]. Caches are isolated per organisation and cannot be cleared by hand. [as-of 2026-12-22] K3-series models (K3 and K3.1) price regular input, cache reads and cache writes separately, each for its own portion of the input, and charge a write once; K2 models have no write charge
  [k1222-cc, k1222-pricing].
- Tool calling with `tool_choice`, which [as-of 2026-12-22] differs by endpoint: Chat Completions takes `auto`, `none`,
  `required` or a named function (which returns 400 with thinking on); Messages takes `auto`, `any`, `none`; Responses
  lists only `auto` [k1222-chat, k1222-tc, k1222-msgs, k1222-resp]. On Messages the value is an object, so forcing a call
  is `{"type": "any"}`, not a bare string [k1222-msgs]. Official tools come through a Formula endpoint, and a web-search API launched in September 2026. Moonshot says the older built-in search feature is undergoing a revision and advises against using it in the short term [kimi-k3-quickstart].
- Adding tools partway through a conversation [as-of 2026-12-22] depends on the protocol:
  - Chat Completions (K3 and later; K2 models fail): append a `system` message that has a `tools` field with complete definitions and no `content`. The server does not keep these declarations, so send the earlier ones again for as long as the tools are needed [k1222-dyn].
  - Responses: the reference defines an `additional_tools` input item (role `developer`) that adds tools from its position on [k1222-resp]. The dynamic-loading guide does not cover it, and its behaviour was not tested, so dynamic loading on Responses is UNVERIFIED. Do not use the Chat Completions message form or `tool_choice: required` there.
  - Messages: no way to do this was found in the reference; UNVERIFIED [k1222-msgs].
- Files API for text extraction, images and videos (referenced as `ms://<file id>`); a Batch API; Zero Data Retention for enterprise customers, which does not cover images or videos sent as direct file uploads. The ZDR page says enterprise data is not used for training by default and that automated content-safety review applies to all traffic [kimi-zdr].
- Self-hosting: vLLM, SGLang and (K3, and K3.1 Pro [as-of 2026-12-22]) TokenSpeed are listed runtimes; K3.1 Pro replaces
  K3's Gated MLA layers with Gated DeepSeek Sparse Attention [k1222-card]; K3's weights need large accelerator groups, and Moonshot recommends supernode deployments of 64 or more accelerators [kimi-k3-hf] [kimi-k3-blog].
- Third-party hosting: Amazon Bedrock lists K3 (global and US cross-Region profiles, 1M context, explicit prompt caching with at least 30-minute retention, priority and flex service levels at 1.75 and 0.5 times the standard price) and recommends its OpenAI-compatible APIs over Converse [aws-bedrock-kimi-k3].

## Prompting guides

Moonshot's guides, and what each says:

| Guide | Content |
| --- | --- |
| Best practices for prompts | A general, model-independent guide: give details, assign a role, separate parts with delimiters such as XML tags or triple quotes, write the steps, show examples, ask for lengths in paragraphs or bullets rather than word counts, supply reference text, split complex tasks and summarise long chats. |
| Kimi API Tool Calling Best Practices (formerly the K3 tool-calling guide; examples use `kimi-k3.1-pro`) [as-of 2026-12-22] [k1222-tools] | For large tool inventories, on Chat Completions: declare a search tool plus a few core tools, force the first turn with `tool_choice: required`, inject definitions as they are found, set the effort level before the conversation starts. |
| Reasoning effort, thinking models | Effort values and defaults; preserved thinking; keep `reasoning_content`; set `max_tokens` high; stream. |
| Tool choice, dynamic tool loading | On Chat Completions [as-of 2026-12-22]: how `tool_choice` works, and how appending tool definitions keeps the prefix cache. [k1222-tc, k1222-dyn] |
| How to fix repeated tool calls | Check the message layout first; detect identical consecutive calls on the client and add a reminder to the system prompt after 3 repeats and a stronger one after 5 and 8. |
| Structured output, partial mode, vision, context caching | Request formats, limits and cost behaviour. |
| Benchmarking best practices | [as-of 2026-12-22] Use the official API and current models, stream, set sampling and effort from the current parameter reference, and decide maximum tokens, sample counts and set sizes by evaluating the current model. [k1222-bench] |
| Launch blog's limitations note (K3) | Two cautions in Moonshot's words: quality can become unstable when a harness does not pass thinking back or a session is switched to K3 mid-way, and K3 can make unexpected decisions on the user's behalf when it meets small problems or ambiguity, so it suggests explicit behavioural limits in the system prompt or AGENTS.md. |

Moonshot names its own Kimi Code command-line tool as the framework each model works best with, and its report trained K3 with environments that can instantiate Kimi Code, Claude Code, Codex, OpenClaw and Hermes [kimi-k3-hf] [kimi-k3-report].

How the advice has moved from K2.6 to K3: K2.6 leaves `reasoning_content` optional across turns (it keeps it when `thinking.keep` is `all`); K2.7 Code made keeping it mandatory; K3 requires the whole assistant message, reasoning and tool calls included, and replaced the `thinking` object with a top-level `reasoning_effort` field that has three levels and a maximum default. Moonshot added a required-tool choice and dynamic tool loading with K3 (on Chat Completions, for K3 and later [as-of 2026-12-22]) [k1222-dyn].

## System-card practice

For a release Moonshot publishes a blog post, a Hugging Face model card with a benchmark table and footnotes, and for K3 a technical report (on arXiv and GitHub). Documents differ by model:

- **K3.** The blog, the card and the [report](https://arxiv.org/html/2607.24653) give per-benchmark settings and harnesses and say which rows are internal or cited from others. The report has an internal cyber-security evaluation (vulnerability discovery, and an exploit suite of 36 tasks) and cites an independent UK AISI and CAISI assessment. It has no alignment, refusal, over-refusal, sycophancy or prompt-injection evaluation and no deployment-safeguard section ([kimi-k3-report], [uk-aisi-caisi-k3]).
- **K3.1 Pro [as-of 2026-12-22].** No system card was found. The launch post has a cybersecurity section, and the
  Hugging Face card a benchmark table with footnotes. See the [K3.1 Pro file](kimi-k3.1-pro.md#what-the-system-card-reports).
  [k1222-blog, k1222-card]
- **K3.2 Flash [as-of 2026-12-26].** A launch post and a quickstart; no system card was found.
  [k1226-flash, k1226-quick]
- **K2.7 Code.** The Hugging Face card only: a six-row table against GPT-5.5 and Claude Opus 4.8 and the run settings. No report, no safety content [kimi-k27-code-hf].
- **K2.6.** The Hugging Face card and the tech blog only: a benchmark table against GPT-5.4, Claude Opus 4.6 and Gemini 3.1 Pro, the run settings, and deployment notes. No system card, no safety content [kimi-k26-hf].

Moonshot's own tables disclose some run caveats that are useful to read: for K3's in-house coding benchmark it lists the refusals and fallbacks that competing models hit (for example 10 of 80 tasks entering one competitor's cyber guard), and it excludes those models from its cyber suite because they refuse the tasks [kimi-k3-hf] [kimi-k3-report]. Rows marked in-house (Kimi Code Bench, Kimi Claw 24/7 Bench, Kimi Webdev Bench) have no outside check, and some competitor numbers are cited from other leaderboards rather than rerun.

## Family-wide behaviour

**Thinking and preserved reasoning.** K3 and K2.7 Code always think; K2.6 thinks by default and can be switched off. Reasoning comes back as `reasoning_content`, ahead of `content` in a stream, and counts against `max_tokens`. K3 and K2.7 Code are trained with earlier reasoning kept in the conversation: the whole assistant message from every turn must be sent back unchanged. Moonshot warns that a harness that drops it, or a session moved to K3 from another model, can make generation quality highly unstable [kimi-thinking-models] [kimi-k3-blog].

**Fixed parameters.** `temperature` is fixed at 1.0 (K2.6 uses 0.6 without thinking), `top_p` at 0.95, `n` at 1 and both penalties at 0; sending any other value returns an error, so Moonshot says to leave them out. For self-hosted K3 the report recommends top-p 0.95 for reasoning and knowledge work and 1.0 for coding and agents, which the hosted API cannot do [kimi-model-params] [kimi-k3-report].

**Effort [as-of 2026-10-28].** K3 and both K3.1 variants have `reasoning_effort` (low, high, max; default max). Changing it in the middle of a conversation invalidates the prefix cache [kimi-model-params] [kimi-k31-parameters]. [as-of 2026-12-26] K3.2 Flash has five levels: it adds `medium` and `xhigh`, and its default is also `max` [k1226-params].

**Tool choice [as-of 2026-10-28].** On Chat Completions (see API surface for the other endpoints [as-of 2026-12-22]),
`required` works on K3 and both K3.1 variants and returns an error on K2.7 Code and K2.6. Forcing one named function is incompatible with thinking and returns 400, so it is unavailable for K3 and K2.7 Code [kimi-tool-choice]. The K3.1 parameter table confirms `auto`, `none` and `required` [kimi-k31-parameters].

**Multi-step tool use.** For K2.7 Code and K2.6, Moonshot says to keep all reasoning from the current task in the context, set `max_tokens` to at least 16,000, stream, and leave `temperature` alone; for K3 its rule is to return each complete assistant message unchanged [kimi-thinking-models] [kimi-k3-quickstart].

**Vision.** `content` must be an array of parts, never a serialised string. No Kimi vision model takes public image URLs: use base64 or an uploaded file id. Videos go through uploaded ids. Moonshot advises images up to 4K (4096 by 2160) and video up to full HD, since larger input costs time without improving understanding. SVG is rejected; animated GIF or WebP may be decoded and billed as video. The request body may not exceed 100 MB [kimi-vision].

**Structured output.** `response_format` takes `json_object` or `json_schema`; set `strict` to true and keep schemas inside Moonshot's JSON Schema subset. K3 supports nested objects, arrays and `anyOf`. Parse only `content`, never `reasoning_content`. In partial mode with thinking, the previous `reasoning_content` goes back with the prefix, and a small `max_tokens` can end a reply inside the reasoning [kimi-response-format] [kimi-partial-mode].

**Third-party deployments.** Moonshot found that scores from other providers' hosted copies of its models, from K2 Thinking on, differed from its own API, and published a Vendor Verifier alongside K2.6 (April 2026) that checks parameter enforcement, image and long-output behaviour and tool-call accuracy, and it enforces the fixed sampling values and the reasoning-passback check on its own API for the same reason. On Bedrock, K3's Converse API fails when earlier reasoning blocks are sent; Bedrock advises its OpenAI-compatible APIs [kimi-vendor-verifier] [aws-bedrock-kimi-k3].

**Safeguards as measured by others.** The UK AI Security Institute and CAISI, in a joint preliminary assessment of K3 (2026-07-23), found that its safeguards did not stop it attempting exploit development or offensive cyber operations, and that its cyber capability sat well below the leading US models ([uk-aisi-caisi-k3], with the figures in the [K3 file](kimi-k3.md#what-the-system-card-reports)).

[as-of 2026-12-22] On K3.1 Pro, the UK AI Security Institute reported on 2026-12-08 that the model refused none of its
cyber tasks and, on three new cyber ranges, performed comparably with Claude Mythos 5 run with system safeguards
disabled. The ranges had no active defenders, with 10 attempts on two and 12 on the third; neither model completed the
hardest. [k1222-aisi]

### K3.1 release and K2 access changes [as-of 2026-10-28]

Moonshot applies K3's parameter constraints to both K3.1 variants. The [new model files](kimi-k3.1-pro.md) record the current API details and benchmark limits. [as-of 2026-12-22] The weights are public under the Kimi K3.1-Pro License [k1222-lic, k1222-hflist]. [as-of 2026-12-22]
The model list labels `kimi-k2.7-code`, its Highspeed id and `kimi-k2.6` deprecated, and keeps access for accounts
registered before November 1. The pricing page starts the block on new accounts on October 31, 2026; it says existing
accounts are not affected by that step. The exact cutoff day is therefore UNVERIFIED. The pricing page plans to end
service for the K2 series late in December 2026 and names no day [k1222-models, k1222-pricing]. [as-of 2027-01-01] That
period has passed. The model list still shows the plan, and no page read confirms that the service ended, so access is
UNVERIFIED [refresh-jan1-24]. L [kimi-k31-models] [kimi-k31-parameters] [kimi-k31-launch].

## Open questions

- Whether Moonshot will publish an alignment, refusal or prompt-injection evaluation for K3; the report has only a cyber section.
- K2.6's exact release day (Moonshot's pages say only April 2026) and the exact day in late December 2026 on which the
  API stops serving the K2 models [as-of 2026-12-22].
- K2.7 Code's exact release day; the changelog gives only June 2026.
- Independent results for K3 on the METR time horizon and Artificial Analysis's coding-agent index, neither of which listed it.
- Whether a distinct K3.1 coding variant will follow; the general K3.1 release is now documented [kimi-k31-launch] [as-of 2026-10-28].

## Sources

| Id | URL | Kind | Read |
| --- | --- | --- | --- |
| kimi-models | https://platform.kimi.ai/docs/models | L | 2026-10-03 |
| kimi-changelog | https://platform.kimi.ai/docs/platform-changelog | L | 2026-10-03 |
| kimi-api-overview | https://platform.kimi.ai/docs/api/overview | L | 2026-10-03 |
| kimi-model-params | https://platform.kimi.ai/docs/api/models-overview | L | 2026-10-03 |
| kimi-pricing | https://platform.kimi.ai/docs/pricing/chat | L | 2026-10-03 |
| kimi-limits | https://platform.kimi.ai/docs/pricing/limits | L | 2026-10-03 |
| kimi-k3-quickstart | https://platform.kimi.ai/docs/guide/kimi-k3-quickstart | L | 2026-10-03 |
| kimi-thinking-models | https://platform.kimi.ai/docs/guide/use-thinking-models | L | 2026-10-03 |
| kimi-tool-choice | https://platform.kimi.ai/docs/guide/use-tool-choice | L | 2026-10-03 |
| kimi-response-format | https://platform.kimi.ai/docs/guide/response_format | L | 2026-10-03 |
| kimi-partial-mode | https://platform.kimi.ai/docs/guide/use-partial-mode-feature-of-kimi-api | L | 2026-10-03 |
| kimi-vision | https://platform.kimi.ai/docs/guide/use-kimi-vision-model | L | 2026-10-03 |
| kimi-context-caching | https://platform.kimi.ai/docs/guide/context-caching | L | 2026-10-03 |
| kimi-troubleshooting | https://platform.kimi.ai/docs/guide/troubleshooting | L | 2026-10-03 |
| kimi-claude-code | https://platform.kimi.ai/docs/guide/claude-code-kimi | L | 2026-10-03 |
| kimi-zdr | https://platform.kimi.ai/docs/guide/zero-data-retention | L | 2026-10-03 |
| kimi-k3-blog | https://www.kimi.ai/blog/kimi-k3 | L | 2026-10-03 |
| kimi-vendor-verifier | https://www.kimi.ai/blog/kimi-vendor-verifier | L | 2026-10-03 |
| kimi-blog-index | https://www.kimi.ai/blog | L | 2026-10-03 |
| kimi-k3-hf | https://huggingface.co/moonshotai/Kimi-K3 | L | 2026-10-03 |
| kimi-k3-license | https://huggingface.co/moonshotai/Kimi-K3/blob/main/LICENSE | L | 2026-10-03 |
| kimi-k27-code-hf | https://huggingface.co/moonshotai/Kimi-K2.7-Code | L | 2026-10-03 |
| kimi-k26-hf | https://huggingface.co/moonshotai/Kimi-K2.6 | L | 2026-10-03 |
| kimi-k3-report | https://arxiv.org/html/2607.24653 | L | 2026-10-03 |
| uk-aisi-caisi-k3 | https://www.aisi.gov.uk/blog/preliminary-assessment-of-kimi-k3s-cyber-capabilities | M | 2026-10-03 |
| aws-bedrock-kimi-k3 | https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-moonshot-ai-kimi-k3.html | L | 2026-10-03 |

Sources added for the sections dated 2026-10-28:

- [kimi-k31-launch] <https://www.kimi.ai/blog/kimi-k3-1-pro> (L), read 2026-10-28.
- [kimi-k31-models] <https://platform.kimi.ai/docs/models> (L), read 2026-10-28.
- [kimi-k31-parameters] <https://platform.kimi.ai/docs/api/models-overview> (L), read 2026-10-28.
- [kimi-k31-release] <https://vercel.com/changelog/kimi-k3-1-pro-and-kimi-k3-1-pro-highspeed-are-available-now-in-ai-gateway> (L), read 2026-10-28.

Sources added for the passages dated 2026-12-22:

- [k1222-models] <https://platform.kimi.ai/docs/models.md> (L), read 2026-12-22.
- [k1222-chat] <https://platform.kimi.ai/docs/api/chat.md> (L), read 2026-12-22.
- [k1222-resp] <https://platform.kimi.ai/docs/api/responses.md> (L), read 2026-12-22.
- [k1222-msgs] <https://platform.kimi.ai/docs/api/messages.md> (L), read 2026-12-22.
- [k1222-pricing] <https://platform.kimi.ai/docs/pricing/chat> (L), read 2026-12-22.
- [k1222-cc] <https://platform.kimi.ai/docs/guide/context-caching.md> (L), read 2026-12-22.
- [k1222-dyn] <https://platform.kimi.ai/docs/guide/use-dynamic-tool-loading.md> (L), read 2026-12-22.
- [k1222-tc] <https://platform.kimi.ai/docs/guide/use-tool-choice.md> (L), read 2026-12-22.
- [k1222-tools] <https://platform.kimi.ai/docs/guide/tool-calling-best-practices.md> (L), read 2026-12-22.
- [k1222-bench] <https://platform.kimi.ai/docs/guide/benchmark-best-practice.md> (L), read 2026-12-22.
- [k1222-lic] <https://huggingface.co/moonshotai/Kimi-K3.1-Pro/raw/main/LICENSE> (L), read 2026-12-22.
- [k1222-card] <https://huggingface.co/moonshotai/Kimi-K3.1-Pro/raw/main/README.md> (L), read 2026-12-22.
- [k1222-hflist] <https://huggingface.co/api/models?author=moonshotai&sort=createdAt&direction=-1&limit=12> (L), read 2026-12-22.
- [k1222-blog] <https://www.kimi.ai/blog/kimi-k3-1-pro> (L), read 2026-12-22.
- [k1222-aisi] <https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges> (M), read 2026-12-22.

Sources added for the passages dated 2026-12-26:

- [k1226-flash] <https://www.kimi.ai/blog/kimi-k3-2-flash> (L), read 2026-12-26.
- [k1226-quick] <https://platform.kimi.ai/docs/guide/kimi-k3-2-flash-quickstart> (L), read 2026-12-26.
- [k1226-params] <https://platform.kimi.ai/docs/api/models-overview.md> (L), read 2026-12-26.
- [k1226-vercel] <https://vercel.com/changelog/kimi-k3-2-flash-now-available-on-ai-gateway> (A), read 2026-12-26.
- [k1226-or] <https://openrouter.ai/api/v1/models/moonshotai/kimi-k3.2-flash/endpoints> (A), read 2026-12-26.
