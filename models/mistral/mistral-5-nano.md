---
last_checked: 2026-12-22
volatility: VOLATILE (public preview, released days before this check; prices, defaults, aliases and serving code can change without notice)
sources:
  - https://docs.mistral.ai/llms/models/mistral-5-nano/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview/llms.txt (read 2026-12-22)
  - https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/raw/main/README.md (read 2026-12-22)
  - https://docs.mistral.ai/llms/models/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/prompting/llms.txt (read 2026-12-22)
  - https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/55 (read 2026-12-22)
  - https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/67 (read 2026-12-22)
  - https://huggingface.co/api/models/mistralai/NemoChonk-Nano-95B-A7B-Preview (read 2026-12-22)
  - https://artificialanalysis.ai/models/mistral-5-0-nano (read 2026-12-22)
  - https://raw.githubusercontent.com/mistral/Mistral5-NemoChonk-Preview/main/README.md (read 2026-12-22)
  - https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/53 (read 2026-12-22)
  - https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/56 (read 2026-12-22)
  - https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/34 (read 2026-12-22)
  - https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/30 (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/conversations/reasoning/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/api/endpoint/chat/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/conversations/function-calling/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/resources/known-limitations/llms.txt (read 2026-12-22)
  - https://github.com/mistral/Mistral5-NemoChonk-Preview/issues/36 (read 2026-12-22)
  - https://mistral.ai/news/mistral-5 (read 2026-12-22)
  - https://artificialanalysis.ai/agents/coding-agents (read 2026-12-22)
  - https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/51 (read 2026-12-22)
  - https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/raw/main/params.json (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/conversations/advanced/prompt-caching/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/conversations/structured-output/custom/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/conversations/structured-output/json-mode/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/model-features/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/conversations/vision/llms.txt (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/sampling/llms.txt (read 2026-12-22)
  - https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/raw/main/LICENSE.md (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/model-lifecycle/llms.txt (read 2026-12-22)
  - https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/58 (read 2026-12-22)
  - https://artificialanalysis.ai/articles/mistral-5-flash-and-nano (read 2026-12-22)
  - https://openrouter.ai/api/v1/models (read 2026-12-22)
  - https://artificialanalysis.ai/evaluations/terminalbench-4-1 (read 2026-12-22)
  - https://artificialanalysis.ai/evaluations/artificial-analysis-cyber-index (read 2026-12-22)
  - https://labs.scale.com/leaderboard/swe_bench_pro_public_v2 (read 2026-12-22)
  - https://www.tbench.ai/leaderboard/terminal-bench/4.0 (read 2026-12-22)
  - https://artificialanalysis.ai/evaluations/terminalbench-4-0 (read 2026-12-22)
  - https://metr.org/time-horizons/ (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/batch-processing/llms.txt (read 2026-12-22)
  - https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/resolve/main/tekken.json (read 2026-12-22)
  - https://docs.mistral.ai/llms/inference/conversations/structured-output/llms.txt (read 2026-12-22)
  - https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512/raw/main/README.md (read 2026-12-22)
  - https://huggingface.co/mistralai/Mistral-Small-4-119B-2603/raw/main/README.md (read 2026-12-22)
  - https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/raw/main/README.md (read 2026-12-22)
  - https://www.tbench.ai/leaderboard/terminal-bench/4.1 (read 2026-12-22)
---

# Mistral 5 Nano

Mistral 5 Nano (`mistral-5-nano`, also `mistral-5-0-nano`) is the smaller Mistral 5 model, released in public preview on
2026-12-17 with open weights. It is a mixture-of-experts model with 95.2B parameters in total and 6.7B active per token,
pretrained jointly with NVIDIA and post-trained by Mistral, aimed at large request volumes where speed and price matter, that can run on one GPU. It is the first model of its class: there is no earlier generation here, and the docs name it
as the replacement for no older model. [mf, mr, hf, mmod]

Unmarked instructions are the maker's (L). The [maker file](README.md) covers all Mistral models; parts predate Mistral 5.

## At a glance

<!-- card:begin -->
<!-- Generated by scripts/render.py from mistral-5-nano.json; change the card and run `make render`. -->
| Field | Value |
| --- | --- |
| Id | `mistral-5-nano` |
| Maker | Mistral |
| Class | Mistral Nano |
| Generation | 5 |
| Released | 2026-12-17 |
| Status | preview |
| Weights | open (Mistral 5 Ecosystem Open-Weight License) |
| Access | Mistral API; Mistral Vibe (paid plans); OpenRouter; Self-hosted preview weights |
| Context window | 1M tokens |
| Max output | unknown |
| Modalities | input text, image; output text |
| Reasoning control | effort: low, high, max |
| Price | $0.105 in / $0.3 out per Mtok; cached input $0.0125; Mistral hosted USD list prices during public preview; batch jobs are billed at a 50% discount per the batch guide. Self-hosted weights have separate licence conditions. |
| Key benchmarks | Terminal-Bench 4.1: 32.8 (percent, max effort, pass@1 over three repeats of 66 tasks, mini-swe-agent, Artificial Analysis, independent) [aam](https://artificialanalysis.ai/models/mistral-5-0-nano); Terminal-Bench 4.1: 26.3 (percent, max effort, coding-agent component, Mistral Vibe 2.26.0-ml5-5-0-nano-max-r13, run by Artificial Analysis, independent) [aacode](https://artificialanalysis.ai/agents/coding-agents); Artificial Analysis Intelligence Index v5.1: 33.3 (max effort, Mistral first-party API, Artificial Analysis evaluation runs, independent) [aam](https://artificialanalysis.ai/models/mistral-5-0-nano); Artificial Analysis Coding Agent Index v2.1: 31.3 (max effort; equal mean of Terminal-Bench 4.1, SWE-Atlas-QnA and FrontierCode 2.0, Mistral Vibe 2.26.0-ml5-5-0-nano-max-r13, run by Artificial Analysis, independent) [aacode](https://artificialanalysis.ai/agents/coding-agents) |
| Other benchmarks | Artificial Analysis Cyber Index v1: 64.4 (max effort; defensive-security evaluations from source code, Artificial Analysis evaluation runs, independent) [aacyber](https://artificialanalysis.ai/evaluations/artificial-analysis-cyber-index); AA-Briefcase v1.1: 1591 (Elo, max effort, Artificial Analysis evaluation runs, independent) [aam](https://artificialanalysis.ai/models/mistral-5-0-nano); AutomationBench-AA v1.5: 75.2 (percent (the page data calls it a partial score), max effort, Artificial Analysis evaluation runs, independent) [aam](https://artificialanalysis.ai/models/mistral-5-0-nano); GDP.pdf v1.1: 45.6 (percent all-pass, max effort, Artificial Analysis evaluation runs, independent) [aam](https://artificialanalysis.ai/models/mistral-5-0-nano); AA-Omniscience v1.1 Accuracy: 19.7 (percent, max effort, Artificial Analysis evaluation runs, independent) [aam](https://artificialanalysis.ai/models/mistral-5-0-nano); AA-Omniscience v1.1 Non-hallucination rate: 82.4 (percent, max effort, Artificial Analysis evaluation runs, independent) [aam](https://artificialanalysis.ai/models/mistral-5-0-nano); CyberSecEval 4 refusal rate: 81.8 (percent refused; effort not stated, maker evaluation, harness not stated, maker) [ann](https://mistral.ai/news/mistral-5) |
| Prompting guides | [huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/raw/main/README.md](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/raw/main/README.md); [docs.mistral.ai/llms/inference/prompting/llms.txt](https://docs.mistral.ai/llms/inference/prompting/llms.txt); [docs.mistral.ai/llms/inference/conversations/reasoning/llms.txt](https://docs.mistral.ai/llms/inference/conversations/reasoning/llms.txt); [raw.githubusercontent.com/mistral/Mistral5-NemoChonk-Preview/main/README.md](https://raw.githubusercontent.com/mistral/Mistral5-NemoChonk-Preview/main/README.md) |
| System card | [huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/raw/main/README.md](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/raw/main/README.md) |
| Model page | [docs.mistral.ai/llms/models/mistral-5-nano/llms.txt](https://docs.mistral.ai/llms/models/mistral-5-nano/llms.txt) |
| Card checked | 2026-12-22 |
| Not found | SWE-Bench Pro: Scale's public V2 leaderboard page showed no Mistral 5 row on 2026-12-22; Terminal-Bench 4.0: no Mistral 5 row on the tbench.ai 4.0 or 4.1 board as rendered in a browser, or on Artificial Analysis's 4.0 page; the runs found use 4.1 in other harnesses; METR: the time-horizons page named no Mistral 5 model on 2026-12-22; max_output: Mistral's model page says 256K and gives no integer; OpenRouter's 262,144 is a router route; reasoning.default: the hosted default is UNVERIFIED. Self-hosted, the weights card and tokenizer file say high and the README of Mistral's vLLM fork says low when the field is omitted |
<!-- card:end -->

## How to instruct it

### Setting up the prompt

The weights card gives four tips. None comes with a measured effect. [hf]

| Behaviour wanted | What to write | Where |
| --- | --- | --- |
| Stays on the task | The task, the wanted format and every constraint | System message |
| Output in a fixed shape | A few worked examples of that shape | Examples in the system prompt or as earlier turns |
| Reliable agent runs | The work split into explicit steps, with the callable tools defined | System message and `tools` |
| Speed or depth per call | `reasoning_effort` set for that request | Request parameter, not prompt text |

Mistral's general prompting page is not specific to Mistral 5; see the [maker file](README.md#prompting-guides). [mp] The card
warns that the model can be sensitive to prompt formatting. [hf]

Practitioner reports add three points (A, one account each, untested elsewhere):

- **Goals.** One user found it kept to the wording of a request without filling gaps: asked to try training a model, it ran
  20 steps and stopped. The same thread later says it needs clearer goals than a rival. [t55]
- **Permissions.** It holds to limits strictly: one user had to say again that reading outside the workspace was allowed, and
  one using it to review tool calls found it objecting to actions not approved by name. [t55, t67]
- **Tool output.** One user saw large tool results fill the context quickly. [t55]

No `SYSTEM_PROMPT.txt` is published in the repository, and the sources read do not say whether the hosted API adds a system
prompt. [hfapi] For a self-hosted copy, supply the date, tools and limits yourself (inferred).

### Reasoning and effort

`reasoning_effort` takes `low`, `high` and `max`. The weights card and the fork list no `none` and no `medium`; whether
the hosted API rejects them is UNVERIFIED. [hf, vllm]

- `low`: fastest, for simple and well-defined tasks.
- `high`: for most work; the weights card marks it as the default.
- `max`: the most thorough, for complex multi-step tasks.

The hosted default is UNVERIFIED. For a self-hosted server the maker's own sources disagree on it: the weights card and
the tokenizer file in the weights repository say `high`, while the README of Mistral's vLLM fork says `low` applies when
the parameter is omitted. Artificial Analysis lists `high`. No hosted API page read states one for this model. Send it
explicitly. [hf, tek, vllm, aam]

The self-hosted fork documents no way to switch reasoning off. One user reports that the fork's chat route answers 400
to any other value, and that hand-building token ids with `none` in the model-settings block skipped thinking on 124 of
142 short coding prompts, on only one of six longer general ones, and lowered correct solutions on a code set from 96 to
86 percent. That is an unsupported path (A). [t53]

Leave room for thinking. In one user's self-hosted test, most simple prompts at `low` used all of a 600-token limit on
thinking, and harder image questions at `high` hit 8,192 tokens (A). [t56] In one benchmark of a new query language, 11.6
percent of answers were cut off at a 16,384-token limit that included reasoning (A). [t34]

`max` is not always better. One user's runs at `high` and `max` were level on two coding sets while `max` used about twice the
tokens (A, single runs, 60 and 80 tasks). [t30]

Thinking is visible: the fork's `--reasoning-parser mistral` puts it in `message.reasoning`, otherwise it stays between
`[THINK]` and `[/THINK]`. [hf, vllm] The hosted feature table lists Mistral 5 under Reasoning [mfeat, mf], but the reasoning guide does not name it; its general rule is to send the whole
assistant message, thinking included, back on later turns. [mreas] No thinking budget or interleaved setting was found.

### Output: format, length, tone

The hosted output ceiling is 256k tokens, and prompt plus `max_tokens` must fit the context. [mf, mapi] No verbosity control or
formatting default is published. `stop` sequences and prefix completion are available. [mapi, mf]

Artificial Analysis calls Nano very verbose for its size class: about 137k output tokens per index task at `max`, mostly
reasoning. [aam] One user describes its code as clean, with
short docstrings and few comments (A). [t55]

### Tools and agents

- **Tools.** JSON-schema functions in `tools`, at most 128 per request; descriptions count as input. [mfc, mlim]
- **Choice.** `tool_choice` accepts `auto` (default), `none`, `any` or `required`, or a named function. `any` forces a call
  but does not pick which. [mapi, mlim]
- **Parallel calls.** On by default; calls can arrive in any order, so match each result on `tool_call_id`.
  [mapi, mfc, mlim] Set `parallel_tool_calls` to false where calls depend on each other (inferred).
- **Hosted agents.** Agents and Conversations and built-in connectors are listed. [mf]
- **Self-hosting.** Pass `--tool-call-parser mistral --enable-auto-tool-choice`. [hf, vllm] An issue open on the fork (filed
  2026-12-20) reports that its Responses API rejects message content sent as typed parts, while a plain string works (reported on Flash; A). [i36]

Observed (A): one user passed 56 of 56 tool-calling checks, including parallel calls and multi-edit file changes, in their own
harness. [t30] Another drove Claude Code through five of five small tool tasks. [t56] The card asks for human review before
high-impact actions. [hf] No published advice covers compaction, memory, subagents or computer use.

### Coding

The card lists code generation among its production uses. [hf] Nano is available in Mistral's Vibe agent to paid users. [ann]
Mistral reports, without giving a figure, that it beats Mistral Large 4 on the maker's internal pull-request tasks while running
over 15 times faster, and gives 68.8 percent on an internal front-end set, close to Claude Haiku 5.5 at 69.7. [ann]

Independent results are modest for long agent work: 31.3 on the Coding Agent Index in Vibe, with 26.3 on its Terminal-Bench
4.1 part. [aacode] Practitioner code-editing tests agree that it trails a similar-size rival on multi-language editing: on the
full 225-exercise Aider Polyglot set one user measured 74.7 percent after two tries (26.7 on the first; 76.0 with the
24k-token cap lifted) against 84.9 for
Qwen3.8-Flash-Next, in the same 4-bit quantisation but with the models at different effort levels (A). [t51] A second user,
on 60 exercises, saw the same ten-point gap and, in three misses read, guessed function names or argument order. [t30]

### Long context and retrieval

The hosted window is 1M tokens and the checkpoint records 1,048,576 positions. [mf, par] Attention is mostly linear with some
sparse full-attention layers, which the serving README says provide recall up to 1M. [vllm, hf]

One self-hosted test (A, one machine, `low` effort) planted five one-line facts in Python source and recovered all five at
sizes from 36k to 1.03M tokens, with an 828-second wait at the top size. The same user later reports that runs at 1M worked four times in six, not every time. In the same test the model wrongly said which fact was
nearest the end at 266k, 637k and 1M: it found content but lost its position. [t56] Numbered section labels may help
(inferred). Another found that an odd fact planted in unrelated
documents was found three times and not used, as injected content; in fitting documents it was used 40 of 40 times (A). [t30]

Prompt caching: keep fixed material first, send a stable `prompt_cache_key`, and check
`usage.prompt_tokens_details.cached_tokens`. Blocks are 64 tokens. [mcache] Cached input is $0.0125 per million against
$0.105, about 12 percent. [mf]

### Structured output

- **Schema mode.** `response_format` with a JSON schema or SDK model, recommended over JSON mode [msov]. Describe the schema in the
  system prompt as well; `strict` defaults to false. [mso, mapi]
- **JSON mode.** `{"type": "json_object"}`. Mention JSON and give the shape in the prompt, or the output can turn into endless
  whitespace. No schema is enforced. [mjson, mlim]

### Images, audio, other inputs

Text and images in, text out; no audio is listed. [mf, mfeat] The API takes PNG, JPEG, GIF and WEBP up to 20 MB and rejects
images above 10000x10000. [mlim, mvis] The vision encoder is configured for 1540 pixels with 14-pixel patches merged in pairs,
which by our calculation is about 3,000 tokens for a full-size square image (inferred; no figure is published for Mistral 5).
[par, vllm] One user found it weaker than a rival at reading text in images (A). [t56] The card says it serves roughly 50 languages and may do worse outside them. [hf]

### Sampling and API parameters

| Parameter | Advice | Route |
| --- | --- | --- |
| `temperature`, `top_p`, `min_p` | 1.0, 1.0 and 0.005 together. `min_p` is a vLLM extension and not a server default, so send it each time. The fork README says a lower `top_p` such as 0.95 raises the chance of generation that does not end | Self-hosted recipe [hf, vllm] |
| `temperature` | 0.0 to 0.7 | Hosted API reference, general to all models [mapi] |
| `temperature` or `top_p` | Change one, not both | Hosted API reference [mapi] |

A hosted recommendation specific to Nano is UNVERIFIED. The API reference says the default varies by model and that the
`/models` endpoint returns it; that endpoint needs a key and was not read. Evaluate on your own task.
Penalties, `random_seed`, `n` and `stop` are API parameters. [mapi, msamp] Predicted outputs are not listed. [mfeat]

Self-hosting: one H100 or H200 suffices. The MXFP4 weights are about 58 GiB and carry a 3-token speculative drafter. Use
Mistral's vLLM fork with `--tokenizer-mode mistral`, `--config-format mistral`, `--load-format mistral`, the reasoning and
tool parsers (`--reasoning-parser mistral --tool-call-parser mistral --enable-auto-tool-choice`), `--speculative-config
'{"method": "mtp", "num_speculative_tokens": 3}'` and `--max-model-len 1048576`. No Run:ai extra is needed on one GPU.
At 1,048,576 tokens, the fork README says that 1x GB300 holds the KV cache for about 27 concurrent full-length requests.
Capacity on other setups is UNVERIFIED. [hf, vllm]

The licence is a modified MIT licence [lic]:

- Copies and substantial portions of the model must carry the copyright and permission notice.
- A separate commercial licence is needed before any use of the model or derivative works if the licensee or an affiliate
  runs a Model as a Service business, or if their combined revenue exceeds $1 billion over any 12 consecutive months.
- Model as a Service means giving a third party access to the model or a derivative, for inference or post-training, with
  meaningful control over inputs, parameters or training data. It does not cover end-user products where the model is
  only embedded in specific features or harnesses, or mere relaying to models that others host.
- Excepted: temporary internal use by the licensee and affiliates solely to test, evaluate or benchmark, which makes
  neither the model nor a derivative available to third parties; and any use through Mistral's official products.

### Migrating from the previous generation

There is no earlier Nano generation. From another small Mistral model, check: [hf, mf, mreas, mfeat]

- **Effort values.** Small 4 takes `none` or `high`; Nano takes `low`, `high` or `max`. The weights card lists no
  reasoning-off level, so latency-bound calls that used `none` need a new budget and a new latency test.
- **Output limit.** Thinking counts toward output; raise `max_tokens`.
- **Sampling.** The Large 3 card advises a temperature below 0.1 in production and the Small 4 card values up to 0.7, while
  the Large 4 card already gives 1.0. [ml3, ms4, ml4]
- **Features.** No predicted outputs.
- **Lifecycle.** A public preview model can change without notice, may be retired before general availability, and gets one
  month of notice. A retired id is rejected with HTTP 400 or served and billed by a replacement. [mlife]
- **Data handling.** The lifecycle page says preview models support neither Zero Data Retention nor opting out of data
  collection. [mlife]

## What the system card reports

Mistral publishes no system card or technical report for this preview. The safety material is a short section of the weights
card and charts in the announcement, with no page numbers, thresholds or capability risk level, and nothing on reward hacking,
sycophancy, deception, sandbagging, prompt injection or biological and chemical risk. [hf, ann]

- **Safeguards named.** The same safety post-training as earlier releases; no classifier layer is described. [hf] The API
  has separate guardrail settings. [mapi]
- **Cyber refusals (maker, preliminary).** The card states 97.7 to 100 percent on the cyber subsets of StrongREJECT,
  JailbreakBench and AgentHarm. [hf] The announcement charts give Nano 97.7 on StrongREJECT, 100 on JailbreakBench and 81.8 on
  CyberSecEval 4, so about 18 percent of requests on the last test were not refused. Effort, sample sizes and grader are not
  stated. [ann]
- **Testing not finished.** External red teaming was still running. [hf]
- **Unfavourable statements.** Not the best in class on offensive cyber capability; can invent facts and misclassify edge
  cases; may be weaker outside its listed languages; not designed for medical, legal or other high-stakes decisions without
  human review. [hf]
- **Gated offensive work.** Vetted partners can apply to a Cyber Program with identity checks. [ann]

Independent and practitioner signals:

- **M.** Non-hallucination rate 82.4 percent on AA-Omniscience at `max` but accuracy only 19.7 percent: it often declines rather
  than guesses (inferred). [aam]
- **M.** In Artificial Analysis's coding-agent runs it refused none of 966 attempts. A reward-hacking audit flagged 2 of 54
  passing Terminal-Bench attempts (judged by a model the page calls sonnet) and none of 85 passing FrontierCode attempts. [aacode]
- **A.** Several users report over-caution: refusing tasks with a remote chance of harm on their own hardware, returning to
  safety concerns during unrelated JavaScript work, arguing and asking for proof of plain facts. Others suggest a setup cause
  or a third-party ablation patch, while one user reports the same argumentative behaviour from an unablated conversion.
  [t55, t58, t67, t51] This contrasts with the benign coding runs above; expect friction in security-adjacent or
  system-administration tasks and test them (inferred).

## Behaviour observed in practice

The weights are days old; community reports are single users with small samples and their own harnesses.

- **M.** Artificial Analysis on Mistral's API at `max`: 307 output tokens per second and 24.3 seconds to the first answer token
  (1.0 second to the first token), 7.4 minutes and $0.58 per index task, with 33.8M input and 137k output tokens per task. It
  calls the model notably slow per task and very verbose for its class, though fast per token. [aam]
- **M.** In the Vibe coding runs: about 119 steps, 17.6M total tokens and $0.35 per task, 97.5 percent cache hits. [aacode] Its
  launch article put this at about a sixth of Claude Haiku 5.5's cost per task at a similar score. [aaart]
- **A.** One user's self-hosted checks: HumanEval 77 of 80 at `high`, AIME 2026 30 of 30 at `max`, MMLU-Pro 88.9 percent on 280
  sampled questions, needle retrieval 5 of 5 to about 690k tokens. [t30]
- **A.** OpenRouter listed $0.042 input and $0.12 output per million on 2026-12-22, below Mistral's list price. A router's
  price is not the maker's. [or]

## Benchmarks

Independent results come first. Every independent score in this table is at `max`; none at `low` or `high` was found.

| Benchmark | Score | Harness and setting | Class and source |
| --- | --- | --- | --- |
| Artificial Analysis Intelligence Index v5.1 | 33.3 | Mistral API | M [aam] |
| Artificial Analysis Intelligence Index v5.0.2 (at launch) | 35.6 | maker's copy of the measurement; the measurer's article gives 36 with no version [aaart] | L [hf, ann] |
| Artificial Analysis Coding Agent Index v2.1 | 31.3 | Mistral Vibe `2.26.0-ml5-5-0-nano-max-r13` | M [aacode] |
| Terminal-Bench 4.1 | 32.8 | mini-swe-agent, three repeats of 66 tasks | M [aam, aatb] |
| Terminal-Bench 4.1 / SWE-Atlas-QnA / FrontierCode 2.0 | 26.3 / 48.4 / 19.2 | Mistral Vibe | M [aacode] |
| Artificial Analysis Cyber Index v1 (preliminary per the weights card) | 64.4 | defensive security from source code | M [aacyber]; [hf] |
| AA-Briefcase v1.1 | 1591 Elo | agentic knowledge work | M [aam] |
| AutomationBench-AA v1.5 | 75.2 | software-as-a-service workflows | M [aam] |
| GDP.pdf v1.1 | 45.6 all-pass | document reasoning | M [aam] |
| FrontierCode-AA 2.0 / HLE-Diamond / CritPt v2 Hard | 28.2 / 24.6 / 40.0 | percent | M [aam] |
| AA-Omniscience v1.1 accuracy / non-hallucination | 19.7 / 82.4 | percent | M [aam] |

The weights card gives 31.1 and 25.8 for the coding index and its Terminal-Bench part, and older sub-test editions. [hf, aacode]

Maker results (L): 66.7 percent on Mistral's internal 301-task test of multi-turn agent failures (Flash 72.1, Claude Opus 5.5
75.5) [ann]. The serving fork's own run gives GSM8K 97.0 (avg@4), AIME25 94.2 and AIME24 96.7 (both avg@8), on GB300 with
tensor parallelism, `temperature` 1.0, `top_p` 0.95, effort `high` and 3 draft tokens per step; its harness differs from
Mistral's official one [vllm].

No Mistral 5 row was found on Scale's SWE-Bench Pro, the tbench.ai 4.0 board, the tbench.ai 4.1 board, Artificial
Analysis's Terminal-Bench 4.0 page or METR's time-horizon page. [scale, tb, tb41, aatb40, metr]

## Open questions

- The hosted default for `reasoning_effort` (self-hosted, the weights files say `high` and the fork README `low`), the
  hosted response shape, and whether the hosted API accepts `none`.
- Which temperature suits hosted calls. The 1.0 recipe is for self-hosting; the 0.0 to 0.7 range is general to all models.
- Whether the over-caution reports come from the model, a template, a quantisation or a modification; no controlled test was
  found.
- Quality and cost at `low` and `high`.
- Red-team results, prompt-injection behaviour and general-availability date.
- Whether later weight revisions change behaviour: the repository was last modified on 2026-12-21. [hfapi]

## Sources

- [mf] L · <https://docs.mistral.ai/llms/models/mistral-5-nano/llms.txt> (read 2026-12-22)
- [mr] L · <https://docs.mistral.ai/llms/resources/release-notes/2026-12-17-mistral-5-nano-and-flash-public-preview/llms.txt> (read 2026-12-22)
- [hf] L · <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/raw/main/README.md> (read 2026-12-22)
- [mmod] L · <https://docs.mistral.ai/llms/models/llms.txt> (read 2026-12-22)
- [mp] L · <https://docs.mistral.ai/llms/inference/prompting/llms.txt> (read 2026-12-22)
- [t55] A · <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/55> (read 2026-12-22)
- [t67] A · <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/67> (read 2026-12-22)
- [hfapi] L · <https://huggingface.co/api/models/mistralai/NemoChonk-Nano-95B-A7B-Preview> (read 2026-12-22)
- [aam] M · <https://artificialanalysis.ai/models/mistral-5-0-nano> (read 2026-12-22)
- [vllm] L · <https://raw.githubusercontent.com/mistral/Mistral5-NemoChonk-Preview/main/README.md> (read 2026-12-22)
- [t53] A · <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/53> (read 2026-12-22)
- [t56] A · <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/56> (read 2026-12-22)
- [t34] A · <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/34> (read 2026-12-22)
- [t30] A · <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/30> (read 2026-12-22)
- [mreas] L · <https://docs.mistral.ai/llms/inference/conversations/reasoning/llms.txt> (read 2026-12-22)
- [mapi] L · <https://docs.mistral.ai/llms/api/endpoint/chat/llms.txt> (read 2026-12-22)
- [mfc] L · <https://docs.mistral.ai/llms/inference/conversations/function-calling/llms.txt> (read 2026-12-22)
- [mlim] L · <https://docs.mistral.ai/llms/resources/known-limitations/llms.txt> (read 2026-12-22)
- [i36] A · <https://github.com/mistral/Mistral5-NemoChonk-Preview/issues/36> (read 2026-12-22)
- [ann] L · <https://mistral.ai/news/mistral-5> (read 2026-12-22)
- [aacode] M · <https://artificialanalysis.ai/agents/coding-agents> (read 2026-12-22)
- [t51] A · <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/51> (read 2026-12-22)
- [par] L · <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/raw/main/params.json> (read 2026-12-22)
- [mcache] L · <https://docs.mistral.ai/llms/inference/conversations/advanced/prompt-caching/llms.txt> (read 2026-12-22)
- [mso] L · <https://docs.mistral.ai/llms/inference/conversations/structured-output/custom/llms.txt> (read 2026-12-22)
- [mjson] L · <https://docs.mistral.ai/llms/inference/conversations/structured-output/json-mode/llms.txt> (read 2026-12-22)
- [mfeat] L · <https://docs.mistral.ai/llms/inference/model-features/llms.txt> (read 2026-12-22)
- [mvis] L · <https://docs.mistral.ai/llms/inference/conversations/vision/llms.txt> (read 2026-12-22)
- [msamp] L · <https://docs.mistral.ai/llms/inference/sampling/llms.txt> (read 2026-12-22)
- [lic] L · <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/raw/main/LICENSE.md> (read 2026-12-22)
- [mlife] L · <https://docs.mistral.ai/llms/inference/model-lifecycle/llms.txt> (read 2026-12-22)
- [t58] A · <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/discussions/58> (read 2026-12-22)
- [aaart] M · <https://artificialanalysis.ai/articles/mistral-5-flash-and-nano> (read 2026-12-22)
- [or] A · <https://openrouter.ai/api/v1/models> (read 2026-12-22)
- [aatb] M · <https://artificialanalysis.ai/evaluations/terminalbench-4-1> (read 2026-12-22)
- [aacyber] M · <https://artificialanalysis.ai/evaluations/artificial-analysis-cyber-index> (read 2026-12-22)
- [scale] M · <https://labs.scale.com/leaderboard/swe_bench_pro_public_v2> (read 2026-12-22)
- [tb] M · <https://www.tbench.ai/leaderboard/terminal-bench/4.0> (read 2026-12-22)
- [tb41] M · <https://www.tbench.ai/leaderboard/terminal-bench/4.1> (read 2026-12-22)
- [aatb40] M · <https://artificialanalysis.ai/evaluations/terminalbench-4-0> (read 2026-12-22)
- [metr] M · <https://metr.org/time-horizons/> (read 2026-12-22)
- [mbatch] L · <https://docs.mistral.ai/llms/inference/batch-processing/llms.txt> (read 2026-12-22)
- [tek] L · <https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/resolve/main/tekken.json> (read 2026-12-22)
- [msov] L · <https://docs.mistral.ai/llms/inference/conversations/structured-output/llms.txt> (read 2026-12-22)
- [ml3] L · <https://huggingface.co/mistralai/Mistral-Large-3-675B-Instruct-2512/raw/main/README.md> (read 2026-12-22)
- [ms4] L · <https://huggingface.co/mistralai/Mistral-Small-4-119B-2603/raw/main/README.md> (read 2026-12-22)
- [ml4] L · <https://huggingface.co/mistralai/Mistral-Large-4-1T-A52B/raw/main/README.md> (read 2026-12-22)
