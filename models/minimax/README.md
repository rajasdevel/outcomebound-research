---
last_checked: 2026-10-03
volatility: MONITOR (lineage, guides and API behaviour change at each release; prices, plans and thinking defaults are VOLATILE and are held in the model cards)
sources:
  - https://platform.minimax.io/docs/guides/models-intro
  - https://platform.minimax.io/docs/guides/text-generation
  - https://platform.minimax.io/docs/api-reference/text-anthropic-api
  - https://platform.minimax.io/docs/api-reference/text-openai-api
  - https://platform.minimax.io/docs/api-reference/text-chat-openai
  - https://platform.minimax.io/docs/api-reference/responses-create
  - https://platform.minimax.io/docs/guides/text-m3-function-call
  - https://platform.minimax.io/docs/guides/text-m2-agent-generalization
  - https://platform.minimax.io/docs/api-reference/text-prompt-caching
  - https://platform.minimax.io/docs/api-reference/anthropic-api-compatible-cache
  - https://platform.minimax.io/docs/guides/rate-limits
  - https://platform.minimax.io/docs/guides/pricing-paygo
  - https://platform.minimax.io/docs/guides/pricing-token-plan
  - https://platform.minimax.io/docs/release-notes/models
  - https://platform.minimax.io/docs/m-plan/intro
  - https://platform.minimax.io/docs/m-plan/token-plan-notice
  - https://platform.minimax.io/docs/m-plan/claude-code
  - https://platform.minimax.io/docs/m-plan/codex
  - https://platform.minimax.io/docs/guides/local-deploy-m3
  - https://www.minimax.io/blog/minimax-m3
  - https://www.minimax.io/models/text/m3
  - https://www.minimax.io/news/minimax-m27-en
  - https://www.minimax.io/news/minimax-m21
  - https://platform.minimax.io/docs/llms-full.txt
  - https://agent.minimax.io/tools/m3-1-flash-preview
  - https://huggingface.co/MiniMaxAI/MiniMax-M3
  - https://huggingface.co/MiniMaxAI/MiniMax-M3/blob/main/LICENSE
  - https://huggingface.co/MiniMaxAI/MiniMax-M2.7
  - https://huggingface.co/MiniMaxAI/MiniMax-M2.7/blob/main/LICENSE
  - https://github.com/MiniMax-AI/MiniMax-M2.7/blob/main/docs/tool_calling_guide.md
  - https://arxiv.org/abs/2606.13392
  - https://arxiv.org/abs/2601.10343
  - https://openrouter.ai/api/v1/models
  - https://artificialanalysis.ai/models/minimax-m3
  - https://artificialanalysis.ai/models/minimax-m2-7
  - https://artificialanalysis.ai/agents/coding
  - https://datanorth.ai/news/minimax-releases-m3-1-flash-preview
  - https://startupfortune.com/minimax-slips-a-new-coding-model-into-its-agent-tool-without-a-price-tag/
  - https://platform.minimax.io/docs/api-reference/speech-t2a-http
  - https://platform.minimax.io/docs/guides/speech-t2a-websocket
  - https://platform.minimax.io/docs/api-reference/voice-design-design
  - https://www.minimax.io/news/minimax-speech-28
  - https://www.minimax.io/news/minimax-speech-26
  - https://artificialanalysis.ai/text-to-speech
  - https://www.minimax.io/blog/minimax-m31f (read 2026-10-31)
  - https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash (read 2026-10-31)
  - https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/blob/main/LICENSE (read 2026-10-31)
  - https://platform.minimax.io/docs/faq/models (read 2026-10-31)
  - https://artificialanalysis.ai/models/minimax-m3-1-flash (read 2026-10-31)
  - https://platform.minimax.io/docs/release-notes/models.md (read 2026-12-22)
  - https://www.minimax.io/blog/m4 (read 2026-12-22)
  - https://platform.minimax.io/docs/guides/models-intro.md (read 2026-12-22)
  - https://platform.minimax.io/docs/guides/text-models-matrix.md (read 2026-12-22)
  - https://platform.minimax.io/docs/guides/text-generation.md (read 2026-12-22)
  - https://platform.minimax.io/docs/api-reference/text-anthropic-api.md (read 2026-12-22)
  - https://platform.minimax.io/docs/api-reference/text-openai-api.md (read 2026-12-22)
  - https://platform.minimax.io/docs/api-reference/text-chat-openai.md (read 2026-12-22)
  - https://platform.minimax.io/docs/api-reference/responses-create.md (read 2026-12-22)
  - https://platform.minimax.io/docs/api-reference/text-prompt-caching.md (read 2026-12-22)
  - https://platform.minimax.io/docs/faq/models.md (read 2026-12-22)
  - https://platform.minimax.io/docs/guides/rate-limits.md (read 2026-12-22)
  - https://platform.minimax.io/docs/pricing/overview.md (read 2026-12-22)
  - https://platform.minimax.io/docs/m-plan/intro.md (read 2026-12-22)
  - https://platform.minimax.io/docs/m-plan/model-pairing-guide.md (read 2026-12-22)
  - https://platform.minimax.io/docs/guides/transparency.md (read 2026-12-22)
  - https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf (read 2026-12-22)
  - https://www.vals.ai/blogs/minimax-m4-safety-and-alignment (read 2026-12-22)
---

# MiniMax models

MiniMax publishes its M series of language models through its own API, through subscription plans used in its own
agent application and in third-party coding tools, and (for M2.7, M3 and M3.1 Flash) as open weights; M4 weights are announced but not yet released [as-of 2026-12-22] [mm22-blog-m4]. This page holds what is true
of every MiniMax model in this library: the lineage, the API surface, the guidance MiniMax publishes, what it publishes
instead of a system card, and behaviour that carries across models. The model files say what differs for each: [MiniMax M4](MiniMax-M4.md), [MiniMax M4 Highspeed](MiniMax-M4-Highspeed.md), [MiniMax M3.1 Flash](MiniMax-M3.1-Flash.md), [MiniMax M3](MiniMax-M3.md) and
[Archived MiniMax M2.7](https://github.com/rajasdevel/outcomebound-research/blob/6ebf4b829a0740d2ddec3e2248df950949a7cd4e/models/minimax/MiniMax-M2.7.md). MiniMax also sells speech synthesis models (Speech 2.8 and Speech 2.6) through the same platform. Two of them, Speech 2.8 HD and Speech 2.8 Turbo, are in this library as voice actor models, and their files are [MiniMax Speech 2.8 HD](speech-2.8-hd.md) and [MiniMax Speech 2.8 Turbo](speech-2.8-turbo.md).

## Models and lineage

**Card coverage [as-of 2026-12-20].** [MiniMax M4](MiniMax-M4.md), [MiniMax M4 Highspeed](MiniMax-M4-Highspeed.md). The release and API details in each file have their own sources. Earlier comparisons below retain their original dates. Both M4 routes share one generation. Their prices differ.

Dates are from MiniMax's release notes unless a row says otherwise. [minimax-release-notes]

| Model | Released | What changed for people who write prompts or call the API |
| --- | --- | --- |
| M2 | 2025-10-27 | Reasons between tool calls (interleaved thinking); the full history, thinking included, must be kept; 204,800-token context. |
| M2.1 | 2025-12-22 | Coding focus; MiniMax says replies and thought chains are more concise than M2's, results are stable in Claude Code, Droid, Cline, Kilo Code, Roo Code and BlackBox, and it supports Skill.md, Claude.md and agent.md files, cursor rules and slash commands. |
| M2.5 | 2026-02 | Programming, tool calling and search, office work. [as-of 2026-10-31] Closed to new users on 2026-10-19 and retiring on 2026-11-18, with M2.7. [minimax-model-list] |
| M2.7 | 2026-03-18 | Agent teams, skills and dynamic tool search; thinking always on; a faster `-highspeed` id of the same model; open weights from 2026-04-09. [as-of 2026-10-31] Closed to new API users on 2026-10-19; API retirement on 2026-11-18; plan requests already go to M3.1 Flash. [minimax-model-list] |
| M3 | 2026-06-01 | About 428B parameters (23B active), native image and video input, 1M-token context from a sparse-attention design, thinking switchable; open weights from 2026-06-02. |
| M3.1 Flash Preview | 2026-09-27 (press date) | Always-on thinking with five effort levels; offered only through the M Plan subscription and MiniMax Code, with no pay-as-you-go API, weights or price. [as-of 2026-10-31] Retired; requests that use its name are served by M3.1 Flash. [minimax-m-plan] |
| [M3.1 Flash](MiniMax-M3.1-Flash.md) | 2026-10-19 | The GA successor of the preview: same thinking rules and effort levels; pay-as-you-go at US$0.15 input, US$0.60 output and US$0.015 cached per million tokens; open weights (MiniMax Community License; first Hugging Face commit 2026-10-23); MiniMax claims nearly three times faster inference and 70% lower agent-task cost than the previous generation. [minimax-m31-blog, minimax-pricing-1031, minimax-m31-hf] |
| [M4](MiniMax-M4.md) and [M4 Highspeed](MiniMax-M4-Highspeed.md) | 2026-12-03 (M4; no MiniMax page read dates Highspeed [as-of 2026-12-22]) | [as-of 2026-12-22] 2.74T total and 66B active parameters, 1M context, image and video input, always-on thinking with effort `low` to `max`; open weights announced, not yet released. MiniMax says Highspeed has the same performance at about 2 to 3 times the output speed, pay-as-you-go only. [mm22-release, mm22-blog-m4, mm22-models, mm22-matrix] |
| Speech 2.6 | 2025-10-29 (release notes; the launch page says 2025-10-30) | Speech synthesis, HD and Turbo: an `emotion` request field with `fluent` and `whisper` values, pause markers and inline respelling; under 250 ms end to end per MiniMax. No inline sound tags, so it has no file here. [mm-release-notes, mm-news-26, mm-t2a-http] |
| Speech 2.8 | 2026-01-23 (release notes; Artificial Analysis dates it 2026-02-14) | Speech synthesis, HD and Turbo: adds 19 interjection tags in parentheses (laughs, sighs, breath and others); the `emotion` field loses `fluent` and `whisper`. Files: [HD](speech-2.8-hd.md), [Turbo](speech-2.8-turbo.md). [mm-release-notes, mm-t2a-http] |

Other facts about the line:

- A dialogue model, MiniMax-M2-her (64K context, replies of up to 2,048 tokens, role-play and character chat), has no
  file here. [as-of 2026-10-31] MiniMax's model list marks it retired. [minimax-model-list, openrouter-models]
- [as-of 2026-12-22] MiniMax's models overview now lists M3 under legacy models, while its model list still shows M3
  as available. [mm22-models, mm22-faq]
- Classes in this library [as-of 2026-12-20]: MiniMax M (M4 and M3) and MiniMax M Flash (M3.1 Flash).
  At the October 31 review, MiniMax's pages
  called M3.1 Flash "the latest M-series language model", so it could be read as the 3.1 generation of the M class, which
  would have put M2.7 outside the two-generation scope at that time. Flash stays separate because its id says Flash, the
  launch post calls it a next-generation Flash model and says a Pro model will follow, and no non-Flash M3.1 exists. The
  M3.1 Flash card replaced the preview card, because MiniMax retired the preview. [minimax-text-generation,
  minimax-m31-blog, minimax-m-plan]
- [as-of 2026-10-31] MiniMax retires the M2.5 and M2.7 families: closed to new users on 2026-10-19 and retired on
  2026-11-18, after which API requests to them fail; from 2026-10-19 M Plan and Token Plan requests to them go to M3.1
  Flash under the old names. The same page already lists M2.7, M2.5, M2.1, M2 and their `-highspeed` ids as retired, and
  the pricing and rate-limit pages no longer list them. Artificial Analysis marks M2.7 deprecated.
  [minimax-model-list, minimax-pricing-1031, aa-minimax-m2-7]
- The M3 and M2.7 licences both carry a prohibited-use appendix; M2.7's licence is non-commercial, M3's allows commercial
  use under conditions. See the model files. [minimax-m3-license, minimax-m27-license]
- Classes in this library for speech: MiniMax Speech HD and MiniMax Speech Turbo, both at generation 2.8. Speech 2.6 and earlier (Speech-02, Speech-01) have no file. Pay-as-you-go lists US$100 per 1M characters for HD and US$60 for Turbo. [mm-paygo, mm-t2a-http]

## API surface

**Endpoints.** The Anthropic-compatible endpoint is the one MiniMax recommends, because it carries thinking blocks and
interleaved thinking. [minimax-text-generation]

| Protocol | Base URL |
| --- | --- |
| Anthropic Messages (recommended) | `https://api.minimax.io/anthropic` (the tool-use guide named a China endpoint, `api.minimax.cn`; the page that now answers at its URL does not [as-of 2026-12-22] [mm22-textgen]) |
| OpenAI Chat Completions | `https://api.minimax.io/v1` |
| OpenAI Responses | `https://api.minimax.io/v1/responses` |
| US hosting by partners [as-of 2026-12-22] (M4 and M4 Highspeed only) | `https://api-us.minimax.io/anthropic` and `https://api-us.minimax.io/v1`; pay-as-you-go key only, zero data retention on by default [mm22-models, mm22-textgen] |

Pay-as-you-go uses an Open Platform API key; the M Plan and Token Plan use a Subscription Key. Model ids [as-of 2026-12-22]: `MiniMax-M4`, `MiniMax-M4-Highspeed` (pay-as-you-go only),
`MiniMax-M3.1-Flash`, `MiniMax-M3` and the third-party `DeepSeek-Flash`. The Anthropic-compatible and OpenAI-compatible
references list all five. The M2.5 and M2.7 ids are listed as retired. The Anthropic-compatible API has a
token-counting endpoint. [mm22-textgen, mm22-anthropic, mm22-openai, mm22-faq]

**Parameters** (Anthropic-compatible and OpenAI-compatible references; the rows describe MiniMax's own models, not
`DeepSeek-Flash`). [minimax-anthropic-api, minimax-openai-api, minimax-chat-openai-ref]

| Field | What the references say |
| --- | --- |
| `temperature` | [as-of 2026-12-22] Not supported for M4, M4 Highspeed, M3.1 Flash and M3: fixed at 1. [mm22-matrix] |
| `top_p` | [as-of 2026-12-22] Not supported for M4, M4 Highspeed, M3.1 Flash and M3: fixed at 0.95. [mm22-matrix] |
| `max_tokens` / `max_completion_tokens` / `max_output_tokens` | [as-of 2026-12-22] The cap field is `max_tokens` on Messages, `max_completion_tokens` on Chat Completions (`max_tokens` is its legacy form) and `max_output_tokens` on Responses. Thinking uses part of the cap. With a small cap, a Messages reply can stop with `stop_reason: max_tokens` before any text; the Chat reference says the same of `finish_reason: length` for its legacy field. Responses lists `max_output_tokens` as a reason for an incomplete response. [as-of 2026-12-22] [mm22-anthropic, mm22-openai, mm22-resp] Default and maximum output: M4 and M4 Highspeed 128K and 256K; M3.1 Flash 128K and 512K; M3 64K and 512K. [mm22-matrix] |
| `thinking` | `adaptive`, `enabled` or `disabled`; the effect depends on the model (see below). [as-of 2026-12-22] [mm22-anthropic, mm22-openai] |
| `output_config.effort` / `reasoning_effort` / `reasoning.effort` | [as-of 2026-12-22] Thinking depth for M4, M4 Highspeed and M3.1 Flash: `low`, `medium`, `high`, `xhigh`, `max`; default `max`; `none` is not supported. M3 has no depth tuning. [mm22-matrix, mm22-anthropic] |
| `reasoning_split` | [as-of 2026-12-22] No longer named in the OpenAI-compatible references read; they show thinking returned separately in `reasoning_content`. [mm22-openai, mm22-chat] |
| `service_tier` | [as-of 2026-12-22] `standard` or `priority` on M3 only; M4, M4 Highspeed and M3.1 Flash do not support it. Priority costs 1.5 times the standard price. [mm22-matrix, mm22-pricing] |
| `tools`, `tool_choice` | Tools on all three protocols. [as-of 2026-12-22] The Anthropic and Responses references accept only `tool_choice: auto`; the Chat Completions reference read lists no `tool_choice`. [mm22-anthropic, mm22-resp, mm22-chat] |
| Ignored | On the Anthropic endpoint: `top_k`, `stop_sequences`, `mcp_servers`, `context_management`, `container`. On the OpenAI endpoint: `presence_penalty`, `frequency_penalty`, `logit_bias`; `n` must be 1; `function_call` is unsupported. |

**Thinking by model.** [minimax-anthropic-api, minimax-openai-api, minimax-responses-ref]

| Model | thinking omitted | `adaptive` | `disabled` |
| --- | --- | --- | --- |
| M4 and M4 Highspeed [as-of 2026-12-22] | on | on | HTTP 400 (error code 2013) [mm22-anthropic, mm22-textgen] |
| M3.1 Flash (and the retired preview) | on | on | HTTP 400 (error code 2013) |
| M3 | off on the Anthropic and Responses endpoints; enabled on the OpenAI Chat Completions endpoint | on | off |
| M2.x (including M2.7) | on | on | accepted and ignored; thinking stays on |

On the Responses endpoint M3 thinks only when `effort` is set to a value other than none; effort does not tune its depth.

**Multimodal input** [as-of 2026-12-22] (M4, M4 Highspeed, M3.1 Flash and M3). Images: JPEG, PNG, GIF or WEBP, URL
or base64, up to 10 MB. Video: MP4, AVI, MOV or MKV, up to 50 MB by URL or base64, or up to 512 MB through the Files API and an
`mm_file://` id, and no longer than 30 minutes; frame rate defaults to 2 and accepts 0.2 to 5. The request body may
reach 128 MB, with up to 200 images and 20 videos counted over all messages. A `detail` field (`low`, `default`,
`high`) steers image tokens. A total video-pixel limit applies: scaled frame width × scaled frame height × sampled frames ÷ 2 must not exceed 301,056,000. The sampled frames are `round(duration × fps / 2) × 2`. `detail` or `max_long_side_pixel` sets the scale; the longest side is at most 504 for `low`, 672 for `default` and 1288 for `high`. [mm22-anthropic, mm22-openai, mm22-resp] MiniMax's example for 16:9 video at 2 frames per second is about 19 minutes at `default` and about 5 minutes at `high`. Audio input is unsupported. [mm22-anthropic, mm22-openai] The references read
earlier gave M2.x models text and tool blocks only. [minimax-anthropic-api, minimax-openai-api]

**Caching.** An earlier reading gave automatic prefix caching a minimum of 512 input tokens; the page read [as-of 2026-12-22] states none. It builds the prefix in the order system prompt, tool list, user messages [mm22-cache]; MiniMax advises putting static content first and dynamic content last. The Anthropic
endpoint also supports explicit `cache_control` blocks. Hits show in `cache_read_input_tokens` or
`prompt_tokens_details.cached_tokens`. [minimax-prompt-caching, minimax-explicit-cache]

**Rate limits.** [as-of 2026-12-22] One table cell of 200 requests and 10M tokens a minute spans M4, M4 Highspeed,
their US routes, M3.1 Flash, M3 and `DeepSeek-Flash`; the page does not say whether they share one quota. It no longer
lists the M2.x models. [mm22-limits]

**Plans and prices.** Pay-as-you-go prices are in the cards. Token Plan (Plus US$22, Max US$55, Ultra US$132 a month)
is closed to new purchases; existing subscribers may keep it. Its successor, M Plan, has tiers Go, Explore, Build and
Scale, and each serves M4, M3.1 Flash and DeepSeek V4.1 Flash [as-of 2026-12-22] [mm22-mplan]. Prepaid Credits are
also sold. [minimax-pricing, minimax-token-plan-pricing, minimax-token-plan-notice, minimax-m-plan]

**Self-hosting.** M3 (about 444 GB as MXFP8, about 854 GB as BF16) is documented for SGLang on eight B200 cards as the
reference baseline, labelled experimental as of 2026-08-26 and running on a development image; the Hugging Face card
also names vLLM, Transformers, KTransformers and others. M2.7 is documented for SGLang, vLLM and Transformers, and
MiniMax strongly recommends the engines' own tool-call parsers because M2-series tool calls use an XML-style format.
Recommended sampling: temperature 1.0 and top_p 0.95 (M2.7 adds top_k 40 and a default system prompt naming the model).
[as-of 2026-10-31] For M3.1 Flash weights (quantization-aware trained, with a DSpark speculative-decoding draft head)
MiniMax recommends SGLang, vLLM and TokenSpeed; effort is set in the chat template.
[minimax-m3-local-deploy, minimax-m3-hf-readme, minimax-m27-hf-readme, minimax-m27-tool-guide, minimax-m31-hf]

**Speech endpoints.** Synchronous text to speech is `POST https://api.minimax.io/v1/t2a_v2` (up to 10,000 characters; streaming advised above 3,000), with a WebSocket and a bidirectional WebSocket on `wss://api.minimax.io/ws/v1/t2a_v2` and `/t2a_v2_bidi`, and an asynchronous job for up to 1M characters. `api-uw.minimax.io` is advised for US West. Model ids are `speech-2.8-hd`, `speech-2.8-turbo`, `speech-2.6-hd`, `speech-2.6-turbo`, `speech-02-hd`, `speech-02-turbo`, `speech-01-hd` and `speech-01-turbo`. The rate limit is 60 requests a minute. Voice design costs US$3 and rapid cloning US$1.5 per voice. [mm-t2a-http, mm-ws-guide, mm-limits, mm-paygo]

## Prompting guides

MiniMax publishes no prompting guide for its language models. A page once cited as one (a "prompting best practices" page under
the Token Plan docs) returns 404 now and has no replacement, so nothing from it is used here. The guidance that exists:

- **Agent post for M2 ("Aligning to What?").** M2 depends on interleaved thinking: the context is the model's memory, so
  the full session history, thinking steps included, should be kept; MiniMax says much of the reported underperformance
  came from harnesses that discard it. The post says the team trained against perturbations in every part of a run (the
  tool set, system prompt, user prompt, environment and tool responses), not only new tools, so that results hold across
  scaffolds. [minimax-agent-generalization]
- **Tool use and interleaved thinking guide (M3).** The key rule is to return the model's full response every turn:
  on the Anthropic protocol append the whole `response.content` list (thinking, text and tool-use blocks); on the OpenAI
  protocol append the full assistant message, including `tool_calls`, and the thinking field (`<think>` text in
  `content`, or `reasoning_details` / `reasoning_content` when it is split out; the pages name the field
  differently). The model reflects on tool output before each next action. [minimax-m3-function-call]
- **M3 launch post.** Thinking on for complex reasoning, agent work and long collaboration; off for latency-sensitive
  chat and completion, with the same price; M3 was trained against a simulated user so that it clarifies, accepts
  correction and switches tasks within a session. [minimax-m3-blog]
- **Caching page.** The page advises static or repeated content first and dynamic content last, and watching the cache
  counters in `usage`. [minimax-prompt-caching]
- **Coding-tool setup pages (M Plan).** For M3.1 Flash (the preview before 2026-10-19) in Claude Code or Codex, the pages set the client's
  context window and automatic-compaction threshold to 512K (524,288) for everyday work and keep 1M for tasks that need
  long retention; in a 200-task ProgramBench comparison MiniMax reports similar performance and about 20% lower
  estimated cost at 512K.
  [minimax-m-plan-codex, minimax-m-plan-claude-code]
- **Model Pairing Guide (M4) [as-of 2026-12-22].** Advice for MiniMax Code on M Plan: M4 for design, hard debugging
  and review before a commit (in a new session), a Flash model for lookup and implementation, with a handoff brief
  between them. What it says for M4 is in the [M4 file](MiniMax-M4.md#how-to-instruct-it). [mm22-pairing]
- **Dialogue model page (M2-her).** The page recommends defining the model's role with `system` and the user's with
  `user_system`, giving one to three example exchanges, keeping the full history, and sizing `max_completion_tokens`
  (up to 2,048). [minimax-llms-full]
- **How the advice moved.** M2: keep thinking in history. M2.1: claims support for other tools' instruction files [minimax-m21-news]. M2.7:
  skills (97% adherence over 40 skills of more than 2,000 tokens in MiniMax's own set). M3: a thinking toggle and
  clarifying behaviour. M3.1 Flash (preview and GA): thinking cannot be removed, MiniMax points to a lower effort to save
  tokens and time, and a simple tool call may come back with no thinking at all.
  [minimax-m27-news, minimax-text-generation]

For speech, MiniMax documents its controls in the API reference only: the `emotion` field, interjection tags (2.8 only), pause markers of the form `<#x#>`, inline respelling, `voice_modify` sliders and `language_boost`. It publishes no separate guide on writing text for the speech models. [mm-t2a-http]

## System-card practice

MiniMax publishes no system card, safety report or model card with safety sections for any model in this library.
[as-of 2026-12-22] M4 has no system card either. It has a technical report, and its release post says MiniMax weakened
some cyber abilities in the public version and will offer a separate Cyber edition to compliant security research
institutions. See the [M4 file](MiniMax-M4.md#what-the-system-card-reports). [mm22-blog-m4, mm22-report] A
release brings a blog or news post with benchmark rows and an evaluation-methods list, a short Hugging Face card, and
the licence. The "technical report" link on M3's Hugging Face card is the paper on MiniMax Sparse Attention (arXiv
2606.13392), an architecture paper whose experiments use a 109B-parameter multimodal model and whose abstract has no
safety, refusal or red-team content. [minimax-m3-msa-paper]
What exists on safety and misuse:

- **Licences.** M3's licence is free for non-commercial use; commercial use needs a "Built with MiniMax M3" notice and a
  one-time notice to MiniMax, or prior written authorization above US$20 million yearly revenue. Its appendix prohibits
  use for content banned by law, any military purpose, harming minors, harmful disinformation and discrimination. M2.7's
  licence is non-commercial (personal, non-profit and research use free) with commercial use by prior authorization, and has
  the same prohibited-use appendix. [as-of 2026-10-31] M3.1 Flash's licence follows M3's (free non-commercial use; a
  "Built with MiniMax M3.1-Flash" notice and a notice or authorization for commercial use) and has the same appendix.
  [minimax-m3-license, minimax-m27-license, minimax-m31-license]
- **Not published.** [as-of 2026-12-22] No refusal or over-refusal rates, sycophancy, deception or sandbagging tests,
  prompt-injection results or biology evaluations were found, and no description of a request classifier. For M4,
  MiniMax does publish some cyber and reward-hacking material (see the [M4 file](MiniMax-M4.md#what-the-system-card-reports)).
  [mm22-blog-m4, mm22-report]
  M3 can operate a desktop application, by MiniMax's account, and no agentic-safety evaluation of that is published.
- **Watermarking [as-of 2026-12-22].** Customers can turn on watermarking for text from the official API services. [mm22-transp]
- **Independent signals.** On 2026-10-03, Artificial Analysis's AA-Omniscience hallucination rate (wrong answers given
  in place of declining) was 18.4% for M3 and 35.6% for M2.7. [as-of 2026-10-31] Its page data now give 91.4% for M3 and
  93.7% for M3.1 Flash, so the metric or its version has probably changed and the readings are not comparable. [aa-minimax-m3, aa-minimax-m2-7, aa-m31-flash] [as-of 2026-12-22] Vals AI published an independent safety and
  alignment assessment of M4 on 2026-12-09; its findings are in the [M4 file](MiniMax-M4.md#behaviour-observed-in-practice).
  [mm22-vals]

## Family-wide behaviour

- **Return the thinking.** Every MiniMax model since M2 reasons between tool calls; dropping thinking blocks from the
  history is the failure MiniMax names most. This holds on both protocols. [minimax-agent-generalization,
  minimax-m3-function-call]
- **Thinking budget shares the output limit.** Thinking tokens count toward `max_tokens`; too small a value ends the reply
  with no text. [minimax-anthropic-api]
- **Defaults differ across endpoints and models** (see the thinking table); a request that omits `thinking` behaves
  differently on the Anthropic and OpenAI endpoints for M3. [minimax-anthropic-api, minimax-openai-api]
- **Sampling.** Temperature 1.0 is the recommendation for every model; top_p is 0.95 for M3-class and 0.9 or 0.95 for M2.x
  depending on the page. Penalties are ignored. [as-of 2026-10-31] On MiniMax's API, M3.1 Flash and M3 now ignore
  `temperature` and `top_p` and always use 1 and 0.95. [minimax-openai-api, minimax-m27-hf-readme] [as-of 2026-12-22] So
  do M4 and M4 Highspeed. [mm22-matrix]
- **Context.** M3-class models take 1M tokens; MiniMax's M3 page says the API guarantees at least 512K, and OpenRouter
  lists 1,048,576 for M3; M2.x models take 204,800. [minimax-m3-page, openrouter-models]
- **Instruction following across harnesses (measured on earlier models).** OctoBench, co-authored by MiniMax and a Fudan
  team, tested eight models of January 2026 including MiniMax-M2 and M2.1 in three coding harnesses: per-check compliance
  was 79.75% to 85.64% for all models, but the share of tasks satisfying every check was only 9.66% to 28.11% (M2.1:
  18.15%); skill-file constraints were a persistent bottleneck (M2.1 12.33%, the top-scoring model 58.45%); in conflicts, a system
  prompt beat project documentation and a user query beat project documentation, while system prompt against user query
  varied by model. M3 and M2.7 were not tested. [octobench]
- **Hallucination and verbosity (Artificial Analysis).** On its index run M3 had an AA-Omniscience hallucination rate of
  18.4% (M2.7: 35.6%) and generated about 117M output tokens (M2.7: about 92M). [aa-minimax-m3, aa-minimax-m2-7]

## Open questions

- Whether MiniMax will publish a system card or safety report, or a prompting guide, for M3 or M4 [as-of 2026-12-22].
- [as-of 2026-10-31] The Pro model that the M3.1 Flash launch post says will follow, and whether it becomes the 3.1
  generation of the M class.
- How M3 behaves when thinking is adaptive and the harness hides or drops thinking blocks.
- Whether the three endpoints' different M3 thinking defaults are intended; the docs describe them without explaining.
- Instruction-following results for M2.7, M3, M3.1 Flash and M4 [as-of 2026-12-22] on OctoBench or a similar benchmark.
- A latency figure for Speech 2.8, and how strongly the emotion field and the interjection tags change delivery.

## Sources

Every source below was read on 2026-10-03, except the speech sources with the prefix `mm-` and `aa-tts-board`, which were read on 2026-10-04. Kinds: L is the maker's own page, M an independent measurement, P a paper or
standard, A a practitioner, reseller or press document.

- [minimax-models-intro] https://platform.minimax.io/docs/guides/models-intro (L)
- [minimax-text-generation] https://platform.minimax.io/docs/guides/text-generation (L)
- [minimax-anthropic-api] https://platform.minimax.io/docs/api-reference/text-anthropic-api (L)
- [minimax-openai-api] https://platform.minimax.io/docs/api-reference/text-openai-api (L)
- [minimax-chat-openai-ref] https://platform.minimax.io/docs/api-reference/text-chat-openai (L)
- [minimax-responses-ref] https://platform.minimax.io/docs/api-reference/responses-create (L)
- [minimax-m3-function-call] https://platform.minimax.io/docs/guides/text-m3-function-call (L)
- [minimax-agent-generalization] https://platform.minimax.io/docs/guides/text-m2-agent-generalization (L)
- [minimax-prompt-caching] https://platform.minimax.io/docs/api-reference/text-prompt-caching (L)
- [minimax-explicit-cache] https://platform.minimax.io/docs/api-reference/anthropic-api-compatible-cache (L)
- [minimax-rate-limits] https://platform.minimax.io/docs/guides/rate-limits (L)
- [minimax-pricing] https://platform.minimax.io/docs/guides/pricing-paygo (L)
- [minimax-token-plan-pricing] https://platform.minimax.io/docs/guides/pricing-token-plan (L)
- [minimax-token-plan-notice] https://platform.minimax.io/docs/m-plan/token-plan-notice (L)
- [minimax-m-plan] https://platform.minimax.io/docs/m-plan/intro (L)
- [minimax-m-plan-claude-code] https://platform.minimax.io/docs/m-plan/claude-code (L)
- [minimax-m-plan-codex] https://platform.minimax.io/docs/m-plan/codex (L)
- [minimax-release-notes] https://platform.minimax.io/docs/release-notes/models (L)
- [minimax-m3-local-deploy] https://platform.minimax.io/docs/guides/local-deploy-m3 (L)
- [minimax-m3-blog] https://www.minimax.io/blog/minimax-m3 (L)
- [minimax-m3-page] https://www.minimax.io/models/text/m3 (L)
- [minimax-m27-news] https://www.minimax.io/news/minimax-m27-en (L)
- [minimax-m21-news] https://www.minimax.io/news/minimax-m21 (L)
- [minimax-m3-hf-readme] https://huggingface.co/MiniMaxAI/MiniMax-M3 (L)
- [minimax-m3-license] https://huggingface.co/MiniMaxAI/MiniMax-M3/blob/main/LICENSE (L)
- [minimax-m27-hf-readme] https://huggingface.co/MiniMaxAI/MiniMax-M2.7 (L)
- [minimax-m27-license] https://huggingface.co/MiniMaxAI/MiniMax-M2.7/blob/main/LICENSE (L)
- [minimax-m27-tool-guide] https://github.com/MiniMax-AI/MiniMax-M2.7/blob/main/docs/tool_calling_guide.md (L)
- [minimax-llms-full] https://platform.minimax.io/docs/llms-full.txt (L; the dialogue-model page is inside this file)
- [octobench] https://arxiv.org/abs/2601.10343 (P; co-authored by MiniMax, so not fully independent)
- [minimax-m3-msa-paper] https://arxiv.org/abs/2606.13392 (P)
- [aa-minimax-m3] https://artificialanalysis.ai/models/minimax-m3 (M)
- [aa-minimax-m2-7] https://artificialanalysis.ai/models/minimax-m2-7 (M)
- [openrouter-models] https://openrouter.ai/api/v1/models (A)
- [mm-t2a-http] https://platform.minimax.io/docs/api-reference/speech-t2a-http (L)
- [mm-ws-guide] https://platform.minimax.io/docs/guides/speech-t2a-websocket (L)
- [mm-limits] https://platform.minimax.io/docs/guides/rate-limits (L)
- [mm-paygo] https://platform.minimax.io/docs/guides/pricing-paygo (L)
- [mm-release-notes] https://platform.minimax.io/docs/release-notes/models (L)
- [mm-news-26] https://www.minimax.io/news/minimax-speech-26 (L)
- [mm-news-28] https://www.minimax.io/news/minimax-speech-28 (L)
- [aa-tts-board] https://artificialanalysis.ai/text-to-speech (M)

Read on 2026-10-31:

- [minimax-m31-blog] https://www.minimax.io/blog/minimax-m31f (L; dated 2026-10-19)
- [minimax-m31-hf] https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash (L)
- [minimax-m31-license] https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/blob/main/LICENSE (L)
- [minimax-model-list] https://platform.minimax.io/docs/faq/models (L)
- [minimax-pricing-1031] https://platform.minimax.io/docs/guides/pricing-paygo (L)
- [aa-m31-flash] https://artificialanalysis.ai/models/minimax-m3-1-flash (M)

These pages were also read again on 2026-10-31, for the claims marked [as-of 2026-10-31] only: [minimax-text-generation],
[minimax-anthropic-api], [minimax-openai-api], [minimax-rate-limits], [minimax-m-plan], [minimax-m-plan-codex] and
[minimax-m-plan-claude-code].

Read on 2026-12-22, for the passages marked [as-of 2026-12-22]. Two older source URLs above now answer with other
pages: `guides/text-m3-function-call` redirects to the tool-calling section of `guides/text-generation`, and
`guides/pricing-paygo` redirects to `pricing/overview`.

- [mm22-release] https://platform.minimax.io/docs/release-notes/models.md (L; read 2026-12-22)
- [mm22-blog-m4] https://www.minimax.io/blog/m4 (L; read 2026-12-22)
- [mm22-models] https://platform.minimax.io/docs/guides/models-intro.md (L; read 2026-12-22)
- [mm22-matrix] https://platform.minimax.io/docs/guides/text-models-matrix.md (L; read 2026-12-22)
- [mm22-textgen] https://platform.minimax.io/docs/guides/text-generation.md (L; read 2026-12-22)
- [mm22-anthropic] https://platform.minimax.io/docs/api-reference/text-anthropic-api.md (L; read 2026-12-22)
- [mm22-openai] https://platform.minimax.io/docs/api-reference/text-openai-api.md (L; read 2026-12-22)
- [mm22-chat] https://platform.minimax.io/docs/api-reference/text-chat-openai.md (L; read 2026-12-22)
- [mm22-resp] https://platform.minimax.io/docs/api-reference/responses-create.md (L; read 2026-12-22)
- [mm22-cache] https://platform.minimax.io/docs/api-reference/text-prompt-caching.md (L; read 2026-12-22)
- [mm22-faq] https://platform.minimax.io/docs/faq/models.md (L; read 2026-12-22)
- [mm22-limits] https://platform.minimax.io/docs/guides/rate-limits.md (L; read 2026-12-22)
- [mm22-pricing] https://platform.minimax.io/docs/pricing/overview.md (L; read 2026-12-22)
- [mm22-mplan] https://platform.minimax.io/docs/m-plan/intro.md (L; read 2026-12-22)
- [mm22-pairing] https://platform.minimax.io/docs/m-plan/model-pairing-guide.md (L; read 2026-12-22)
- [mm22-transp] https://platform.minimax.io/docs/guides/transparency.md (L; read 2026-12-22)
- [mm22-report] https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf (L; read 2026-12-22)
- [mm22-vals] https://www.vals.ai/blogs/minimax-m4-safety-and-alignment (M; read 2026-12-22)
