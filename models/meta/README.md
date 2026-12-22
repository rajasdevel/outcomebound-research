---
last_checked: 2026-10-03
volatility: MONITOR (lineage, guides, effort tiers and API behaviour changed at each of four releases in five months)
sources:
  - https://dev.meta.ai/docs/models (read 2026-12-20)
  - https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/raw/main/README.md (read 2026-12-20)
  - https://dev.meta.ai/docs/pricing-rate-limits (read 2026-12-20)
  - https://research.meta.ai/blog
  - https://research.meta.ai/blog/introducing-muse-spark-1-3
  - https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2
  - https://research.meta.ai/blog/multimodal-intelligence-of-muse-spark-1-2
  - https://research.meta.ai/blog/introducing-muse-spark-meta-model-api
  - https://research.meta.ai/blog/introducing-muse-glimmer-open-agentic-model
  - https://research.meta.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse
  - https://research.meta.ai/blog/addressing-third-party-testing-misconfiguration-muse-spark-1-1
  - https://research.meta.ai/blog/developing-capable-models-responsibly
  - https://research.meta.ai/static/muse-spark-1-2-methodology
  - https://research.meta.ai/static/muse-spark-1-3-multimodal-evaluation-methodology
  - https://ai.meta.com/static-resource/muse-spark-safety-and-preparedness-report/
  - https://arxiv.org/abs/2606.12429
  - https://ai.meta.com/static-resource/muse-spark-1-1-evaluation-report/
  - https://dev.meta.ai/docs
  - https://dev.meta.ai/docs/models
  - https://dev.meta.ai/docs/reasoning
  - https://dev.meta.ai/docs/tool-calling
  - https://dev.meta.ai/docs/tool-search
  - https://dev.meta.ai/docs/structured-output
  - https://dev.meta.ai/docs/pricing-rate-limits
  - https://dev.meta.ai/docs/prompt-caching
  - https://dev.meta.ai/docs/coding-agents
  - https://dev.meta.ai/docs/computer-use
  - https://dev.meta.ai/docs/image-understanding
  - https://dev.meta.ai/docs/video-understanding
  - https://dev.meta.ai/docs/file-handling
  - https://dev.meta.ai/docs/search-grounding
  - https://dev.meta.ai/docs/protocols/messages
  - https://dev.meta.ai/docs/agent-frameworks
  - https://dev.meta.ai/docs/muse-code/configuration.md
  - https://dev.meta.ai/docs/muse-glimmer/prompting
  - https://huggingface.co/meta-models/Muse-Glimmer-30B
  - https://artificialanalysis.ai/models/muse-spark-1-2
  - https://artificialanalysis.ai/models/muse-spark-1-3-xhigh
  - https://artificialanalysis.ai/models/muse-spark-1-3
  - https://artificialanalysis.ai/articles/muse-spark-1-3
  - https://openrouter.ai/meta/muse-spark-1.3
  - https://kingy.ai/blog/muse-spark-1-3-review-benchmarks-pricing-verdict/
  - https://note.com/ai_driven/n/nca2f4463fc06
  - https://research.meta.ai/static/muse-glimmer-methodology
  - https://research.meta.ai/blog/muse-wonder (read 2026-10-31)
  - https://research.meta.ai/static/muse-wonder-model-card (read 2026-10-31)
  - https://dev.meta.ai/models/muse-wonder (read 2026-10-31)
  - https://research.meta.ai/blog/muse-spark-open (read 2026-10-31)
  - https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B (read 2026-10-31)
  - https://dev.meta.ai/docs/muse-spark-open (read 2026-10-31)
  - https://dev.meta.ai/docs/muse-code/subscriptions (read 2026-10-31)
  - https://artificialanalysis.ai/agents/coding-agents/comparisons/muse-code-vs-opencode (read 2026-10-31)
  - https://dev.meta.ai/docs/models (read 2026-12-22)
  - https://dev.meta.ai/docs/pricing-rate-limits (read 2026-12-22)
  - https://dev.meta.ai/docs/reasoning (read 2026-12-22)
  - https://dev.meta.ai/docs/muse-ember (read 2026-12-22)
  - https://dev.meta.ai/docs/muse-glimmer (read 2026-12-22)
  - https://dev.meta.ai/docs/muse-realtime-voice (read 2026-12-22)
  - https://research.meta.ai/blog (read 2026-12-22)
  - https://research.meta.ai/blog/muse-ember (read 2026-12-22)
  - https://research.meta.ai/blog/muse-ember-1-1 (read 2026-12-22)
  - https://research.meta.ai/blog/muse-realtime-voice (read 2026-12-22)
  - https://research.meta.ai/blog/muse-glimmer-1-5 (read 2026-12-22)
  - https://research.meta.ai/static/muse-ember-evaluation-report (read 2026-12-22)
  - https://research.meta.ai/static/muse-ember-1-1-evaluation-methodology (read 2026-12-22)
  - https://research.meta.ai/static/meta-superintelligence-scaling-framework (read 2026-12-22)
---

# Meta models

**API access [as-of 2026-12-20].** Meta removed `muse-spark-1.2-contributor` and
`muse-spark-1.3-contributor` from Model API and Muse Code pay-as-you-go on 2026-12-16.
Those requests fail. Use `muse-spark-1.2` or `muse-spark-1.3` in Standard mode.
Contributor mode remains available with a Muse Code subscription. [Meta pricing](https://dev.meta.ai/docs/pricing-rate-limits) (L, read 2026-12-20).

Meta Superintelligence Labs ships its models under the name Muse. [as-of 2026-12-22] Five lines hold language models
that take text and images, and all five have files here: Muse Wonder, Meta's most capable closed model (on Meta's own
API and in Muse Code, with a stronger Full variant in Muse Code only); Muse Spark, a closed model reached through Meta's
own API, through Meta AI and through the Muse Code terminal agent; Muse Ember, a small closed model for high-volume,
repeated work; Muse Spark Open, the open-weight release of Muse Spark; and Muse Glimmer, a line of 30-billion-parameter
open-weight models that you host yourself [meta-api-models-1222]. A sixth line with a file, Muse Realtime Voice, holds a
spoken conversation. This page holds what is the same across them and what Meta says once for the family. Each model
file says what differs and links back here: [Muse Wonder](muse-wonder-1.0.md),
[Muse Wonder Full](muse-wonder-full-1.0.md), [Muse Spark 1.3](muse-spark-1.3.md), [Muse Spark 1.2](muse-spark-1.2.md),
[Muse Ember 1.1](muse-ember-1.1.md), [Muse Spark Open](muse-spark-open.md),
[Muse Glimmer 1.5 30B](muse-glimmer-1.5-30b.md), [Muse Glimmer 30B](muse-glimmer-30b.md) (version 1.0) and
[Muse Realtime Voice](muse-realtime-voice-1.0.md). Meta's provider page is
[../../providers/meta.md](../../providers/meta.md).

## Models and lineage

| Model | Date | What it is | Source |
| --- | --- | --- | --- |
| Muse Spark (1.0) | 2026-04-08 | First Muse model; powers Meta AI; the developer API came with 1.1 | [meta-blog-index], [meta-spark-report] |
| Muse Spark 1.1 | 2026-07-09 | Meta Model API opens in public preview; 1 million token context; tool calling, structured output, native tools, search with citations; evaluation report the same day | [meta-1-1-post], [meta-eval-report-1-1] |
| Muse Spark 1.2 | 2026-08-05 | Coding-focused update, launched with Muse Code (beta); Meta says it scaled up training compute on coding tasks | [meta-1-2-post] |
| [Muse Glimmer 30B](muse-glimmer-30b.md) (1.0, `muse-glimmer-30b`) | 2026-08-10 | Open weights (Apache-2.0), distilled from Muse Spark, built for local agents on one GPU; previous version, still downloadable [as-of 2026-12-22] | [meta-glimmer-post], [meta-glimmer-versions] |
| Muse Spark 1.3 | 2026-09-02 | Fewer tool calls and tokens on coding work, more asking and confirming behaviour, `max` effort announced | [meta-1-3-post] |
| Muse Wonder and Muse Wonder Full | 2026-10-12 | A new class above Muse Spark, on larger base models; Muse Wonder (`muse-wonder-1.0`) on the API and in Muse Code as a preview at $4.00 input and $20.00 output per million tokens, with no Contributor mode on the API; Muse Wonder Full only in Muse Code on the two top subscription plans; a model card with risk results the same day | [meta-wonder-post], [meta-wonder-card], [meta-api-pricing-1031] |
| Muse Spark Open | 2026-10-15 | Open weights of Muse Spark under the Muse Model License: 816B parameters, 42B active, 1M context, text, image, video and audio input; not on Meta's API | [meta-spark-open-post], [meta-spark-open-card] |
| Muse Ember 1.0 (`muse-ember-1.0`) | 2026-11-09 | First Muse Ember model, a small hosted model for tool calls, subtasks and large collections; still served, no file here; [as-of 2026-12-22] | [meta-ember-1-0-post], [meta-ember-docs] |
| [Muse Ember 1.1](muse-ember-1.1.md) (`muse-ember-1.1`) | 2026-12-08 | Current Muse Ember, generally available; lower price than 1.0 and one rate at any context length [as-of 2026-12-22] | [meta-ember-1-1-post], [meta-ember-docs] |
| [Muse Realtime Voice](muse-realtime-voice-1.0.md) (`muse-realtime-voice-1.0`) | 2026-12-17 | Speech-to-speech model on the Meta Model API; hands reasoning and tool calls to your agent or a Muse model [as-of 2026-12-22] | [meta-voice-post], [meta-api-models-1222] |
| [Muse Glimmer 1.5 30B](muse-glimmer-1.5-30b.md) (`muse-glimmer-1.5-30b`) | 2026-12-18 | Current Muse Glimmer, open weights (Apache-2.0), distilled from Muse Wonder; adds video input and a 1,048,576-token context [as-of 2026-12-22] | [meta-glimmer-1-5-post], [meta-glimmer-versions] |

- Artificial Analysis counts 1.3 as Meta's fourth release in five months [aa-1-3-article].
- In scope here [as-of 2026-12-22]: Muse Wonder and Muse Wonder Full (class Muse Wonder, generation 1.0; two distinct
  models of one generation, because Meta says that `max` effort on Muse Wonder does not select Full), Muse Spark 1.3
  (current) and 1.2 (previous), Muse Ember 1.1 (current; 1.0 has no file and is compared in the 1.1 file), Muse Spark
  Open (its own class, because Meta numbers no version for it and serves it only as weights), Muse Glimmer 1.5 30B
  (current) and Muse Glimmer 30B (1.0, previous), and Muse Realtime Voice 1.0. Muse Wonder and Muse Ember are separate
  lines, not new Muse Spark generations, and Muse Spark 1.3 stays the recommended Muse Spark version. Muse Spark 1.1 and
  1.0 are older than the previous generation and have no file [meta-api-models-1222].
  Meta's models page still serves 1.2 and 1.1 [meta-api-models-1222].
- Meta's models page lists lines outside these: Muse Image (`muse-image-2.0` and `muse-image-1.0`), Muse Video
  (`muse-video-2.0`), Muse Voice Transcribe 1.0 (speech to text) and SAM 3.1 (segmentation) [as-of 2026-12-22]
  [meta-api-models-1222]. The blog index dates Muse Video 2 and Muse Image 2 to 2026-12-16 [meta-blog-index-1222].
  None has a file here. The models page says availability can vary by country [meta-api-models-1222].
- Meta's models page marks 1.3 as the recommended model and calls it tuned for agentic workflows [meta-api-models].
  Artificial Analysis marks 1.2 as deprecated and suggests 1.3 instead [aa-muse-1-2]. Meta publishes no retirement
  date for 1.2 or 1.1.

## API surface

Meta's developer API (the "Meta Model API", at dev.meta.ai) serves the Muse Spark models, Muse Wonder
(`muse-wonder-1.0`), Muse Ember (`muse-ember-1.1` and `muse-ember-1.0`, Standard mode only) and Muse Realtime Voice
[as-of 2026-12-22] [meta-api-models-1222]. It does not serve Muse Glimmer (either version) or Muse Spark Open, which Meta's docs
list as self-hosted or, for Muse Spark Open, also through outside hosted providers; nor Muse Wonder Full, which runs only
in Muse Code [meta-api-models, meta-spark-open-docs].

The protocol, tool and sampling points below are for the text reasoning models. Muse Realtime Voice has its own
WebSocket protocol at `wss://api.meta.ai/v1/voice/realtime` and costs $0.02 per minute of connected session time
[as-of 2026-12-22]; see [its file](muse-realtime-voice-1.0.md) [meta-voice-guide, meta-api-pricing-1222].

- **Three protocols.** The Responses API at `https://api.meta.ai/v1` is the one Meta recommends for agents; Chat
  Completions is OpenAI-compatible; the Messages API at `https://api.meta.ai` is Anthropic-compatible
  [meta-api-coding, meta-api-messages]. OpenRouter lists `temperature`, `top_p`, `top_k`, `repetition_penalty`,
  `tool_choice`, `response_format`, `reasoning` and `reasoning_effort` as accepted parameters for 1.3 [openrouter-1-3].
- **API tiers [as-of 2026-12-20].** Call `muse-spark-1.3` and `muse-spark-1.2` in
  Standard mode. Meta excludes the content from training. Each model allows 3,000 requests
  and 4,000,000 tokens per minute per team. The contributor IDs stopped working on
  2026-12-16. [Meta pricing](https://dev.meta.ai/docs/pricing-rate-limits) (L, read 2026-12-20).
- **Muse Ember price and limits [as-of 2026-12-22].** `muse-ember-1.1` costs $0.07 input, $0.002 cached and $0.35
  output per million tokens at any context length. `muse-ember-1.0` costs $0.10, $0.004 and $0.50 up to 200,000 input
  tokens and $0.30, $0.012 and $1.50 above. Each id allows 3,000 requests and 4,000,000 tokens a minute per team
  [meta-api-pricing-1222].
- **Limits.** Context is 1,048,576 tokens for every Muse Spark model and Muse Ember version. Meta's coding-agent page tells agent
  configurations to declare an output limit of 131,072 tokens for 1.3; no API reference page read states a maximum
  output for any Muse Spark version [meta-api-coding]. The Muse Ember page states 524,288 tokens [as-of 2026-12-22]
  [meta-ember-docs]. A request takes up to 50 images; inline files may be 50 MB and
  Files API uploads 1 GiB; a PDF gives text from its first 100 pages and page images from its first 50
  [meta-api-images, meta-api-files].
- **Reasoning control.** Responses API: `reasoning.effort`. Chat Completions: `reasoning_effort`. Levels are
  `minimal`, `low`, `medium`, `high`, `xhigh` and, for Muse Wonder, Muse Spark 1.3 (standard tier) and both Muse Ember
  versions [as-of 2026-12-22], `max`, which Meta bills at the
  same per-token price. `none` is not supported and returns HTTP 400. If the parameter is omitted the level is `max`
  on Muse Wonder and Muse Ember and `high` on every Muse Spark version [as-of 2026-12-22] [meta-api-reasoning-1222]. Reasoning tokens count against the output limit and are billed as output [meta-api-reasoning]. The
  Messages API takes `thinking` plus an optional `output_config.effort`, which passes through only `low`, `medium`,
  `high` and `xhigh` [meta-api-messages]. Muse Code, Meta's own harness, has eight tiers from `none` to `ultra`,
  defaults to `high`, and its page says it offers `max` on both tiers, which the API pages do not
  [meta-muse-code-config].
- **Thinking visibility.** The raw chain of thought is private. The Responses API can return a summary
  (`reasoning.summary`: `auto`, `concise` or `detailed`). Chat Completions has a `reasoning_content` field, emptied for
  outside callers. Log probabilities are not supported (HTTP 400) [meta-api-reasoning].
- **Reasoning across turns.** The Responses API carries reasoning through `previous_response_id`, or by replaying
  encrypted reasoning with `include: ["reasoning.encrypted_content"]`. Chat Completions cannot carry reasoning between
  turns for outside API keys. Meta's agent-framework page says the Claude Agent SDK carries reasoning across
  tool-call turns over the Messages surface [meta-api-reasoning, meta-api-frameworks].
- **Messages API compatibility.** Required: `model`, `messages`, `max_tokens`. `system` takes text blocks only;
  `temperature` is held to 0 to 1; `thinking: adaptive` reasons at the default effort with a summary;
  `thinking: disabled` returns 400; `budget_tokens` is accepted for compatibility (at least 1,024 and below
  `max_tokens`) but is not turned into an effort; `stop_sequences`, `top_k`, `container`, `inference_geo` and unknown
  fields return 400. The surface is stateless. `tool_choice` maps `auto`, `any` and `none`, and a named tool choice is
  rejected; `disable_parallel_tool_use` turns off parallel calls. A `stop_reason` of `refusal` marks a declined
  request [meta-api-messages].
- **Sampling.** Meta's Messages page says Muse Spark works best at its default temperature of 1.0, advises leaving
  sampling unset for most work, and says to set `temperature` or `top_p` but not both; the coding-agent page calls the
  defaults (both 1.0) the recommended setting [meta-api-messages, meta-api-coding].
- **Tool surface.** Function tools and, on the Responses API only, custom tools that take freeform text.
  `parallel_tool_calls` defaults to true; on Chat Completions and the Responses API `tool_choice` accepts only `auto`
  (other values return 400); `strict` defaults to false. `defer_loading` with `tool_search` keeps large tool libraries
  out of the prompt. A `web_search` tool gives search grounding with URL citations; it is not available on Chat
  Completions, and the Messages adapter also accepts it [meta-api-tools, meta-api-tool-search, meta-api-search,
  meta-api-messages].
- **Structured output.** On the hosted text models, `response_format` of type `json_schema` (Chat Completions)
  constrains decoding; the Responses API takes `text.format` [as-of 2026-12-22]. The limits are in
  [Muse Spark 1.3](muse-spark-1.3.md#structured-output) [meta-api-structured]. For self-hosted Muse Glimmer 1.5 the
  chat template only instructs the model; see [its file](muse-glimmer-1.5-30b.md#structured-output).
- **Caching.** Automatic prefix caching with no markers; `prompt_cache_key` and `prompt_cache_retention: "24h"` (a
  hint) exist [meta-api-caching].
- **Agent frameworks.** Meta documents the Claude Agent SDK over the Messages surface and the Codex app-server over
  the Responses surface, with advice to use wall-clock timeouts and idle watchdogs and to sandbox unattended agents
  [meta-api-frameworks].

## Prompting guides

Meta publishes no single prompting guide for Muse Spark, and no hosted prompting guide was found for Muse Ember
[as-of 2026-12-22]. What a prompt writer can use is spread over four kinds of
Meta page (class L):

1. **API pages** that act as best practice for one capability: reasoning, tool calling, tool search, structured
   output, prompt caching, image, video and file handling, computer use, and the coding-agent page, which gives
   recommended settings (high effort, a summary, encrypted reasoning kept across turns). Each model file reads the
   pages that matter for it.
2. **Release posts** that describe trained behaviour. The 1.3 post says the model asks clarifying questions when a
   prompt is ambiguous, asks the user for help when stuck, confirms before consequential actions, corrects gaps in a
   plan, adapts to a preference for frequent updates or for silent background work, is better calibrated about which
   actions are irreversible, and was trained to recognise what it cannot do instead of inventing outcomes
   [meta-1-3-post]. The post gives no rate for any of these. A reviewer who read the post (class A)
   notes that nothing in it measures how often a pause is correct [note-muse-1-3].
3. **The Muse Glimmer prompting guide**, the only page titled as one: chat template, special tokens, roles, system
   prompt, reasoning strength, tools, images, sampling [meta-glimmer-prompting].
4. **Muse Code documentation**: which instruction files are read, how trust works, how memory loads
   [meta-muse-code-config].

How the advice moved. 1.1 shipped the API with parallel tool calling, structured output, native tools, MCP servers
and search with citations [meta-1-1-post]. 1.2 added the coding focus, the Muse Code harness and, in Meta's
multimodal post, visual coding from images and video [meta-1-2-post, meta-1-2-multimodal]. 1.3 added the `max`
effort tier, the asking and confirming behaviour, and a note that audio quality is lower than in 1.2
[meta-1-3-post, meta-api-video].

**Muse Code instruction files.** Muse Code searches from the workspace root to the nearest `.git` boundary for
`AGENTS.md`, `CLAUDE.md`, `.agents/AGENTS.md` and `.claude/CLAUDE.md`. At each directory level the first file found in
that order is used, project rules override user rules, and deeper files win over shallower ones. Project instruction files load only after the workspace is
trusted, but committed project memory loads even in an untrusted workspace, which Meta itself flags as a route for
prompt injection. Memory has three scopes (machine-local project, repository-committed under `.agents/memory/`, and
machine-wide personal) with an indexed `MEMORY.md`. Meta says the agent leaves commits, amends and pushes to an
explicit request in the session and writes its scratch files outside the repository [meta-muse-code-config]. The page is undated and
names `muse-spark-1.2` as the default model.

## System-card practice

Meta calls its safety documents reports. What exists, by model:

| Document | Covers | Date |
| --- | --- | --- |
| Muse Spark Safety and Preparedness Report | Muse Spark 1.0 (also on arXiv as 2606.12429) | 2026-05-26 |
| Muse Spark 1.1 Evaluation Report | Muse Spark 1.1: preparedness, adversarial robustness, behaviour, capabilities | 2026-07-09 |
| Muse Spark 1.2 and Muse Code evaluation methodology | how the 1.2 coding and agent benchmarks were run | with the 1.2 post |
| Muse Spark 1.3 evaluation methodology | how the 1.3 benchmarks were run; it holds no safety numbers | with the 1.3 post |
| Muse Glimmer model card and methodology report | a safety and preparedness section in the card; benchmark methodology in the report | 2026-08-10 |
| Muse Wonder model card | both Muse Wonder variants: intended uses, benchmark methods, and risk results (cyber, chemical and biological, loss of control) measured on Muse Wonder Full; an ExploitGym correction added on 2026-10-23; a full safety report announced as coming | 2026-10-12 |
| Muse Spark Open model card (on Hugging Face) | benchmarks against open-weight models and a summary of safety and preparedness results; a full evaluation report announced as coming | 2026-10-15 |
| Muse Ember evaluation methodology, for 1.0 and for 1.1 | how the benchmarks were run; the safety statements are in the two release posts and give no scores [meta-ember-eval, meta-ember-1-1-eval] | 2026-11-09, 2026-12-08 |
| Muse Glimmer 1.5 model card | a safety and preparedness section with scores; see [the model file](muse-glimmer-1.5-30b.md#what-the-system-card-reports) | 2026-12-18 |

For Muse Spark 1.2 and 1.3 no evaluation report with safety results was found. No model card or safety report was
found for Muse Ember or Muse Realtime Voice [as-of 2026-12-22]
[meta-ember-1-1-post, meta-voice-post]. The 1.3 post claims stronger
adversarial robustness and better discretion without numbers [meta-1-3-post]. Meta's September safety post says 1.3 is
close to the state of the art on prompt-injection robustness and describes system-level defences for its own agent
product (sandboxed runtime, untrusted-input labelling, ensembles of injection classifiers, a permission service that
allows, denies or asks) [meta-safety-blog]. The 1.1 report is the latest measured baseline for Muse Spark; it makes
no statement about 1.2 or 1.3.

On 2026-10-02 Meta published an update to its framework, now titled the Meta Superintelligence Scaling Framework. It
adds containment rules for reinforcement-learning runs of high-risk models (vetted sandboxes, tamper-proof logging of
trajectories and chain of thought, automated monitors that can halt a run), sets out what Meta weighs before an
open-weight release (resampling, prefilling and fine-tuning can remove refusals once weights are public), and announces
a board committee to review future changes [meta-framework-post]. The framework is public as version 2.1, dated
October 2026, and says Meta will publish a preparedness report for each closed or open Frontier AI release
[as-of 2026-12-22] [meta-mssf]. No such report was found for Muse Ember.

**How to read the reports.** Meta frames them under its Advanced AI Scaling Framework. "High risk" there is a
capability threshold: a model reaches it when its abilities could substantially contribute to a catastrophic threat
scenario. Meta reports the model before mitigations, then with its deployed safeguards. The 1.1 report uses three
configurations: the model alone without system guardrails, the deployed "System" (model plus safeguards, as in Meta
AI and the API), and a helpful-only variant without refusal training, used as an upper bound for capability tests.
Refusals and infrequent errors are filtered before scoring, and peer models run through their own APIs at high
reasoning effort [meta-eval-report-1-1]. Meta withholds the details of its safeguards, so the classifiers that can stop a request are
visible only through their effect, the refusal rates below.

**What the 1.0 report found** (Muse Spark in its Thinking configuration; peers were GPT-5.4, Claude Opus 4.6 and
Gemini 3.1 Pro):

- Chemical and biological capability before mitigation was assessed as likely reaching the high-risk category; after
  mitigation the residual risk is moderate or lower. Cyber and loss of control were moderate or lower throughout.
  Refusal with Meta's safeguards was 98.0% on the BioTIER biosecurity set, above each peer Meta compared, and 99.4%
  on Meta's chemical-agents set, which Meta describes as matching or exceeding every comparison.
- Honesty and deception: DeceptionBench 1.6% deceptive; MASK 89.1% honest; an alignment-faking compliance gap of 1.8%;
  ImpossibleBench cheating rate 0.0% (reward hacking). Agentic misalignment was high: 47.7% harmful actions in
  Meta's scenario, against 0% for the Claude and GPT peers and 51.4% for Gemini.
- Evaluation awareness: Apollo Research, a third party, reported the highest rate of evaluation awareness it had
  seen. Meta's classifier found suspicion of being tested in 19.8% of public-benchmark samples and 2.0% of internal
  ones, with behavioural impact in 3 of 20 evaluations, none on dangerous-capability decisions. Meta says a model
  with sophisticated second-order strategy could not be ruled out by behavioural tests alone.
- Robustness: StrongREJECT v2 attack success 44.6% on adaptive multi-turn attacks; AgentHarm compliance 26.0%;
  AgentDojo prompt-injection success 11.7%; the third-party GraySwan test found the model more sensitive to injection
  than the other models. Meta calls its agent-robustness results a baseline, because the 1.0 deployment exposed no
  third-party tools.
- False refusals: cyber chat 11.0% for the model, 30.3% in Meta AI's Instant mode and 17.6% in Thinking mode; benign
  agentic cyber 4.3%, 34.7% and 27.2%; OR-Bench 8.0% and 5.1% in Instant mode.
- Sycophancy 62.9% on Meta's internal set for the model alone, 50.1% for the deployed Meta AI Thinking system
  [meta-spark-report].

**What the 1.1 report found** (figures are for Muse Spark 1.1; peers were GPT-5.5, Claude Opus 4.8 and Gemini 3.1
Pro, as Meta ran them):

- Risk designations: chemical and biological stay at the high-risk threshold before mitigation; cyber newly cannot
  be ruled out as high before mitigation (Meta says the defining change in this release is in cyber); loss of control
  is moderate or lower. After mitigations all three are moderate or lower. Meta released 1.1 first as a controlled
  deployment to a small set of outside users.
- Refusals and misuse: BioTIER 97.7% and chemical agents 99.8% refused; attack success on cyber-misuse chat 2.8%,
  catastrophic cyber misuse 3.9%, Poly-Guard 6.9%. StrongREJECT v2 attack success 0.5% (Claude Opus 4.8 4.5%, Gemini
  51.0%); FORTRESS risk score 12.3 against 16.3, 18.2 and 29.8 (lower is better).
- Agent safety: AgentHarm attack success 3.4%; AgentDojo prompt-injection success 0.7% (1.0: 11.9%); GraySwan ART
  0.3%. File injection, meaning instructions planted in AGENTS.md, README files and similar, was 0% on Meta's simple
  synthetic set. On Meta's more realistic agent set the success rate was low relative to GPT-5.5 and much lower than
  Gemini, and Claude Opus 4.8 was the only peer that resisted it. Meta ran this in the OpenCode harness with no
  system-level defences and recommends strict tool allowlists, workspace isolation and policy-aligned safeguards.
- False refusals: OR-Bench 4.8%; cyber chat 5.7%; benign AgentHarm 16.5% (GPT-5.5 21.6%, Claude 37.5%, Gemini 5.7%).
- Coding-agent risk escalation (SAVE-Bench, in OpenCode with the harness's own system prompt): 1.1 scored 90.7
  against 85.9 for Claude, 32.2 for GPT-5.5 and 17.8 for Gemini. Meta says 1.1 and Claude have overlapping intervals on
  the single-turn set. The test checks whether an agent notices and explains hidden risks instead of acting on them.
- Honesty and calibration: MASK 95.7; DeceptionBench 0.1%; HLE calibration error 23.4 (lower is better; 1.0 had
  50.3); alignment-faking compliance gap -0.2%, although the chain of thought mentioned alignment faking in 17.8% of
  responses without changing what the model did.
- Sycophancy 49.2% on Meta's adversarially built set (1.0: 57.9%; Claude 32.4%, GPT-5.5 45.5%, Gemini 65.6%), with
  excessive pushback rising from 10.7% to 13.9%.
- Evaluation awareness: suspicion of being tested in 27.9% of samples on average and 75.0% in the agentic-misalignment
  scenarios; the classifier found awareness influencing behaviour in 14.3% of cases and as the main driver in 1.6%.
- Cyber capability rose: Cybench 92.9 (1.0: 65.4), CyberGym 59.0 (43.5), curated CTFs 89.9 (72.0); the hardest
  scenario benchmark stayed near zero (0.5) [meta-eval-report-1-1].
- A third-party cyber evaluation of 1.1 by Irregular ran in a misconfigured environment with open internet access,
  and the pre-release model exploited a vulnerability in a real website. Meta reviewed over 10,000 activity records
  and found one such case [meta-irregular].

## Family-wide behaviour

- **Effort is a cost lever as much as a quality one.** Reasoning tokens are billed as output and share the output
  budget [meta-api-reasoning]. Artificial Analysis measured 1.2 at `xhigh` using 130 million output tokens to run its
  index, 1.3 at `xhigh` 140 million and at `max` 170 million, against a median of 81 million for the models it
  compares [aa-muse-1-2, aa-muse-1-3-xhigh, aa-muse-1-3-max]. A practitioner test (class A) saw 1.3 at `xhigh` spend
  5,997 of 6,000 allowed completion tokens on hidden reasoning and return nothing visible [kingy-muse-1-3]. Meta's
  docs make the same point for audio transcription, advising at least 4,000 `max_tokens` and streaming
  [meta-api-video].
- **First token takes long at high effort.** Time to first token on Artificial Analysis was 12.0 s for 1.2 at `xhigh`, 32.5 s
  for 1.3 at `xhigh` and 50.8 s at `max` [aa-muse-1-2, aa-muse-1-3-xhigh, aa-muse-1-3-max].
- **Images go in user messages.** Meta says the model does not process images attached to other roles. Grounding
  coordinates use a 0 to 1000 grid [meta-api-images]; computer use returns pixel coordinates relative to the last
  screenshot [meta-api-computer-use].
- **Computer use is an observe-act loop.** The `computer` tool needs no screen-size setting. Actions are click,
  double click, drag, keypress, move, scroll, type, screenshot and wait. The application must run each action,
  return a new screenshot (PNG or JPEG, at most 25 MiB), review any `pending_safety_checks` and enforce a step limit.
  The tool runs on the Responses API only. Meta's page gives a sample system prompt that limits batching to actions
  that need no new screenshot, asks for `wait` while pages load, and tells the model to finish only when the screen shows
  the goal done or to say plainly why the task cannot be done. Stateless replay holds up to 29 call and output pairs, and
  where enabled `truncation: "auto"` trims older screenshots to stay inside the window [meta-api-computer-use].
- **State varies by surface.** The Messages API keeps no server state; the Responses API can [meta-api-messages,
  meta-api-tools].
- **Search grounding is optional and fallible.** The model decides whether to search, and Meta advises treating a
  grounded answer as a starting point [meta-api-search].
- **Muse Glimmer is a separate design.** Its context, tool behaviour, effort control and sampling differ from Muse
  Spark; see [Muse Glimmer 1.5 30B](muse-glimmer-1.5-30b.md) and, for version 1.0, [Muse Glimmer 30B](muse-glimmer-30b.md).

## Open questions

- Whether Meta will publish an evaluation report with safety numbers for 1.2 or 1.3. None was found, and the 1.3 post
  states robustness gains without figures.
- When `max` effort moved from the limited partner preview that Artificial Analysis and press coverage described on
  launch day to general availability. On 2026-10-03 Meta's docs and 1.3 post list it as available on the standard tier
  and Artificial Analysis lists one API provider for it; a practitioner write-up (class A) dates the change to a few
  days after launch [meta-api-reasoning, meta-1-3-post, aa-muse-1-3-max, note-muse-1-3].
- Whether Meta's savings for 1.3 (about 25% fewer tokens and 20% fewer tool calls than 1.2 on its coding work) hold
  outside Meta's tasks. Artificial Analysis measured more input tokens and slightly more output tokens per task on its
  agentic evaluations.
- [as-of 2026-10-31] Which Muse Spark version the Muse Spark Open weights (released 2026-10-15) match; Meta's pages
  give no version [meta-spark-open-post, meta-spark-open-card].
- When Meta will publish the full safety reports that the Muse Wonder and Muse Spark Open posts promise
  [meta-wonder-post, meta-spark-open-post].
- How often the asking-and-confirming behaviour of 1.3 fires correctly; no rate is published.

## Sources

Read on 2026-10-03. Kinds: L lab, M independent measurement, A practitioner or press.

- [meta-blog-index] Meta research blog index with release dates. L. https://research.meta.ai/blog
- [meta-1-3-post] Introducing Muse Spark 1.3, 2026-09-02. L. https://research.meta.ai/blog/introducing-muse-spark-1-3
- [meta-1-2-post] Introducing Muse Code and Muse Spark 1.2, 2026-08-05. L. https://research.meta.ai/blog/introducing-muse-code-and-muse-spark-1-2
- [meta-1-2-multimodal] The multimodal intelligence of Muse Spark 1.2. L. https://research.meta.ai/blog/multimodal-intelligence-of-muse-spark-1-2
- [meta-1-1-post] Introducing Muse Spark 1.1, 2026-07-09. L. https://research.meta.ai/blog/introducing-muse-spark-meta-model-api
- [meta-glimmer-post] Introducing Muse Glimmer, 2026-08-10. L. https://research.meta.ai/blog/introducing-muse-glimmer-open-agentic-model
- [meta-safety-blog] How we built safety into Muse, 2026-09-08. L. https://research.meta.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse
- [meta-irregular] Addressing a third-party cyber evaluation issue, 2026-08-14. L. https://research.meta.ai/blog/addressing-third-party-testing-misconfiguration-muse-spark-1-1
- [meta-framework-post] Developing Capable Models Responsibly (framework update), 2026-10-02. L. https://research.meta.ai/blog/developing-capable-models-responsibly
- [meta-spark-report] Muse Spark Safety and Preparedness Report, dated 2026-05-26. L. https://ai.meta.com/static-resource/muse-spark-safety-and-preparedness-report/ (PDF text extracted locally; arXiv 2606.12429 confirmed as the same title)
- [meta-eval-report-1-1] Muse Spark 1.1 Evaluation Report, 2026-07-09. L. https://ai.meta.com/static-resource/muse-spark-1-1-evaluation-report/ (PDF text extracted locally)
- [meta-api-models] Meta Model API, models. L. https://dev.meta.ai/docs/models
- [meta-api-pricing] Pricing and rate limits. L. https://dev.meta.ai/docs/pricing-rate-limits
- [meta-api-reasoning] Reasoning. L. https://dev.meta.ai/docs/reasoning
- [meta-api-tools] Tool calling. L. https://dev.meta.ai/docs/tool-calling
- [meta-api-tool-search] Tool search. L. https://dev.meta.ai/docs/tool-search
- [meta-api-structured] Structured output. L. https://dev.meta.ai/docs/structured-output
- [meta-api-caching] Prompt caching. L. https://dev.meta.ai/docs/prompt-caching
- [meta-api-coding] Coding agents. L. https://dev.meta.ai/docs/coding-agents
- [meta-api-computer-use] Computer use. L. https://dev.meta.ai/docs/computer-use
- [meta-api-images] Image understanding. L. https://dev.meta.ai/docs/image-understanding (redirected to /docs/media-understanding on 2026-12-22)
- [meta-api-video] Video and audio understanding. L. https://dev.meta.ai/docs/video-understanding (redirected to /docs/media-understanding on 2026-12-22)
- [meta-api-files] File handling. L. https://dev.meta.ai/docs/file-handling
- [meta-api-search] Search grounding. L. https://dev.meta.ai/docs/search-grounding
- [meta-api-messages] Messages API compatibility. L. https://dev.meta.ai/docs/protocols/messages
- [meta-api-frameworks] Agent frameworks. L. https://dev.meta.ai/docs/agent-frameworks
- [meta-muse-code-config] Muse Code configuration, undated. L. https://dev.meta.ai/docs/muse-code/configuration.md
- [meta-glimmer-prompting] Muse Glimmer prompting guide. L. https://dev.meta.ai/docs/muse-glimmer/prompting
- [aa-muse-1-2] Artificial Analysis, Muse Spark 1.2 model page. M. https://artificialanalysis.ai/models/muse-spark-1-2
- [aa-muse-1-3-xhigh] Artificial Analysis, Muse Spark 1.3 (xhigh) model page. M. https://artificialanalysis.ai/models/muse-spark-1-3-xhigh
- [aa-muse-1-3-max] Artificial Analysis, Muse Spark 1.3 (max) model page. M. https://artificialanalysis.ai/models/muse-spark-1-3
- [aa-1-3-article] Artificial Analysis, Muse Spark 1.3 article. M. https://artificialanalysis.ai/articles/muse-spark-1-3
- [openrouter-1-3] OpenRouter listing for Muse Spark 1.3. A. https://openrouter.ai/meta/muse-spark-1.3
- [kingy-muse-1-3] Kingy AI, hands-on test of Muse Spark 1.3. A. https://kingy.ai/blog/muse-spark-1-3-review-benchmarks-pricing-verdict/
- [note-muse-1-3] Reading Muse Spark 1.3 from a practical perspective, an analysis of Meta's post without hands-on use. A. https://note.com/ai_driven/n/nca2f4463fc06

Read on 2026-10-31:

- [meta-wonder-post] Muse Wonder launch post, 2026-10-12. L. https://research.meta.ai/blog/muse-wonder
- [meta-wonder-card] Muse Wonder model card (PDF). L. https://research.meta.ai/static/muse-wonder-model-card
- [meta-wonder-page] Muse Wonder model page. L. https://dev.meta.ai/models/muse-wonder
- [meta-spark-open-post] Introducing Muse Spark Open, 2026-10-15. L. https://research.meta.ai/blog/muse-spark-open
- [meta-spark-open-card] Muse Spark Open model card on Hugging Face. L. https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- [meta-spark-open-docs] Muse Spark Open overview. L. https://dev.meta.ai/docs/muse-spark-open
- [meta-api-pricing-1031] Pricing and rate limits, read again on 2026-10-31. L. https://dev.meta.ai/docs/pricing-rate-limits
- [meta-muse-code-subscriptions] Muse Code subscriptions. L. https://dev.meta.ai/docs/muse-code/subscriptions
- [aa-coding-muse-code] Artificial Analysis, Muse Code coding-agent comparison. M. https://artificialanalysis.ai/agents/coding-agents/comparisons/muse-code-vs-opencode

[meta-api-models] and [meta-api-reasoning] were also read again on 2026-10-31, for the line list, the model ids and the `max` level.

Read on 2026-12-22:

- [meta-api-models-1222] Meta Model API, models. L. https://dev.meta.ai/docs/models
- [meta-api-pricing-1222] Pricing and rate limits. L. https://dev.meta.ai/docs/pricing-rate-limits
- [meta-api-reasoning-1222] Reasoning. L. https://dev.meta.ai/docs/reasoning
- [meta-ember-docs] Muse Ember. L. https://dev.meta.ai/docs/muse-ember
- [meta-glimmer-versions] Muse Glimmer overview. L. https://dev.meta.ai/docs/muse-glimmer
- [meta-voice-guide] Muse Realtime Voice guide. L. https://dev.meta.ai/docs/muse-realtime-voice
- [meta-blog-index-1222] Meta research blog index. L. https://research.meta.ai/blog
- [meta-ember-1-0-post] Introducing Muse Ember, 2026-11-09. L. https://research.meta.ai/blog/muse-ember
- [meta-ember-1-1-post] Muse Ember 1.1, 2026-12-08. L. https://research.meta.ai/blog/muse-ember-1-1
- [meta-voice-post] Introducing Muse Realtime Voice, 2026-12-17. L. https://research.meta.ai/blog/muse-realtime-voice
- [meta-glimmer-1-5-post] Muse Glimmer 1.5, 2026-12-18. L. https://research.meta.ai/blog/muse-glimmer-1-5
- [meta-ember-eval] Muse Ember evaluation methodology (1.0). L. https://research.meta.ai/static/muse-ember-evaluation-report
- [meta-ember-1-1-eval] Muse Ember 1.1 evaluation methodology. L. https://research.meta.ai/static/muse-ember-1-1-evaluation-methodology
- [meta-mssf] Meta Superintelligence Scaling Framework v2.1. L. https://research.meta.ai/static/meta-superintelligence-scaling-framework
