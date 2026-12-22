---
last_checked: 2026-12-22
volatility: STABLE (established statistical mechanisms; transfer to a new model or task needs new evidence)
sources:
  - https://papers.nips.cc/paper_files/paper/2017/file/4a8423d5e91fda00bb7e46540e2b0cf1-Paper.pdf
  - https://arxiv.org/html/1506.02629v2
  - https://proceedings.mlr.press/v119/perdomo20a.html
  - https://www.cs.cornell.edu/home/kleinber/kdd17-selective.pdf
  - https://arxiv.org/html/2408.03314v1
  - https://arxiv.org/html/2507.14417v2
---

# Research gaps: selective decisions, evaluation reuse and feedback

Four established mechanisms that can change a decision about an agent system, and the evidence
that is missing before they carry over to current ones. They connect
[evaluation](agent-evals.md), [decision models](decision-models.md),
[cost](cost-optimization.md) and [memory](agent-memory.md).

All sources were read on 2026-12-22 [as-of 2026-12-22]. Some findings are in the body of a paper and not
in its abstract: section 5 of the holdout paper has the synthetic experiment, section 3.2 and appendix C
of the test-time compute paper have the difficulty estimate and its cost, and sections 3 and 4 of the
inverse scaling paper have the two setups. **M** marks a study with experiments or a
stated theorem. **Inference** marks a decision implication drawn here. No experiment was run for
this page; transfer to current models is UNVERIFIED.

## 1. Abstention changes the population that a score describes

[Selective Classification for Deep Neural Networks](https://papers.nips.cc/paper_files/paper/2017/file/4a8423d5e91fda00bb7e46540e2b0cf1-Paper.pdf)
(NeurIPS 2017) evaluates a classifier together with a rejection rule. *Coverage* is the share of
inputs it answers; *selective risk* is its loss on that share. It tests on CIFAR and ImageNet, and
its risk bound assumes independent samples from one distribution (M). It gives no guarantee for
shifting agent traffic.

**Implication (inference).** A confidence threshold has two outputs to report: answered over all
eligible cases, and wrong over answered. With nothing answered the second is undefined, not zero.
The cost and outcome of deferred cases belong in the policy result. Calibrated probabilities alone
do not show that a useful low-risk region exists. See
[calibration](decision-models.md#2-confidence-and-calibration-stable).

## 2. A held-out set can become development data through its scores

[Generalization in Adaptive Data Analysis and Holdout Reuse](https://arxiv.org/html/1506.02629v2)
(Dwork and others, 2015) shows that choosing later hypotheses from earlier holdout results makes
them depend on the holdout, which can then overfit. It gives a reusable-holdout algorithm with
formal conditions and a synthetic experiment (M).

**Implication (inference).** Repeated prompt, memory, router or judge changes selected on one
suite can fit that suite even when its examples never enter training. Scores used to choose a
change are development evidence; a frozen candidate on fresh tasks is different evidence.
Repeated runs on the same tasks estimate run variation, not selection bias. Record the candidates
tried and the feedback seen. The
[paired comparison method](agent-evals.md#3-statistics-passk-standard-errors-paired-comparisons)
handles sampling noise, a separate threat. The paper sets no universal safe number of reuses.

## 3. A policy can change the outcomes and which labels exist

[Performative Prediction](https://proceedings.mlr.press/v119/perdomo20a.html) (ICML 2020) studies
predictions whose use changes the outcome they predict, and gives conditions under which
retraining converges to a stable point (M). It does not show that retraining repairs drift in
general.

[The Selective Labels Problem](https://www.cs.cornell.edu/home/kleinber/kdd17-selective.pdf)
(KDD 2017) studies another problem: an earlier decision determines which outcomes are observed, so
evaluation on the observed subset can mislead. Its method uses differences between decision
makers, and it is tested on synthetic and real data (M). It is not a general fix for missing
labels.

**Implication (inference).** A router that answers easy cases and defers the rest collects labels
mostly on what it chose, and tuning on them can keep its blind spots:

```mermaid
flowchart TD
    A[Requests] --> B{Router at a fixed version}
    B -->|Answer| C[Check answer, keep label]
    B -->|Defer| D[No label]
    C --> E[Tune router on observed labels]
    E --> B
    A -. Independent sample .-> H[Reference labels on both routes]
```

Logs with policy version, options, choice, outcome and label availability support an audit. An
independent labelled sample can show decision correctness where a reference answer exists. It
cannot show an unobserved counterfactual outcome; that needs an experimental or causal design with
stated assumptions.

## 4. More inference has a strategy cost and can lower accuracy

[Scaling LLM Test-Time Compute Optimally](https://arxiv.org/html/2408.03314v1) (2024) compares
verifier-guided search with revision on MATH using fine-tuned PaLM 2 models. The better strategy
depends on how hard the question is for the base model. That difficulty is estimated from 2,048
samples per question, and the experiments do not count this cost (M). It is evidence for
conditional allocation, not a demonstrated production saving.

[Inverse Scaling in Test-Time Compute](https://arxiv.org/html/2507.14417v2) (TMLR, December 2025)
builds tasks, such as counting with distractors, on which longer reasoning lowers accuracy in
models of 2025. It runs both set budgets and naturally longer responses. Several task and model
pairs stay flat or improve (M). The natural-length comparison alone would not show that length
causes the loss (inference). It gives no general rule to lower effort.

**Implication (inference).** Compare complete policies at several budgets: one longer response,
several samples with selection, revision, or escalation. Count difficulty estimation, failed
attempts and verification, and measure added accepted outcomes per added cost
([cost-optimization.md](cost-optimization.md)).

## Ranked remaining gaps

Proposed checks, not results or required process. The order is by the chance that the missing
evidence changes a system choice (inference).

| Priority | Gap | Evidence that would close it |
| --- | --- | --- |
| 1 | Useful abstention on current traffic | A frozen policy, independent labels, risk and coverage with uncertainty, and outcomes and costs for answered and deferred cases |
| 2 | Improvement that survives suite reuse | The selected candidate on fresh tasks, with the selection history; repeated seeds do not close this |
| 3 | Learning from labels that earlier routes selected | Evaluation beyond the chosen subset; a causal claim also needs an identified intervention effect |
| 4 | Online compute allocation after all overhead | Matched complete-policy budgets on current models, with difficulty estimation and selector errors counted |
| 5 | Evidence after a route or version changes | The same labelled evaluation on the changed route, with serving identity and fallback counts |

Check this page again when a primary study tests these mechanisms on current agent workloads.
