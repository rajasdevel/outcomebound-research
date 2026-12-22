---
last_checked: 2026-10-03
volatility: VOLATILE (a model's prices, limits, defaults and guidance change at each release)
sources:
  - https://aistudio.google.com/docs/deprecations#gemini-4-models (read 2026-12-22)
  - https://docs.cloud.google.com/gemini/platform/models/gemini/4-argon (read 2026-12-22)
  - https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon (read 2026-10-31)
  - https://aistudio.google.com/docs/whats-new-gemini-4-carbon#migrate-from-gemini-4-argon (read 2026-12-20)
  - https://aistudio.google.com/docs/pricing#gemini-4-argon (read 2026-12-01)
  - https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/
  - https://deepmind.google/models/gemini/
  - https://deepmind.google/fairwind-program/
  - https://ai.google.dev/gemini-api/docs/models
  - https://ai.google.dev/gemini-api/docs/changelog
  - https://artificialanalysis.ai/articles/gemini-4-argon-google-top-three-labs
  - https://storage.googleapis.com/deepmind-media/gemini/gemini_4_argon_model_evaluation.pdf
  - https://artificialanalysis.ai/models/gemini-4-argon
  - https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v4-3
  - https://web.archive.org/web/20260802003901/https://ai.google.dev/gemini-api/docs/latest-model
  - https://techcrunch.com/2026/09/30/google-releases-gemini-4-argon-called-its-most-powerful-model-yet/
  - https://ai.google.dev/gemini-api/docs/pricing
  - https://ai.google.dev/gemini-api/docs/models/gemini-4-argon (read 2026-10-31)
  - https://ai.google.dev/gemini-api/docs/latest-model (read 2026-10-31)
  - https://ai.google.dev/gemini-api/docs/pricing (read 2026-10-31)
  - https://ai.google.dev/gemini-api/docs/changelog (read 2026-10-31)
  - https://deepmind.google/models/model-cards/gemini-4-argon/ (read 2026-10-31)
  - https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes (read 2026-10-31)
  - https://ai.google.dev/gemini-api/docs/computer-use (read 2026-10-31)
  - https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/ (read 2026-10-31)
  - https://blog.google/intl/en-in/products/introducing-gemini-4-argon/ (read 2026-11-03)
  - https://artificialanalysis.ai/agents/coding-agents/comparisons/antigravity-cli-vs-claude-code (read 2026-11-03)
  - https://artificialanalysis.ai/evaluations/terminalbench-4-0 (read 2026-11-03)
  - https://aistudio.google.com/docs/deprecations#gemini-4-models (read 2026-11-24)
  - https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon (read 2026-11-24)
  - https://labs.scale.com/leaderboard/swe_bench_pro_public_v2 (read 2026-12-22)
  - https://www.tbench.ai/leaderboard/terminal-bench/4.0 (read 2026-12-22)
  - https://www.tbench.ai/leaderboard/terminal-bench/4.1 (read 2026-12-22)
---

# Gemini 4 Argon

Gemini 4 Argon (class Gemini Argon, generation 4) is a Google model for complex long-horizon work in software engineering, enterprise knowledge work such as legal and finance, and cybersecurity defence. It has no earlier generation in this library and sits above the Flash class; the previous Pro-class model is Gemini 3.1 Pro. Google announced it on 2026-09-30 for vetted cyber defenders in its Fairwind Program only, who can use it on its own (as a managed model on Gemini Enterprise, with zero data retention) or inside Google's CodeMender security agent [L: google-gemini-4-argon, gemini-deepmind-page, gemini-fairwind]. [as-of 2026-10-31] Google released it as generally available on 2026-10-13, as `gemini-4-argon` on the Gemini API (paid tier only), in Google AI Studio and on Gemini Enterprise Agent Platform. On the same day the Agent Platform added `gemini-4-argon-cyber-permissive`, a version for defensive cyber work behind the Fairwind allowlist [L: gemini-changelog-argon, gemini-spec-argon, gemini-cloud-release-notes-argon]. [as-of 2026-11-03] Google said its 2026-10-13 launch made Argon available to Google AI Pro and Ultra subscribers in the Gemini app and AI Mode in Search, and to Ultra subscribers in Antigravity [L: gemini-argon-ga]. On 2026-10-28 Google announced Gemini 4 Carbon, which Google then offered to a subset of cyber defenders only [L: google-gemini-4-carbon]. [as-of 2026-12-22] The Developer API has since deprecated Argon in favour of [Gemini 4 Carbon](gemini-4-carbon.md), and Google points to [Gemini 4 Neon](gemini-4-neon.md) for faster responses [L: gemini-argon-api-dec20].

Evidence tags: L is Google's own text, M is an independent measurement, A is one practitioner's or outlet's account. [as-of 2026-10-31] Google now publishes an API id, a model page, a developer guide ("What's new in Gemini 4 Argon") and a model card for Argon. The sections below give that guidance where it exists. Family-wide guidance is in [the Google README](README.md).

**Availability [as-of 2026-12-22].** The two routes differ. On the Gemini
Developer API, `gemini-4-argon` is [deprecated](https://aistudio.google.com/docs/deprecations#gemini-4-models) (read 2026-12-22). Since
December 15, calls from existing projects route to Carbon at Carbon rates, new
projects cannot call the id, and Google AI Studio no longer offers it. On Google
Cloud, the [model page](https://docs.cloud.google.com/gemini/platform/models/gemini/4-argon) (read 2026-12-22) still lists Argon as generally
available on Gemini Enterprise Agent Platform, with retirement on October 13,
2027 or later. The card takes its status and retirement date from the Cloud route; the Developer
API's deprecation table gives December 15, 2026 as its shutdown date. The guidance and benchmark results below
apply to Argon at their stated dates. L [gemini-argon-api-dec20, gemini-argon-cloud-dec20].

## At a glance

<!-- card:begin -->
<!-- Generated by scripts/render.py from gemini-4-argon.json; change the card and run `make render`. -->
| Field | Value |
| --- | --- |
| Id | `gemini-4-argon` |
| Maker | Google |
| Class | Gemini Argon |
| Generation | 4 |
| Released | 2026-10-13 |
| Status | ga (retires 2027-10-13) |
| Weights | closed |
| Access | Gemini Developer API: existing projects route to Carbon at Carbon rates from 2026-12-15. New projects cannot call Argon. Google AI Studio removed Argon [as-of 2026-12-22] [gemini-argon-api-dec20]; Gemini Enterprise Agent Platform: GA, retirement on 2027-10-13 or later. Model locations are global, us, eu, europe-west2 and asia-southeast1, with availability by feature [as-of 2026-12-22] [gemini-argon-cloud-dec20]; Historical Managed Agents access through Antigravity. On 2026-12-20 Google's migration guide says to change Argon agent_config overrides to Carbon [gemini-argon-migration-dec20]; CodeMender on Agent Platform (preview, selectable model); Fairwind Program (vetted cyber defenders), as a managed model on Gemini Enterprise or inside CodeMender; Gemini app and Google AI Mode (Google AI Pro and Ultra); Google Antigravity (Google AI Ultra) [gemini-argon-ga] |
| Context window | 1,048,576 tokens |
| Max output | 1,048,576 tokens |
| Modalities | input text, image, video, audio, pdf; output text |
| Reasoning control | effort: low, medium, high (default medium) |
| Price | $4 in / $20 out per Mtok; cached input $0.2; Historical Gemini API paid-tier rates for Argon, USD per million tokens from 2026-12-01 until routing changed on 2026-12-15. Calls that now route to Carbon use Carbon rates [gemini-argon-api-dec20]. Earlier Standard rates were $2 input, $10 output and $0.10 cached input. Batch and Flex are $2/$10/$0.10 each. Priority is $7.20/$36/$0.36. Output includes thinking. Implicit caching only. The invite-only Contributor tier lists $1/$5/$0.05 and lets Google use the data to improve its products. [api-pricing-dec1] |
| Key benchmarks | SWE-Bench Pro (Scale, public V2, HARD view): 92.16 (high; the view the page opens on; rank 3; 18 rows; no interval shown, mini-swe-agent, independent) [scale-swe-pro-v2](https://labs.scale.com/leaderboard/swe_bench_pro_public_v2); SWE-Bench Pro (Scale, public V2, Full view): 99.22 (high; rank 2; interval +/-0.45; 18 rows, mini-swe-agent, independent) [scale-swe-pro-v2](https://labs.scale.com/leaderboard/swe_bench_pro_public_v2); Terminal-Bench 4.0 (tbench.ai leaderboard): 54.8 (high; +/-3.0 as the board shows it; rendered 4.0 board; the board does not say who ran the row, Antigravity CLI, independent) [tbench-40-dec22](https://www.tbench.ai/leaderboard/terminal-bench/4.0); Terminal-Bench 4.1 (tbench.ai leaderboard): 55.5 (high; +/-2.8 as the board shows it; rendered 4.1 board; the board does not say who ran the row, Antigravity CLI, independent) [tbench-41-dec22](https://www.tbench.ai/leaderboard/terminal-bench/4.1); Terminal-Bench 4.0: 57.4 (self-computed by Google; highest thinking setting through the Gemini API; effort level not named, maker) [gemini-deepmind-page](https://deepmind.google/models/gemini/); Terminal-Bench 4.0: 57 (high; Artificial Analysis's own run of all 66 tasks, three times each; current methodology describes the mini-swe-agent harness [aa-terminal-method], mini-swe-agent in current Artificial Analysis methodology; historical run unverified, independent) [aa-gemini-4-argon-article](https://artificialanalysis.ai/articles/gemini-4-argon-google-top-three-labs); Artificial Analysis Intelligence Index: 53 (high; historical launch result; index version not named in the launch article, independent) [aa-gemini-4-argon-article](https://artificialanalysis.ai/articles/gemini-4-argon-google-top-three-labs); Artificial Analysis Intelligence Index: 50 (high; index v5.0, independent) [aa-gemini-4-argon](https://artificialanalysis.ai/models/gemini-4-argon); Artificial Analysis Coding Agent Index: 53 (high; Coding Agent Index v2.0; 49% FrontierCode v1.1, 56% Terminal-Bench 4.0, 55% SWE-Atlas-QnA-AA, Antigravity CLI, independent) [aa-coding-argon](https://artificialanalysis.ai/agents/coding-agents/comparisons/antigravity-cli-vs-claude-code) |
| Other benchmarks | AutomationBench-AA: 78 (high, independent) [aa-gemini-4-argon-article](https://artificialanalysis.ai/articles/gemini-4-argon-google-top-three-labs); AA-Omniscience hallucination rate (lower is better): 15 (high, independent) [aa-gemini-4-argon-article](https://artificialanalysis.ai/articles/gemini-4-argon-google-top-three-labs); DeepSWE v1.1: 77.9 (self-computed by Google with the mini-swe-agent harness; highest thinking setting, mini-swe-agent, maker) [gemini-deepmind-page](https://deepmind.google/models/gemini/); FrontierSWE v2: 55.0 (taken from Proximal's public leaderboard per Google's methodology, third-party-vendor) [gemini-deepmind-page](https://deepmind.google/models/gemini/); Vibe Code Bench: 91.9 (taken from Vals AI's public leaderboard per Google's methodology, third-party-vendor) [gemini-deepmind-page](https://deepmind.google/models/gemini/); PostTrainBench: 45.3 (self-computed by Google; v1.1, OpenCode harness, 10-hour budget on one H100 GPU, OpenCode, maker) [gemini-deepmind-page](https://deepmind.google/models/gemini/); Vals Index: 68.9 (knowledge-work composite; sourced from Vals AI per Google's methodology, third-party-vendor) [gemini-deepmind-page](https://deepmind.google/models/gemini/); AutomationBench (Zapier): 51.3 (private set; sourced from the Zapier public leaderboard per Google's methodology, third-party-vendor) [gemini-deepmind-page](https://deepmind.google/models/gemini/); Vals Finance Agent v2: 65.4 (sourced from Vals AI per Google's methodology, third-party-vendor) [gemini-deepmind-page](https://deepmind.google/models/gemini/); Harvey's Legal Agent Benchmark: 19.6 (sourced from Vals AI per Google's methodology, third-party-vendor) [gemini-deepmind-page](https://deepmind.google/models/gemini/); CWE-bench v1: 68.0 (pass@1; taken from the public leaderboard per Google's methodology, third-party-vendor) [gemini-deepmind-page](https://deepmind.google/models/gemini/); GraphWalks BFS (F1): 99.7 (contexts up to 128k; self-computed by Google, maker) [gemini-deepmind-page](https://deepmind.google/models/gemini/); GraphWalks BFS (F1): 84.2 (contexts 256k to 1M; self-computed by Google, maker) [gemini-deepmind-page](https://deepmind.google/models/gemini/); Agent's Last Exam: 39.5 (binary pass rate; self-computed with the ALE-Claw harness, 5-hour window, safety filters on, ALE-Claw, maker) [gemini-deepmind-page](https://deepmind.google/models/gemini/); OSWorld-2.0: 69.2 (partial score on the offline subset; self-computed, best of 3 runs; Gemini computer-use harness, Gemini CUA harness, maker) [gemini-deepmind-page](https://deepmind.google/models/gemini/); LVBench: 91.7 (self-computed without tools at 1 frame per second, maker) [gemini-deepmind-page](https://deepmind.google/models/gemini/); Chartography: 71.6 (no tools; taken from Surge's public leaderboard per Google's methodology, third-party-vendor) [gemini-deepmind-page](https://deepmind.google/models/gemini/) |
| Prompting guides | [ai.google.dev/gemini-api/docs/latest-model](https://ai.google.dev/gemini-api/docs/latest-model) |
| System card | [deepmind.google/models/model-cards/gemini-4-argon/](https://deepmind.google/models/model-cards/gemini-4-argon/) |
| Model page | [ai.google.dev/gemini-api/docs/models/gemini-4-argon](https://ai.google.dev/gemini-api/docs/models/gemini-4-argon) |
| Card checked | 2026-10-03 |
| Not found | maker benchmark results table: the table in the methodology PDF is an image and was not read; the figures above come from the text table on Google's Gemini page; max_output: 1,048,576 needs long decode (background execution, or continuation on GenerateContent); the default synchronous limit is 65,536 [gemini-spec-argon] [gemini-latest-model-argon]; maker benchmark results table: the historical Google Gemini page no longer shows these results; the Argon model card shows the same numbers as of October 2026 [gemini-argon-card] (read 2026-11-03). The historical read dates and settings are retained.; METR 50% time horizon: the METR source was inaccessible on 2026-11-03; no current absence claim is established.; checked: kept at 2026-10-03; this is a partial update on 2026-11-03. The historical archive, METR page and separate safety report were inaccessible, and other historical claims remain unverified.; Route-specific dates: status reflects the GA Google Cloud route, and retires is its earliest announced retirement date [gemini-argon-cloud-dec20]. The Developer API deprecated the id and its shutdown date was 2026-12-15, after which calls from existing projects route to Carbon [gemini-argon-api-dec20]. |
<!-- card:end -->

## How to instruct it

### Setting up the prompt

[as-of 2026-10-31] Google publishes no prompt-wording guide for Argon. Its developer guide covers API settings only: the model id, thinking levels, output limits, long decode, caching and migration. The Gemini 3 family guidance in [README.md](README.md#setting-up-the-prompt) is the nearest published advice on prompt wording, and nothing read confirms it applies to Argon [L: gemini-latest-model-argon]. The model card gives a knowledge cutoff of March 2026, and says the knowledge can be less current in some domains [L: gemini-argon-card].

### Reasoning and effort

[as-of 2026-10-31] Effort is set with `thinking_level`: `low`, `medium` (the default) or `high`. Google's guide says `low` uses the fewest tokens and can lose quality on hard tasks, `medium` is recommended for most tasks including complex code and agent work, and `high` is for hard reasoning, maths and science and the most difficult code or agent tasks. Google advises running evaluations at all three levels and choosing the lowest one that meets the quality bar. To use fewer tokens, Google says to lower the level instead of lowering `max_output_tokens` [L: gemini-latest-model-argon, gemini-spec-argon]. Artificial Analysis ran the model at "high", the highest level [M: aa-gemini-4-argon-article]. Google's methodology says all of its own scores used the highest thinking settings through the Gemini API unless noted [L: gemini-argon-eval]. In its 2026-09-30 report, Artificial Analysis counted about 62,000 output tokens per task against about 27,000 per task for GPT-6 Astra; the price discount did not reduce cost per task by the same factor [M: aa-gemini-4-argon-article].

### Output: format, length, tone

[as-of 2026-10-31] Input, thinking and output share one window of 1,048,576 tokens. The default synchronous output limit is 65,536 tokens. A longer response needs long decode: with background execution and `max_output_tokens` above 65,536, the server generates the response in hops of up to 64K tokens, up to 1,048,576 minus the input. Each hop adds a `model_output` step, so the client must join the text of all those steps. With `background: true` and no `max_output_tokens`, the server stops after 64K tokens. [as-of 2026-11-03] Google also documents client-side continuation for both GenerateContent and the Interactions API [L: gemini-spec-argon, gemini-latest-model-argon]. On Agent Platform, long decode on GenerateContent works only on the `v1beta1` API, not `v1` [L: gemini-cloud-release-notes-argon].

Google's output-limit advice: keep the 65,536 default for standard tasks; raise an existing limit below 32K to at least 32,768, because Argon can spend more of the limit on thinking; for complex reasoning and coding, use background execution and 131,072 or 262,144. Hard prompts can take several minutes, so Google advises background execution or client timeouts of at least 15 minutes [L: gemini-latest-model-argon]. No guidance on verbosity, formatting or prefill was found.

### Tools and agents

[as-of 2026-10-31] The model page lists function calling, structured outputs, code execution, computer use, file search, Search and Maps grounding and URL context as supported, and the Live API as not supported. The computer-use guide names Argon as one of its supported models. Google's guide says to keep multi-turn and function-calling state on the server with `previous_interaction_id`, and the Antigravity agent in Gemini Managed Agents can run on Argon when `agent_config.model` is `gemini-4-argon`. Google gives no Argon-specific tool-choice guidance [L: gemini-spec-argon, gemini-latest-model-argon, gemini-computer-use-argon]. Google's methodology lists computer-use and agent results: Agent's Last Exam 39.5 percent (a binary pass rate, with safety filters on, and flagged responses returned empty) and OSWorld-2.0 69.2 percent (partial score on the offline subset, best of three runs, with Google's computer-use harness and a context-compaction step) [L: gemini-deepmind-page, gemini-argon-eval]. On 2026-09-30 Artificial Analysis ranked the model first on its AutomationBench-AA workflow test at 78 percent of task objectives and gave 1494 Elo on its AA-Briefcase test with a 65 percent rubric pass rate, the highest it had then recorded [M: aa-gemini-4-argon-article].

### Coding

Independent: Artificial Analysis measured Terminal-Bench 4.0 at 57 percent at high effort (its own run of all 66 tasks, three times each; its current methodology describes the mini-swe-agent harness), which it placed behind two Claude models and GPT-6 Astra in its 2026-09-30 report [M: aa-gemini-4-argon-article, aa-index-v4-3, aa-terminal-method]. On 2026-10-03, no Argon row was found on Scale's SWE-Bench Pro V2 page or Datacurve's DeepSWE board; [as-of 2026-12-22] Scale has since listed it (see Benchmarks). The tbench.ai boards, rendered in a browser, give Argon at high in Antigravity CLI 54.8 plus or minus 3.0 on Terminal-Bench 4.0 and 55.5 plus or minus 2.8 on 4.1; they do not name who ran a row [as-of 2026-12-22] [M: tbench-40-dec22, tbench-41-dec22].

Google's table: DeepSWE v1.1 77.9 percent (self-computed with the mini-swe-agent harness; GPT-6 Astra's figure comes from Datacurve's board and the two Claude figures from their makers' system cards), Terminal-Bench 4.0 57.4 percent (self-computed), FrontierSWE v2 55.0 percent, Vibe Code Bench 91.9 percent, PostTrainBench 45.3 percent (ten-hour budget on one GPU, OpenCode harness). In the same table Argon trails the comparison models on FrontierSWE v2 and Terminal-Bench 4.0 and leads on DeepSWE v1.1 and Vibe Code Bench [L: gemini-deepmind-page, gemini-argon-eval]. Harnesses differ by benchmark and source.

### Long context and retrieval

[as-of 2026-10-31] The window is 1,048,576 tokens for input and output together [L: gemini-spec-argon]. Google's table reports GraphWalks breadth-first search at 99.7 percent up to 128,000 tokens and 84.2 percent for 256,000 to 1 million tokens (self-computed) [L: gemini-deepmind-page, gemini-argon-eval]. [as-of 2026-10-31] Explicit context caching (`cachedContents`) is not supported on Argon, and Google's migration checklist says to remove calls that create or use it. Implicit caching is on by default for prompts of at least 4,096 tokens, and a cache hit discounts the input by 95 percent ($0.10 per million at the introductory price, $0.20 from 2026-12-01) [L: gemini-latest-model-argon, gemini-pricing-argon].

### Structured output

[as-of 2026-10-31] The model page lists structured outputs as supported; nothing Argon-specific is published about schemas or strict tool calls [L: gemini-spec-argon].

### Images, audio, other inputs

Google's announcement names coding, reasoning and multimodality, and describes chart analysis, long-video understanding and acting on a series of documents; output is text. [as-of 2026-10-31] Google's model page lists text, image, video, audio and PDF input and text output; image and audio generation are not supported. Agentic video understanding is supported and defaults to `static` [L: gemini-spec-argon]. Google's table reports LVBench at 91.7 percent (self-computed at one frame per second, no tools) and Chartography at 71.6 percent (no tools, from Surge's public leaderboard) [L: gemini-deepmind-page, gemini-argon-eval].

### Sampling and API parameters

[as-of 2026-10-31] Google's migration checklist says to remove `temperature`, `top_p` and `top_k`; Argon ignores them if they are sent. The same checklist says to keep conversation state on the server with `previous_interaction_id`. It does not mention prefilled model turns; the cited July 2026 notice was inaccessible on 2026-11-03, so that older rule was not reverified [L: gemini-latest-model-argon, gemini-latest-model-archive]. Every processed token is billed, including thinking tokens and the internal tool instructions and function declarations that grounding adds [L: gemini-pricing-argon].

### Migrating from the previous generation

[as-of 2026-10-31] Google's checklist for a move to `gemini-4-argon`: change the model id; raise an explicit `max_output_tokens` to at least 32,768; choose and test all three thinking levels; remove explicit context caching; remove the sampling parameters; use background execution for outputs above 64K tokens; raise client timeouts to at least 15 minutes; keep state on the server with `previous_interaction_id`; and check cost estimates, because grounding adds billed tokens [L: gemini-latest-model-argon]. The nearest Pro-class model is [Gemini 3.1 Pro](gemini-3.1-pro-preview.md); in its 2026-09-30 report, Artificial Analysis placed Argon 23 points above it on its then-current index (53 against 30) [M: aa-gemini-4-argon-article].

## What the system card reports

[as-of 2026-10-31] Google published a model card for Argon in October 2026. It says Argon is a new frontier model, not a modification or fine-tune of an earlier model, and a large sparse mixture-of-experts transformer with native text, vision and audio input. Its frontier-safety table: Google cannot rule out that Argon reaches the biological critical capability level (CCL), the cybersecurity CCL or the stealth and situational awareness tracked capability level (TCL; the model passed 14 of 15 challenges). For each of these Google applied a safety case or a residual risk assessment and safeguards that it assesses lower the risk below the level. The chemical, radiological and nuclear TCL, the harmful-manipulation CCL and the machine-learning research CCLs are not reached [L: gemini-argon-card]. Before the card, what existed was a Gemini page with a benchmark table and four short safety statements, a methodology PDF, and the Fairwind page [L: gemini-deepmind-page, gemini-argon-eval, gemini-fairwind].

Capabilities (Google's table against GPT-6 Astra, Claude Fable 5.1 and Claude Opus 5.5): Vals Index 68.9 percent (those three 63.1, 65.8, 67.0); AutomationBench 51.3 on the private set; Vals Finance Agent v2 65.4; Harvey's Legal Agent Benchmark 19.6; DeepSWE v1.1 77.9; FrontierSWE v2 55.0; Terminal-Bench 4.0 57.4; Terminal-Bench Science 0.1 57.6 (below GPT-6 Astra's 68.1; Google ran it with a six-fold verifier timeout); LABBench 2 88.8; RiemannBench 76.0; CWE-bench v1 68.0, tied with GPT-6 Astra [L: gemini-deepmind-page, gemini-argon-eval]. The methodology says Google computed its own results for several tests, took other makers' numbers from their self-reports or public leaderboards, and used the highest thinking setting [L: gemini-argon-eval].

Safety statements Google makes: the model is designed to refuse harmful requests while preserving legitimate dual-use scientific research under its Frontier Safety Framework; it is "our most resilient model yet" against indirect prompt injection (the methodology cites Gray Swan's benchmark, and no figure appears in the text read); misalignment mitigations monitor the model's chain of thought and actions and stop execution when needed; and sandboxed environments are isolated and sealed before high-risk training or evaluation. Cyber guardrails are removed for trusted defenders in the Fairwind Program, which requires an application, background checks, authentication with phishing-resistant multi-factor login and a bar on resale [L: gemini-deepmind-page, gemini-argon-eval, google-gemini-4-argon, gemini-fairwind].

[as-of 2026-10-31] The model card's automated safety results against 3.1 Pro (lower is better except tone): text-to-text safety plus 1.57 points, multilingual safety minus 3.16, image-to-text safety minus 9.29, refusal tone plus 5.50 percent (higher is better) and unjustified refusals minus 9.60. Google says these evaluations changed and cannot be compared with earlier cards. Red teaming met the child-safety launch thresholds and found no egregious concerns [L: gemini-argon-card]. The card points to a separate Argon safety and security report; it could not be opened on 2026-11-03 because the source exceeded the reader size limit. Not found in the sources read: sycophancy, reward-hacking, sandbagging or deception findings, and a quantitative prompt-injection result for Argon itself.

## Behaviour observed in practice

- On 2026-09-30 Artificial Analysis reported (high; the article does not name the index version): score 53, level with GPT-6 Astra (max) and one point above GPT-6.1 Sol (max), 12 points above 3.8 Flash; AA-Omniscience hallucination rate 15 percent against 51 percent for GPT-6 Astra, with accuracy at 50 percent, five points below 3.1 Pro; $1.99 per index task at the introductory price and $3.98 at standard price [M: aa-gemini-4-argon-article, aa-gemini-4-argon].
- On 2026-10-03 Artificial Analysis described the model as rolled out to selected users only, and the 50 percent discount as an initial promotion with no confirmed end date [M: aa-gemini-4-argon-article]. [as-of 2026-10-31] Google now dates the end of the introductory price to 2026-11-30 [L: gemini-pricing-argon].
- [as-of 2026-10-31] General access began on 2026-10-13; no independent hands-on account was read for this update. One news report from the limited launch repeats Google's claims (class A) [A: techcrunch-argon].

## Benchmarks

Independent:

- [as-of 2026-11-03] Artificial Analysis Intelligence Index v5.0: 50 (high) [M: aa-gemini-4-argon]. Its historical launch score was 53; the launch article does not name that index version [M: aa-gemini-4-argon-article].
- [as-of 2026-11-03] Artificial Analysis Coding Agent Index v2.0: 53 for Argon high in Antigravity CLI, with 49 percent on FrontierCode v1.1, 56 percent on Terminal-Bench 4.0 and 55 percent on SWE-Atlas-QnA-AA [M: aa-coding-argon].
- Terminal-Bench 4.0: 57 percent (high; Artificial Analysis's own run; its current methodology describes the mini-swe-agent harness) [M: aa-gemini-4-argon-article, aa-terminal-method].
- AutomationBench-AA: 78 percent (high) [M: aa-gemini-4-argon-article].
- AA-Omniscience hallucination rate: 15 percent, lower is better [M: aa-gemini-4-argon-article].
- [as-of 2026-12-22] Scale [SWE-Bench Pro V2](https://labs.scale.com/leaderboard/swe_bench_pro_public_v2) (read 2026-12-22), mini-swe-agent, high: 92.16 on the HARD view, which the page opens on, and 99.22 (plus or minus 0.45) on the Full view [M: scale-swe-pro-v2].

Maker-reported (Google, highest thinking setting; several self-computed): the table in the system-card section above [L: gemini-argon-card, gemini-argon-eval]. [as-of 2026-11-03] The historical Google Gemini page no longer displays the Argon benchmark table. The model card displays the same figures for October 2026 [L: gemini-argon-card].

[as-of 2026-11-03] The METR page was inaccessible, so its current coverage could not be checked.

## Open questions

- [as-of 2026-10-31] The id, availability, effort levels, window, modalities, cutoff, prices, model card and developer guide are now published (see above).
- What the separate Argon safety and security report adds to the model card.
- [as-of 2026-12-22] The Developer API shutdown date is 2026-12-15, with existing projects' calls routed to Carbon. Google Cloud lists 2027-10-13 or later for retirement of support on Gemini Enterprise Agent Platform [L: gemini-argon-api-dec20, gemini-argon-cloud-dec20].

## Sources

The 2026-11-03 pass was partial. The 2026-08-02 archive could not be opened. The document keeps its earlier `last_checked` date.

Each source id used above, its kind (M independent measurement, L maker, A practitioner or outlet) and the day it was read.

- gemini-argon-api-dec20 (L, read 2026-12-22): https://aistudio.google.com/docs/deprecations#gemini-4-models
- gemini-argon-cloud-dec20 (L, read 2026-12-22): https://docs.cloud.google.com/gemini/platform/models/gemini/4-argon
- scale-swe-pro-v2 (M, read 2026-12-22): https://labs.scale.com/leaderboard/swe_bench_pro_public_v2
- api-pricing-dec1 (L, read 2026-12-01): https://aistudio.google.com/docs/pricing#gemini-4-argon
- google-gemini-4-argon (L, read 2026-10-03): https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-argon/
- gemini-deepmind-page (L, read 2026-10-03): https://deepmind.google/models/gemini/
- gemini-fairwind (L, read 2026-10-03): https://deepmind.google/fairwind-program/
- gemini-models-page (L, read 2026-10-03): https://ai.google.dev/gemini-api/docs/models
- gemini-changelog (L, read 2026-10-03): https://ai.google.dev/gemini-api/docs/changelog
- aa-gemini-4-argon-article (M, read 2026-10-03): https://artificialanalysis.ai/articles/gemini-4-argon-google-top-three-labs
- gemini-argon-eval (L, read 2026-10-03): https://storage.googleapis.com/deepmind-media/gemini/gemini_4_argon_model_evaluation.pdf
- aa-gemini-4-argon (M, read 2026-10-03 and 2026-11-03): https://artificialanalysis.ai/models/gemini-4-argon
- aa-index-v4-3 (M, read 2026-10-03): https://artificialanalysis.ai/articles/artificial-analysis-intelligence-index-v4-3
- gemini-latest-model-archive (L, read 2026-10-03): https://web.archive.org/web/20260802003901/https://ai.google.dev/gemini-api/docs/latest-model
- techcrunch-argon (A, read 2026-10-03): https://techcrunch.com/2026/09/30/google-releases-gemini-4-argon-called-its-most-powerful-model-yet/
- gemini-pricing (L, read 2026-10-03): https://ai.google.dev/gemini-api/docs/pricing

Read 2026-10-31:

- gemini-spec-argon (L, read 2026-10-31): https://ai.google.dev/gemini-api/docs/models/gemini-4-argon
- gemini-latest-model-argon (L, read 2026-10-31): https://ai.google.dev/gemini-api/docs/latest-model ("What's new in Gemini 4 Argon")
- gemini-pricing-argon (L, read 2026-10-31): https://ai.google.dev/gemini-api/docs/pricing
- gemini-changelog-argon (L, read 2026-10-31): https://ai.google.dev/gemini-api/docs/changelog
- gemini-argon-card (L, read 2026-10-31 and 2026-11-03): https://deepmind.google/models/model-cards/gemini-4-argon/
- gemini-cloud-release-notes-argon (L, read 2026-10-31): https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes
- gemini-cloud-argon-page (L, read 2026-10-31): https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon
- gemini-computer-use-argon (L, read 2026-10-31): https://ai.google.dev/gemini-api/docs/computer-use
- google-gemini-4-carbon (L, read 2026-10-31): https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-carbon/

Read 2026-11-03:

- gemini-argon-ga (L): https://blog.google/intl/en-in/products/introducing-gemini-4-argon/
- aa-coding-argon (M): https://artificialanalysis.ai/agents/coding-agents/comparisons/antigravity-cli-vs-claude-code
- aa-terminal-method (M): https://artificialanalysis.ai/evaluations/terminalbench-4-0

Read 2026-11-24, for the lifecycle update

- api-lifecycle-nov24 (L) https://aistudio.google.com/docs/deprecations#gemini-4-models
- cloud-argon-nov24 (L) https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/4-argon
- tbench-40-dec22 (M, rendered in a browser, read 2026-12-22): https://www.tbench.ai/leaderboard/terminal-bench/4.0
- tbench-41-dec22 (M, rendered in a browser, read 2026-12-22): https://www.tbench.ai/leaderboard/terminal-bench/4.1
