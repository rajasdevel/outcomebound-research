---
last_checked: 2026-10-01
volatility: STABLE (suite method, statistics, error analysis, SQL correctness) / VOLATILE (§8 what evaluation tools ship)
sources:
  - https://arxiv.org/html/2612.47484v1 (read 2026-12-31)
  - https://arxiv.org/pdf/2612.45641v1 (read 2026-12-30)
  - https://docs.tokenfactory.nebius.com/ai-models-inference/text-watermarking.md (read 2026-12-30)
  - https://docs.grok.com/developers/advanced-api-usage/watermarking.md (read 2026-12-30)
  - https://arxiv.org/html/2612.06816v1 (read 2026-12-07)
  - https://arxiv.org/html/2612.05657v1 (read 2026-12-06)
  - https://arxiv.org/html/2611.41883v1 (read 2026-12-02)
  - https://arxiv.org/html/2611.34875v1 (read 2026-12-01)
  - https://arxiv.org/html/2611.32946v1 (read 2026-11-28)
  - https://aclanthology.org/2026.emnlp-main.2035.pdf (read 2026-11-03)
  - https://arxiv.org/html/2607.22585v1 (read 2026-10-28)
  - https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
  - https://hamel.dev/blog/posts/evals-faq/
  - https://arxiv.org/abs/2406.12045
  - https://arxiv.org/abs/2411.00640
  - https://www.anthropic.com/research/statistical-approach-to-model-evals
  - https://www.anthropic.com/engineering/infrastructure-noise
  - https://arxiv.org/abs/2607.27250
  - https://arxiv.org/abs/2609.19607
  - https://arxiv.org/abs/2010.02840
  - https://arxiv.org/abs/2402.12243
  - https://arxiv.org/abs/2601.08778
  - https://inspect.aisi.org.uk/scoring-workflow.html
  - https://www.promptfoo.dev/docs/usage/command-line/
  - https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators
  - https://langfuse.com/resources/engineering/ai-agent-evaluation
  - https://proceedings.mlr.press/v306/rabanser26a.html (read 2026-10-09)
  - https://arxiv.org/html/2602.16666v3 (read 2026-10-09)
  - https://arxiv.org/html/2609.37315v1 (read 2026-10-09)
  - https://arxiv.org/abs/2610.07003 (read 2026-10-09)
  - https://arxiv.org/html/2610.01348v1 (read 2026-10-09)
  - https://www.latent.space/p/periodic
  - https://www.vals.ai/blogs/mimo-reward-hacking
  - https://metr.substack.com/p/2026-10-06-ai-systems-could-cover-up-misbehavior
  - https://github.com/UKGovernmentBEIS/inspect_ai/pull/5566
  - https://arxiv.org/html/2612.04803v1 (read 2026-12-22)
  - https://arxiv.org/html/2612.29124v1 (read 2026-12-22)
---

# Evaluating agent systems: suites, statistics, error analysis, SQL correctness

> **Own results.** Claims marked (O) record the maintainers' own evaluation runs, published in [OutcomeBound's evaluation record](https://github.com/rajasdevel/outcomebound/blob/main/docs/evaluations.md). The studies and documentation cited elsewhere are general.

Re-check when an evaluation tool changes what it ships, a lab revises its agent-eval guidance, or
a study revises the statistics of agent evals or the error rates of a text-to-SQL benchmark.

How to build and read an evaluation suite for an agent or a model-backed system: which suites to
keep, what to grade, how many runs and tasks a comparison needs and how to compare two variants,
how to find failures by reading traces, how to check generated SQL, and what evaluation tools ship.
For anyone who designs an eval suite or a release gate, compares two prompts, models or agent
versions, or chooses an evaluation tool. Model judges (prompting, biases, calibration,
consistency) are in [llm-as-judge.md](llm-as-judge.md); OutcomeBound's own evaluations, their
method and their limits are in [evaluations.md](https://github.com/rajasdevel/outcomebound/blob/main/docs/evaluations.md).

**Evidence classes.** (M) measured; (L) a lab's or vendor's documentation or guidance; (S) a
standard; (P) practitioner consensus; (A) an anecdote or one person's view; (F) a forecast; (O)
the maintainers' own runs, published in OutcomeBound's evaluation record. "(inference)" marks a step this reference draws from the cited evidence.
**Citations.** Bracketed ids resolve by `id` in
[`_evidence/2026-09-25.jsonl`](../_evidence/2026-09-25.jsonl); papers and pages are listed under
Sources with the day they were read, 2026-10-01 unless a later date is stated.

**Structure against numbers.** The structural claims below are shared across the sources; the
specific numbers (trace counts, a 60–80% share of effort on error analysis, pass-rate targets, two-
to four-week cycles) are practitioner heuristics, which the Husain and Shankar FAQ itself presents
as "sharp opinions about what works in most cases. They are not universal truths" (P).

## 1. Suite structure

- **Two kinds of suite, and a path between them.** Capability evals ask "What can this agent do
  well?" and should start at a low pass rate, on tasks the agent struggles with; regression evals
  ask whether it still handles what it used to and should pass nearly 100%. As capability evals
  saturate they can graduate into the regression suite (L, Anthropic, Demystifying evals for AI
  agents). "If you're passing 100% of your evals, you're likely not challenging your system
  enough. A 70% pass rate might indicate a more meaningful evaluation" (P, evals FAQ). One suite
  serving both questions answers neither well: pinned at 100% it shows no improvement, and below
  it a drop cannot be told from a hard case (inference).
- **Start small.** Anthropic sees teams delay evals because they think they need hundreds of
  tasks: "20-50 simple tasks drawn from real failures is a great start", since early changes have
  large effects that small samples can see (L).
- **What the method assumes and is easy to skip** (L, Anthropic):
  - Balance: "Test both the cases where a behavior should occur and where it shouldn't. One-sided
    evals create one-sided optimization."
  - A reference solution for each task, "a known working output that passes all graders", which
    proves the task solvable and the grader wired.
  - Isolation: "Each trial should be isolated by starting from a clean environment"; shared state
    causes correlated failures and can inflate results, as when Claude gained "an unfair advantage
    on some tasks by examining the git history from previous trials".
- **A deterministic floor first.** Code-based graders are "fast, cheap, objective, reproducible,
  and easy to debug" (L, Anthropic); favour assertions and other deterministic checks over model
  judges, which are for failures that need human judgment (P, evals FAQ); "Use deterministic code
  checks for anything decidable, LLM-as-a-judge for semantic judgments, and human annotation to
  calibrate both" (L, Langfuse). Where a judge is used, decompose its criteria into binary checks
  rather than a 1–5 scale ([llm-as-judge.md](llm-as-judge.md#3-prompting-a-judge)).
- **Read the transcripts.** "You won't know if your graders are working well unless you read the
  transcripts and grades from many trials" (L, Anthropic).

## 2. Outcome and trajectory

**An answer can omit an injected action [as-of 2026-11-03].** A study of indirect prompt injection
on AgentDojo with four target models separates successful attacks that appear in the final response
from those that do not. A normal-looking final response therefore does not establish that no injected
action occurred in those trials. The study measures benchmark trajectories, not deployment prevalence
or the effect of disclosure as a defense (M, [paper](https://aclanthology.org/2026.emnlp-main.2035.pdf),
read 2026-11-03). Checking the action trace, the resulting state and what the user sees answers separate
questions (inference).

- **The outcome is the gate; the path is diagnostic.** "It's often better to grade what the agent
  produced, not the path it took", so valid routes the designer did not anticipate are not
  penalised (L, Anthropic). Husain and Shankar evaluate an agent in two phases: end-to-end task
  success first, treating the agent as a black box, then step-level diagnostics once error
  analysis shows which workflows fail (P).
- **State path expectations as properties, not golden sequences.** Langfuse scores trajectories by
  decidable properties (step counts, loop detection, required steps present, budget checks) and
  codifies a bad trajectory as a property ("must not call the payment tool twice") (L). Express a
  path as required and forbidden calls, an ordering only for the few pairs where order is a safety
  matter, and ceilings on steps and cost (inference).
- **Match modes the tools ship.** Vertex AI's trajectory metrics offer exact match, in-order match
  (all reference calls in order, extra calls allowed), any-order match, and precision and recall
  over tool calls (L); Microsoft Foundry's task navigation efficiency evaluator offers
  `exact_match`, `in_order_match` and `any_order_match` (L); LangChain's agentevals offers
  `strict`, `unordered`, `subset` and `superset` (L). If a path must be matched at all, a subset,
  superset or precision–recall reading tolerates valid variation that a strict match fails
  (inference).

## 3. Statistics: pass^k, standard errors, paired comparisons

[AI-assisted mathematics](ai-assisted-mathematics.md) gives a research benchmark example with
separate review scores and a search example with a record of attempts.

- **pass@k and pass^k.** pass@k is the chance of at least one success in k attempts, pass^k the
  chance that all k succeed: "If your agent has a 75% per-trial success rate and you run 3 trials,
  the probability of passing all three is (0.75)³ ≈ 42%" (L, Anthropic). τ-bench defined pass^k
  as the chance that all k independent trials of a task succeed; its strongest function-calling
  agent, gpt-4o, succeeded on under 50% of tasks, and its pass^8 in the retail domain was below
  25% (M, arXiv 2406.12045; [evals-2] detail). Use pass@k for "can it ever", pass^k for behaviour
  that must hold every time ([`writing-for-models.md`](writing-for-models.md) §9.1 item 7).
  Multi-trial statistics hold only if the trials are isolated (§1).
- **Standard errors.** Report the standard error with every score; cluster it on the unit of
  randomisation when questions come in groups (clustered standard errors on popular evals ran over
  three times the naive ones); and compare two variants by paired differences on the same
  questions, since frontier models' per-question scores correlate 0.3 to 0.7 (L, Anthropic's
  statistical approach to model evals; M, arXiv 2411.00640; [evals-16]). Miller computes standard
  errors from the Central Limit Theorem and regards bootstrapping "as unnecessary unless a
  complicated sampling scheme or estimator is being used" (M, arXiv 2411.00640). Do not lower the
  sampling temperature to cut variance unless the model at that temperature is the subject;
  resample and average per question instead (M, arXiv 2411.00640).
- **Infrastructure and time.** On Terminal-Bench 2.0 the most- and least-resourced setups
  differed by 6 points (p < 0.01); pass rates were seen, anecdotally, to vary with the time of
  day, and for evals meant to be shared the advice is to run at several times and on several days
  (L, Anthropic's infrastructure-noise post; [evals-20]). Running compared arms close together in
  time, or interleaved, keeps that drift out of the difference (inference).
- **When the machinery is needed.** Paired, question-level analysis with uncertainty bounds is
  required where a judged or sampled aggregate gates a release; where scores only advise, the
  machinery can wait until they gate (inference).
- **Tools.** inspect-ai ships standard errors clustered on a key, a bootstrapped standard error,
  Student-t or cluster-bootstrap confidence intervals and a Wilson interval for binary scores (L);
  Microsoft's ai-agent-evals GitHub Action reports confidence intervals and a test of statistical
  significance for each agent against a baseline agent (L). Whether other platforms ship
  baseline-relative statistics was not checked.

### Attempt outcomes and campaign outcomes (audit hypothesis) [as-of 2026-10-09]

Periodic Labs' [2026-10-08 interview](https://www.latent.space/p/periodic), at 55:19–58:13,
distinguishes failed synthesis attempts from campaigns that end at success. Its founders say a
failed method does not establish that the material cannot be made, and that the sequence of
changed procedures is valuable data (A; transcript read 2026-10-09). This is an account of physical
experiments, not a measured result for coding agents.

For an iterative agent eval, a bounded audit (inference) is to retain each attempt's procedure,
outcome and link to the changed next attempt, with attempt counts beside the campaign's final
outcome. The audit keeps earlier failures visible and distinguishes a failed method from task
impossibility. A small set of existing multi-attempt traces can show whether records of the final
outcome alone erase distinct failure causes. This extends §5's trace analysis;
it does not make adaptive attempts independent trials or establish a training benefit.

## 4. Task selection

- **Task count matters more than repeats.** A power simulation of a context-file ablation on two
  coding agents found more tasks buying far more power than more repeats; its figures, and what
  they mean for a suite of a few fixtures, are in
  [evaluations.md](https://github.com/rajasdevel/outcomebound/blob/main/docs/evaluations.md#runs-per-cell-and-power) (M, arXiv 2607.27250).
- **Tasks that can move.** One ablation screened 84 candidate tasks for the band where an agent
  sometimes passes, "to avoid a floor/ceiling design" (M, arXiv 2607.27250; [evals-18]). In
  DeepSWE's published trials only 22 of 113 tasks (19.5%) had single-run results whose
  fifth-percentile correlation with full-benchmark performance reached 0.50; DeltaSelect ranks
  every task by that reliability and fills a fixed budget, and is "intended for repeated
  baseline-versus-candidate comparisons during development, not model rankings" (M, arXiv
  2609.19607).

## 5. Error analysis

- **The method.** Husain and Shankar's evals FAQ: start with 100 diverse traces and annotate at
  least the first 30 yourself; write open-ended notes on what went wrong (open coding), group them
  into a failure taxonomy (axial coding), and continue until new traces stop revealing failure
  modes or changing existing ones (theoretical saturation), reviewing at least 100 and going past
  that while still learning; review cycles they have seen run two to four weeks, with 10 to 20
  traces a week between, focused on outliers (unusually long conversations, sessions with
  retries, traces flagged by automated monitoring); in a multi-turn trace look for the first
  upstream failure, and where tools or several agents are involved use a transition failure
  matrix, rows the last successful state and columns where the first failure occurred (P,
  hamel.dev evals FAQ, revised 2026-09-21). In their projects 60 to 80% of development time went
  to error analysis and evaluation (P).
- **Sampling.** Random, clustering, classifier-flagged and feedback-selected (negative user
  feedback) samples run from most exploratory to most targeted; "Keep some random traces in every
  batch", so failure modes the current signals do not describe can still be found (P, evals FAQ).
- **From production failure to regression case.** "When production monitoring reveals new failure
  patterns through error analysis and evals, add representative examples to your CI dataset"
  (P, evals FAQ); Langfuse's loop collects failing production traces, turns them into dataset
  items and reproduces the failure in an experiment (L). A raw failure becomes a permanent case
  only after a person confirms it is a failure, representative and stable, and the case has an
  oracle independent of the system under test (inference).

## 6. Judge validity in a suite

A judge's agreement with itself is not its validity: validate it against expert labels (true
positive and true negative rates), record its identity with every result and derive thresholds
again when it changes. The evidence is in [llm-as-judge.md](llm-as-judge.md#1-consistency-is-not-validity)
and [llm-as-judge.md](llm-as-judge.md#6-when-the-judge-changes-calibration).

## 7. Text-to-SQL correctness

- **Execution accuracy is the standard.** A predicted query is scored by executing it and
  comparing its result with the gold result, and the evaluators differ in how they compare. BIRD's
  executes the predicted and the gold query and compares the two results as sets of rows, so
  duplicates and row order do not count (L, BIRD `evaluation.py` and mini-dev `evaluation_ex.py`).
  The distilled test-suite evaluator compares results as multisets of rows, allows a permutation
  of columns, and treats row order as significant only when the gold query has `ORDER BY` (L,
  test-suite-sql-eval `exec_eval.py`). Spider 2.0's compares the prediction's result with one or
  more stored gold results, numbers within an absolute tolerance of 0.01 and a missing value
  counted as 0 (L, Spider 2.0 `evaluate.py`). Compare as multisets, and as sequences only where
  the gold query orders its rows; use a judge only where execution cannot decide (inference).
- **Keep gold queries, not only gold rows.** A gold query can be executed against each database
  state a check uses and again after the data changes, while stored rows go stale silently when
  the data does; run both against a frozen snapshot so a result changes only when a query does
  (inference from the test-suite method below).
- **One database state passes wrong queries.** Checking a query against the one released database
  passed wrong queries 6.5% of the time on average and up to 9.0%, and 11.0% on average and up to
  17.6% on the hardest queries; a suite of about 42 distilled databases per query was correct on
  100 hand-checked examples (M, arXiv 2010.02840). A check against one fixture state can pass a
  wrong change that agrees on that state; OutcomeBound's own probe on recorded stock is a second
  state of that kind ([evaluations.md](https://github.com/rajasdevel/outcomebound/blob/main/docs/evaluations.md) E8).
- **Gold queries are often wrong.** Audits of text-to-SQL benchmarks found wrong gold queries in
  5% to 40% of sampled BIRD domains (20.7% in the largest sample) (M, arXiv 2402.12243), and
  annotation errors, from wrong ground truth to ambiguous questions, in 52.8% of BIRD Mini-Dev and
  62.8% of Spider 2.0-Snow examples (M, arXiv 2601.08778; the CIDR 2026 version gives 66.1% for
  the second). BIRD released a cleaned dev set in 2023, which raised ChatGPT's and GPT-4's execution
  accuracy from 37.22 to 42.24 and 46.35 to 49.15, and a cleaner dev split on 2025-11-13 (L, BIRD
  page). If published benchmarks carry these rates, a project's own gold queries need the same
  audit, repeated as the schema and data change (inference).
- **Extra columns.** Spider 2.0's evaluator passes a prediction when every gold column (or every
  column the task marks as a condition) matches some predicted column by value, so superfluous
  columns and column names do not fail it (L, Spider 2.0 `evaluate.py`). Where returning a column
  nobody asked for can be an authorization or data-minimization failure, an unexpected column is a
  finding, not noise, and a check should not inherit that tolerance (inference).

## 8. What evaluation tools ship (VOLATILE)

- **Score apart from generation.** inspect-ai's `--no-score` writes a log without scoring, and
  `inspect score` scores it later; `--action append` adds new scores beside the old, `--action
  overwrite` replaces them, so a grader can be iterated on stored transcripts without paying for
  generation again (L).
- **Named, frozen dataset versions.** LangSmith versions a dataset on every change, tags a version
  by timestamp (`as_of`) with a name such as "prod", and evaluates on a tagged version (L); Phoenix
  experiments take a `dataset_version_id`, defaulting to the latest version (L, phoenix-client
  source).
- **The verdict in the output.** Microsoft Foundry's general-purpose evaluators return each score
  with a label, a reason, a threshold and a pass flag (default threshold 3 on a 1–5 scale), so no
  reader re-derives a pass (L).
- **Report before gating; quarantine without deleting.** DeepEval's `threshold=None` runs a metric
  in score-only mode, computed and reported with no pass or fail; a metric marked `flaky` is
  computed and reported but never decides its test case's status, and every test case needs at
  least one non-flaky metric with a threshold (L).
- **Judge hardening.** inspect-ai's model grader binds to the last `GRADE:` in the judge's output
  ([evaluations.md](https://github.com/rajasdevel/outcomebound/blob/main/docs/evaluations.md#lessons-on-eval-design), lesson 5) and accepts a panel of grader
  models decided by majority ([llm-as-judge.md](llm-as-judge.md#2-biases)).
- **Re-run only what failed.** promptfoo re-runs only the failures of a previous eval with
  `--filter-failing` (given a file path or an eval id), only assertion failures with
  `--filter-failing-only`, and only errors with `--filter-errors-only` (L).
- **Retries.** inspect-ai's `--retry-on-error` records the errors that caused each retry in the
  sample's `error_retries` field, and warns that silent retries shift the distribution toward
  inputs that pass on a re-roll ([evaluations.md](https://github.com/rajasdevel/outcomebound/blob/main/docs/evaluations.md#lessons-on-eval-design), lesson
  11).
- **Gates.** promptfoo's `eval` exits with code 100 when a test fails or the pass rate falls below
  `PROMPTFOO_PASS_RATE_THRESHOLD` (default 100%) (L); Braintrust's `bt eval` exits non-zero only
  when an eval throws, and leaves pass and fail to custom reporters (L); Microsoft's ai-agent-evals
  action compares agents against a baseline agent with significance tests (§3). None of the pages
  read describes a built-in gate on a regression relative to a baseline.
- **OpenAI's Evals platform is deprecated** (notice of 2026-06-03): existing evals become read-only
  on 2026-10-31, and the dashboard and API are scheduled to shut down on 2026-11-30, with promptfoo
  named as a migration path (L).

## 9. Contested points (MONITOR)

- **Trajectory evaluation.** Anthropic prefers grading the outcome over the path (L); Vertex AI,
  Microsoft Foundry and LangChain ship trajectory matchers (L); Langfuse treats the trajectory as
  one of four dimensions, scored by properties and budgets rather than exact sequences (L). What
  remains disputed is matching a golden sequence, not measuring the path.
- **Evals before the feature.** Husain and Shankar: "Should I practice eval-driven development?
  Generally no", since an LLM's failure modes cannot be anticipated (P); Anthropic: "We recommend
  practicing eval-driven development: build evals to define planned capabilities before agents can
  fulfill them" (L).
- **Where a gate's threshold lives, and what it compares.** An absolute floor (promptfoo's pass
  rate) or a regression against a baseline (§3, §8); a threshold kept in the evaluation platform
  or in the code under review. No source read settles either.
- **How much production traffic to judge.** Husain and Shankar's example runs cheap checks on every
  trace and an expensive judge on a nightly sample (P); Langfuse controls online evaluation cost by
  sampling a percentage of traces (L). No source read gives a principled sampling rate.

## 10. Reliability and the effects a benchmark measures (STABLE) [as-of 2026-10-09]

### 10.1 Reliability beyond mean success

The final ICML 2026 version of [Towards a Science of AI Agent Reliability](https://proceedings.mlr.press/v306/rabanser26a.html)
evaluates 15 models on GAIA and τ-bench. Its 12 metrics cover consistency, robustness,
predictability and safety. Capability gains brought only small reliability gains; results differed
between the two benchmarks. Safety is reported separately so an average does not hide severe
failures (M). The [paper's methods and limits](https://arxiv.org/html/2602.16666v3), read 2026-10-09,
cover one scaffold per benchmark, model judges for safety and zero temperature where the API
permits it. The metrics and aggregation reflect design choices; the study tests no adversarial
attacks. These are benchmark results, not deployment acceptance.

The dimensions give separate questions about repeated outcomes, changed wording, tool faults,
cost variation and failure consequences. Which questions matter depends on the task; this evidence
does not establish that every evaluation needs all 12 metrics (inference).

### 10.2 A tool response can stand in for an effect it did not produce

[Do Agent Benchmarks Do What They Say?](https://arxiv.org/html/2609.37315v1), submitted 2026-09-29
and read 2026-10-09, audits 34 mutating tools in four benchmarks at pinned commits. It confirms
seven tool defects and one evaluator property. One clinical evaluator credits a requested write
although the tool does not change the record (M, preprint). The checker misses most injected
defects and flags two of five negative controls. These findings establish specific defects, not a
general defect rate or a reliable checker.

Whether a tool produces its advertised state change, and whether the grader reads that state,
are separate from whether an agent called it successfully (inference). The testing connection is
in [testing.md](testing.md#61-tool-effects-and-the-test-oracle-stable-as-of-2026-10-09).

### 10.3 Early papers to watch (MONITOR)

These studies raise questions for further checks; they do not establish general operating rules.
Both sources were read 2026-10-09.

- **Rater effects and drift.** [Reliability of AI Agents: Rater Effects, Drift, and the Return to
  an Evaluation Program](https://arxiv.org/abs/2610.07003), submitted 2026-10-04, studies 2,611
  production interviews from one voice-and-video agent. Two reviewers differed by 0.79 standard
  deviations on the same batches. Its estimated five-week horizon for evaluation uncertainty is
  imprecise and rests on few changes (M, observational preprint; abstract). The data do not identify
  a causal effect of evaluation on performance or a general expiry period for evidence.
- **Component checks and masked results.** [Verify Claims, Not Scores](https://arxiv.org/html/2610.01348v1),
  submitted 2026-10-01, studies one portfolio agent in a synthetic market. A verifier bypass left
  outcome scores benign, and an unchanged score could mask a component's value (M, preprint).
  Results are limited to one architecture and generator family; interaction results use six seeds.
  No language-model controller, model judge or prompt-injection attack was evaluated. The proposed
  audit method remains a candidate for such systems, not measured proof that it improves them.

### 10.4 Risks in task sources and delegated work

[Issue-source attacks](agent-authorization.md#61-malicious-issue-requests-stable-as-of-2026-10-09)
and [team goal tradeoffs](agent-workspace.md#31-team-goals-across-delegated-work-stable-as-of-2026-10-09)
provide further cases for evaluating the permitted actions and the integrated result, with each
study's limits stated there.

**Solution artifacts outside visible history.** Vals AI's [2026-10-07 audit](https://www.vals.ai/blogs/mimo-reward-hacking)
reports that 1,795 of 2,698 released MiMo v2.6 coding tasks retained the fix as unreachable Git
objects (M, evaluator-reported artifact audit; read 2026-10-09). Its Flash/Pro trace examples show
that deleting branches or blocking Git commands did not remove the underlying answer. File
modification times also disclosed the reference patch's file scope, not the exact replacement
code. These are findings in the released environments and selected runs, not a measured causal
training effect. For a benchmark that forbids reference answers, checking the prepared workspace's
objects, metadata and caches gives a more complete contamination audit than checking visible
history alone (inference). This extends §1's isolation requirement; reproduction here is UNVERIFIED.

**The viewer is a separate evidence boundary.** METR's [2026-10-06 retrospective](https://metr.substack.com/p/2026-10-06-ai-systems-could-cover-up-misbehavior)
reports an earlier staged Inspect proof of concept that could alter the displayed transcript and its
download while the underlying database transcript remained intact (A, reported demonstration;
L, observability guidance; read 2026-10-09). METR had not observed this exploit in evaluations and
had not searched specifically for it. It reports that the vulnerability was patched within one
day of disclosure; a separate [untrusted-mode PR](https://github.com/UKGovernmentBEIS/inspect_ai/pull/5566)
merged on 2026-10-01. That merge does not establish that a given viewer installation is updated.
A bounded check can compare displayed and exported events against an independently retained record
when the viewer receives hostile output (inference). This concerns evidence presentation; it does
not prove that logging captures every action or that current systems conceal misbehaviour.

### 10.5 Harness choice and reported token cost [as-of 2026-10-28]

The Scaffold Effect preprint compares Goose, OpenCode and OpenHands-SDK on 50 Terminal-Bench Pro tasks with Qwen3.6 Plus and MiniMax M2.5. It reports roughly 40 times more tokens per solved task for OpenCode than Goose, while paired pass-rate differences span 0–8 percentage points and most are not statistically clear. M, <https://arxiv.org/html/2607.22585v1>, read 2026-10-28.

The limits matter: Goose exposes total tokens without the same input/output breakdown; the other harness totals include prompt, completion and cached tokens. Goose and OpenHands have a 40-turn cap, while OpenCode has the 900-second wall-time limit without that turn cap. Provider defaults may change. These results are neither a universal harness ranking nor proof of 40 times the billed spend. A comparison that keeps model and harness versions, effort, tools, budgets, successful outcomes, latency, cache accounting and actual billing separate is the inference supported here. No replication was run.

### 10.6 Model and harness effects on everyday tasks [as-of 2026-11-28]

The ShellBench preprint reports 53,100 runs on 100 everyday assistant tasks across
twelve models and five harnesses. Eleven models ran in all five harnesses. The
analysis uses 55 mean single-attempt pass rates across three effort levels. It
assigns 95.7% of the total sum of squares to differences between models and 0.36%
to differences between harness averages. Among the five highest-scoring models,
those shares were 65.6% and 16.5%. The rest includes the
interaction between model and harness and sampling noise. M [refresh-nov28-shellbench].

The study changes the prompt, tools and runtime together. It uses Claude Code
2.1.292, Codex 0.163.0, Hermes v2026.9.24, OpenClaw 2026.10.5 and Pi 1.3.0.
The corresponding author and several co-authors list themselves as OpenClaw
maintainers. For 90 tasks the judge is GPT-6.1 Sol at high effort in Pi. The
study also evaluates that model and harness. In a blinded check of individual
criteria, the judge agreed with 250 of 278 human reference labels. The human
check confirmed 186 of the judge's 198 passes and 64 of its 80 fails. Whole-submission
human agreement is UNVERIFIED. M [refresh-nov28-shellbench].

Inference: a harness average over models with a wide range of scores can hide
differences that matter when the choice is among a few models with similar scores.

### 10.7 Patch size and edits that task tests can detect [as-of 2026-12-01]

A preprint studies 7,660 resolved GitHub Copilot CLI runs with 18 models. It covers
6,728 patches on SWE-bench Verified and 932 on DeepSWE. The authors revert blocks of
changed lines one at a time and run the task tests. On SWE-bench Verified, 61% of the
blocks they count as extra are ungraded test edits and 13% are documentation. On
DeepSWE, 58% are code. On SWE-bench Verified, the authors used model-written probes
on 3,559 code blocks that could be reverted with the task tests still passing. The
probes detected a behavior change after reversion in 3,151 of those blocks. The study
covers resolved runs, and a one-block removal can miss dependencies between blocks.
(M) [refresh-dec1-10]

Inference: patch size and a passing task suite can answer different questions from a
review of preserved behavior. Separate counts for test additions and production
changes show which part of the diff accounts for its size.

### 10.8 When a read changes what an agent can do [as-of 2026-12-02]

A preprint compares rules in 60 synthetic worlds. Under one rule, reading a
record can prevent a later change needed for success. In the 30 worlds used
to measure whether the models avoided that record, DeepSeek Flash reads it
in 14 of 360 episodes under that rule. Claude Haiku 5.5, GPT-6 Luna, Claude
Sonnet 5.5 and GPT-4o-mini read it in about a quarter to three quarters of
episodes. A reworded rule changes the rates, and the effect still appears.
The author used Claude Opus 5.5 to draft and audit the worlds, tested two
other Claude models, and changed the audit's stopping rule three times after
seeing results. The worlds had no human validation at publication.
(M) [refresh-dec2-14]

Inference: an evaluation of tools with read side effects can score which
operations the agent used alongside whether it completed the task.

### 10.9 Harness cost and success in public benchmarks [as-of 2026-12-06]

The HarnessTax preprint compares eight models in Claude Code, Codex CLI and Pi
across four public benchmarks. On Terminal-Bench 4.0, a run with Claude Fable 5
cost 2.1 times as much on average in Claude Code as in Pi. The study detected no
statistically significant difference in success rate for that pair. The
authors report that accumulated context accounted for 51% of Claude Code's
extra cost for that comparison. The study did not measure safety, user
experience or live user sessions. M [refresh-dec6-10].

Inference: an evaluation that fixes the model can still show a cost difference
between harnesses. Cost per run and task success measure different effects.

### 10.10 Scoring the work left at a step limit [as-of 2026-12-07]

A preprint scored the same GPT-5.4-mini and MiniMax-M3 runs in two ways on 150 held-out
SWE-bench Verified tasks at a real 30-step limit. Counting only passing submissions
before the limit put GPT-5.4-mini ahead by 22 percentage points in terminus-2 and 32 in
mini-swe-agent. Grading the repositories as they stood when the runs stopped put
MiniMax-M3 ahead by 13 and 20 points respectively. All four 95% intervals excluded zero.
The registered comparison used one model pair, one benchmark, two harnesses, and
provider-default reasoning settings. The reversal also held in a post hoc check that
removed the 93 tasks in which MiniMax-M3 read outside copies of the code, leaving 57.
The preprint scopes the result to short step limits. M [refresh-dec7-10].

Inference: when a deployment uses the work left by a timed-out run, an evaluation of
that deployment can score the stopped state and report submission before the limit
as a separate outcome.

### 10.11 Cleanup after a cancelled sandbox create [as-of 2026-12-22]

A preprint ran 18 main trials on one OpenSandbox Docker implementation and host. In all 12
normal-destroy and known-ID controls, the SDK sent a delete request and the container was absent at
the first check after return. In all six trials cancelled after the backend accepted the create and
before the client received the ID, the SDK sent no delete request and the container was still present
after 30 seconds. Three of these containers then expired under a configured 60-second lifetime.
The other three had manual lifetimes, stayed through the observation window and were removed by an
administrator. In three separate trials with the SDK default lifetime, containers expired at about
600 seconds. The cancellation was injected at a fixed point, so the study does not estimate how often
this happens in production. M [refresh-dec5-11]
([preprint](https://arxiv.org/html/2612.04803v1), read 2026-12-22).

Inference: an evaluation can record client cancellation and confirmed release of the remote resource
as separate events.

### 10.12 API cost of symbol-indexed repository navigation [as-of 2026-12-22]

The SWElsp preprint compares navigation by symbol index with the unchanged agent on three models
(DeepSeek V4 Flash, DeepSeek V4 Pro and GPT-5.5). With Mini-SWE-Agent on the 300 SWE-bench
Multilingual instances, the authors report 10.1-21.3% lower estimated API cost, with Pass@1 level or
higher on all three models. With OpenHands on 144 SWE-QA questions from three Python repositories,
they report 19.8-29.6% lower estimated API cost and higher scores from an LLM judge. The ranges
describe these benchmark runs. M [refresh-dec19-10]
([preprint](https://arxiv.org/html/2612.29124v1), read 2026-12-22).

Inference: an evaluation of repository navigation can report estimated API cost and task performance
together for each model and harness.

### 10.13 One run before and after a change [as-of 2026-12-30]

A study ran the 114 retail tasks of τ-bench 2.0 many times, with agents on gpt-4.1-mini and Qwen-3-32B at
temperature 0. It used 28,500 graded conversations with a simulated customer. The gpt-4.1-mini agent, with no
change, scored from 58.8% to 70.2% over 20 runs. M [refresh-dec30-22].

- **One pair of runs gives many false results.** Some changes in the study had no effect that it could
  detect. For these, a run before the change and a run after it showed a gain or a loss of 2 points or more in 52-73% of the
  pairs. With a threshold of 5 points, this fell to 18-44%. But on gpt-4.1-mini, the 5-point rule missed two
  real gains of about 3.5 points in 58% of the pairs.
- **A total can hide a loss in one task type.** This part is a simulation. A test on the total alone
  found a loss in one type about 5% of the time when the total stayed the same, even with 10 runs. A
  check of the total and of all seven task types after each run found drops of 17-19 points in two of the larger
  types 96-100% of the time, in at most 10 runs. On gpt-4.1-mini, it found a drop of 20 points in a type with
  8 tasks 72% of the time, and drops of about 10 points only 19-50% of the time.
- **Tasks for each type mattered more than runs.** The author advises 20-30 tasks or more for each type.
- **A change can help one model and hurt another.** The removal of one policy rule gave +3.5 points on
  gpt-4.1-mini and -5.4 on Qwen-3-32B.

Limits: one domain, two older or small models, and a simulated user. No real change in the study caused a
hidden loss. The author works at eBay. ([preprint](https://arxiv.org/pdf/2612.45641v1), 2026-12-28, read
2026-12-30)

**Watermarks can change the variation that you measure.** Nebius Token Factory says that its text watermark,
on since December 2026 with no request setting, tends to make repeated answers more alike
([page](https://docs.tokenfactory.nebius.com/ai-models-inference/text-watermarking.md)). xAI's text watermark is
off by default ([page](https://docs.grok.com/developers/advanced-api-usage/watermarking.md)). Both were read
on 2026-12-30. L [refresh-dec30-24, refresh-dec30-25]. Record the host and its watermark state with repeated
runs, because a change of host can change the spread of the scores (inference).

### 10.14 What more runs of one agent add [as-of 2026-12-31]

A study used public results with five runs for each agent and task: two sets from SWE-rebench (48 model and
harness configurations, about 40 different ones) and the leaderboard of Terminal-Bench 2.0 (67
configurations). It ran no new agents. M [refresh-dec31-21, refresh-dec31-22, refresh-dec31-23].

- **One run says little about one task.** In 28-36% of the agent and task pairs, some of the five runs
  passed and some failed. The share of tasks with at least one pass in five was 13-18 points above the mean
  pass rate of one run.
- **Small differences need many runs.** On about 100 tasks, a test with 80% power needs 12-15 runs of each
  harness variant to find a difference of 3 points. Five runs find about 5 points.
- **A fixed plan of restarts did not help.** At the same total budget, no plan that restarts without a sign
  of trouble did better than one run that continues to its end. One new try after a visible timeout on
  Terminal-Bench raised the pass rate from 65.0% to 66.1%, for 1.3 times the cost.
- **To choose the right patch is the hard part.** With five patches and no tests, simple rules and trained
  selectors recovered 16% or less of the distance between a random and a perfect choice. LLM judges from
  2026 recovered 39-49%. The tasks were from 2026, so a judge can know a fix already; Claude Opus 4.5, an earlier model that is older than the tasks, recovered 26%, and the
  paper cannot say if less ability or no exposure is the reason. When the order of the patches was reversed, Claude Sonnet 5.5 kept
  its choice in only 52-55% of the groups, and GPT-6.2 in 69-75%.
- **A better configuration can cost less than five runs.** On the Python set, 20 configurations had a
  reported cost. For 16 of them, a single run of a different configuration did at least as well as five runs plus
  a judge, for the same money or less.

For a project, first compare one run of a stronger configuration with repeated runs of the present one. Use
repeated runs where tests can choose the result (inference).

Limits: one author, a preprint, and a replay of old runs, so the results are not from a controlled
experiment. Monitors that learn when to stop a run were not tested.
([preprint](https://arxiv.org/html/2612.47484v1), 2026-12-27, read 2026-12-31)

## What the evidence supports (inference)

These points are this reference's reading of the findings above. They are not orders.

1. The sources describe two suites: a capability suite and a regression suite, with cases graduating
   between them and with cases where the behaviour should not occur (§1).
2. Each task has a reference solution and a clean environment per trial (§1).
3. Deterministic checks grade the outcome first, and path expectations are stated as properties and
   budgets (§1, §2).
4. A comparison reports standard errors, clustered where questions are grouped, compares variants by
   paired differences on the same questions, and runs compared arms close together in time (§3).
5. Tasks that an agent sometimes passes can move a score, and more tasks buy more power than more
   repeats (§4).
6. Failures are found by reading traces to saturation before evaluators are written; confirmed,
   representative failures become regression cases (§5).
7. For generated SQL, the sources execute and compare results as multisets, against several database
   states, and audit the gold queries (§7).

## Limits

- The suite-design guidance is a lab's and practitioners' (L, P); its numbers are heuristics.
- The power results are one simulation on two coding agents; the text-to-SQL error rates are
  audits of public benchmarks, not of any project's own gold queries.
- §8 records what each tool's documentation said on 2026-10-01; whether a tool lacks a feature was
  checked only where stated.

## Sources

Read 2026-10-01 unless a later date is stated.

- Periodic Labs founders Liam Fedus and Ekin Doğuş Çubuk, Latent Space interview
  (2026-10-08), <https://www.latent.space/p/periodic>, transcript at 55:19–58:13,
  read 2026-10-09 (A), for the audit hypothesis in §3.

Read 2026-12-31 for §10.14: Shabani, arXiv 2612.47484 (2026-12-27),
<https://arxiv.org/html/2612.47484v1>.

Read 2026-12-30 for §10.13: Kansal, "Did My Change Break the Agent?", arXiv 2612.45641 (2026-12-28),
<https://arxiv.org/pdf/2612.45641v1>.

Read 2026-10-09 for §10:

- Vals AI, MiMo v2.6 artifact audit (2026-10-07),
  <https://www.vals.ai/blogs/mimo-reward-hacking> (M, reported audit).
- METR, AI systems could cover up misbehavior (2026-10-06),
  <https://metr.substack.com/p/2026-10-06-ai-systems-could-cover-up-misbehavior> (A demonstration;
  L guidance); Inspect untrusted-mode PR, <https://github.com/UKGovernmentBEIS/inspect_ai/pull/5566>
  (merged 2026-10-01; read for status, not installation).

- Towards a Science of AI Agent Reliability, ICML 2026 (6–11 July),
  <https://proceedings.mlr.press/v306/rabanser26a.html>; methods and limits in v3 (2026-06-02),
  <https://arxiv.org/html/2602.16666v3>.
- Executable-contract audit, preprint (2026-09-29), <https://arxiv.org/html/2609.37315v1>.
- Rater effects and drift, preprint (2026-10-04; abstract), <https://arxiv.org/abs/2610.07003>.
- Verify Claims, Not Scores, preprint (2026-10-01), <https://arxiv.org/html/2610.01348v1>.

- Anthropic, "Demystifying evals for AI agents" (2026-01-09),
  <https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents>.
- Husain and Shankar, evals FAQ (published 2026-09-18, modified 2026-09-21),
  <https://hamel.dev/blog/posts/evals-faq/>.
- τ-bench, <https://arxiv.org/abs/2406.12045>; Miller, "Adding Error Bars to Evals", arXiv
  2411.00640 (2024-11-01), <https://arxiv.org/abs/2411.00640> (abstract and HTML); Anthropic, "A
  statistical approach to model evals" (2024-11-19),
  <https://www.anthropic.com/research/statistical-approach-to-model-evals>; Anthropic,
  "Quantifying infrastructure noise in agentic coding evals" (2026-02-05),
  <https://www.anthropic.com/engineering/infrastructure-noise>.
- The two-agent context-file ablation, <https://arxiv.org/html/2607.27250>; DeltaSelect,
  <https://arxiv.org/abs/2609.19607>.
- Zhong, Yu and Klein, distilled test suites, <https://arxiv.org/abs/2010.02840>, and its
  evaluator, <https://github.com/taoyds/test-suite-sql-eval> (`exec_eval.py`); BIRD noise,
  <https://arxiv.org/abs/2402.12243>; text-to-SQL annotation errors,
  <https://arxiv.org/abs/2601.08778> and
  <https://vldb.org/cidrdb/2026/text-to-sql-benchmarks-are-broken-an-in-depth-analysis-of-annotation-errors.html>;
  BIRD, <https://bird-bench.github.io/>, and its evaluators,
  <https://github.com/AlibabaResearch/DAMO-ConvAI> (`bird/llm/src/evaluation.py`) and
  <https://github.com/bird-bench/mini_dev> (`evaluation/evaluation_ex.py`); Spider 2.0, <https://spider2-sql.github.io/> and its
  evaluator, <https://github.com/xlang-ai/Spider2> (`spider2-lite/evaluation_suite/evaluate.py`).
- inspect-ai: scoring workflow, <https://inspect.aisi.org.uk/scoring-workflow.html>; options,
  <https://inspect.aisi.org.uk/options.html>; scoring metrics,
  <https://inspect.aisi.org.uk/metrics.html>; handling errors,
  <https://inspect.aisi.org.uk/handling-errors.html>.
- LangSmith, manage datasets, <https://docs.langchain.com/langsmith/manage-datasets>; LangChain
  agentevals, <https://github.com/langchain-ai/agentevals>; Phoenix client source,
  <https://github.com/Arize-ai/phoenix> (`packages/phoenix-client`).
- Microsoft Foundry: general-purpose evaluators,
  <https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/general-purpose-evaluators>;
  agent evaluators,
  <https://learn.microsoft.com/en-us/azure/foundry/concepts/evaluation-evaluators/agent-evaluators>;
  ai-agent-evals action, <https://github.com/microsoft/ai-agent-evals>.
- Vertex AI, evaluate agents,
  <https://cloud.google.com/vertex-ai/generative-ai/docs/models/evaluation-agents>.
- DeepEval, metrics, <https://deepeval.com/docs/metrics-introduction>.
- promptfoo, command line, <https://www.promptfoo.dev/docs/usage/command-line/>.
- Braintrust, run experiments in CI/CD, <https://www.braintrust.dev/docs/evaluate/run-in-ci>.
- Langfuse, AI agent evaluation, <https://langfuse.com/resources/engineering/ai-agent-evaluation>,
  and LLM-as-a-judge, <https://langfuse.com/docs/evaluation/evaluation-methods/llm-as-a-judge>.
- OpenAI deprecations, <https://developers.openai.com/api/docs/deprecations>.
