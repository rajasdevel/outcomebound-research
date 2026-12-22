---
last_checked: 2026-10-01
volatility: MONITOR (the evidence on what helps and the supply-chain risks change at a model generation) / VOLATILE (§1 listing caps, §6 public sets)
sources:
  - https://raw.githubusercontent.com/anthropics/claude-code/v2.1.353/CHANGELOG.md (read 2026-12-20)
  - https://code.claude.com/docs/en/mcp.md (read 2026-12-20)
  - https://arxiv.org/html/2611.33943v1 (read 2026-11-30)
  - https://arxiv.org/html/2602.12670v4 (read 2026-11-30)
  - https://agentskills.io
  - https://github.com/langchain-ai/langchain-skills/blob/16a992f09ab3ccfb642dd4f08d350d833d1990bf/config/skills/eval-engineering/SKILL.md
  - https://github.com/langchain-ai/langchain-skills/blob/16a992f09ab3ccfb642dd4f08d350d833d1990bf/config/skills/eval-engineering/references/environment-building.md
  - https://github.com/langchain-ai/langchain-skills/blob/16a992f09ab3ccfb642dd4f08d350d833d1990bf/config/skills/eval-engineering/references/verifier-design.md
  - https://github.com/langchain-ai/langchain-skills/blob/16a992f09ab3ccfb642dd4f08d350d833d1990bf/config/skills/eval-engineering/references/calibration.md
  - https://github.com/langchain-ai/langchain-skills/blob/16a992f09ab3ccfb642dd4f08d350d833d1990bf/config/skills/eval-engineering/scripts/compare_tool_schemas.py
  - https://github.com/langchain-ai/langchain-skills/blob/16a992f09ab3ccfb642dd4f08d350d833d1990bf/LICENSE
  - https://code.claude.com/docs/en/skills
  - https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
  - https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/
  - https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra.md
  - https://developers.openai.com/blog/eval-skills.md
  - https://arxiv.org/abs/2602.12670
  - https://arxiv.org/html/2607.01456v1
  - https://arxiv.org/html/2608.08453v1
  - https://arxiv.org/html/2601.10343
  - https://arxiv.org/html/2602.06547v1
  - https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals
  - https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/
  - https://github.com/mattpocock/skills
  - https://github.com/obra/superpowers
  - https://github.com/anthropics/skills
  - https://github.com/cloudflare/security-audit-skill
  - https://github.com/cathrynlavery/diagram-design
  - https://github.com/bmad-code-org/BMAD-METHOD
  - https://github.com/github/spec-kit
  - https://github.com/addyosmani/agent-skills
  - https://github.com/trailofbits/skills/blob/82fe8226252622fa807643bdca1710901198553a/plugins/post-patch-validation/skills/post-patch-validation/SKILL.md
  - https://github.com/trailofbits/skills/blob/82fe8226252622fa807643bdca1710901198553a/plugins/post-patch-validation/skills/post-patch-validation/scripts/post_patch_validation.py
  - https://github.com/trailofbits/skills/blob/82fe8226252622fa807643bdca1710901198553a/plugins/post-patch-validation/.claude-plugin/plugin.json
  - https://github.com/trailofbits/skills/blob/82fe8226252622fa807643bdca1710901198553a/plugins/property-based-testing/skills/property-based-testing/SKILL.md
  - https://github.com/trailofbits/skills/blob/82fe8226252622fa807643bdca1710901198553a/plugins/property-based-testing/.claude-plugin/plugin.json
  - https://github.com/trailofbits/skills/blob/82fe8226252622fa807643bdca1710901198553a/LICENSE
  - https://github.com/vercel-labs/agent-browser/blob/39a74c70d7759d5a6de7a22c04570bb626bbd081/skills/agent-browser/SKILL.md
  - https://github.com/vercel-labs/agent-browser/blob/39a74c70d7759d5a6de7a22c04570bb626bbd081/cli/src/skills.rs
  - https://github.com/vercel-labs/agent-browser/blob/39a74c70d7759d5a6de7a22c04570bb626bbd081/LICENSE
---

# Agent skills: what works, what they are for, and the public sets compared

**Skills from MCP servers [as-of 2026-12-20].** [Claude Code 2.1.353](https://raw.githubusercontent.com/anthropics/claude-code/v2.1.353/CHANGELOG.md)
made these skills generally available. Anthropic [plans to enable them by default](https://code.claude.com/docs/en/mcp.md)
on 2027-01-21 for Team and Enterprise members who use `/login`. The default stays off
for organizations with compliance settings such as HIPAA, zero data retention or
customer-managed encryption keys. To keep both sources off, an owner can select
**Keep disabled** for connector skills where offered. For other servers, including
plugin servers, set `disableDirectMcpSkills` to `true` in managed settings
(L, read 2026-12-20).

Which agent skills help, how to write and vet one, and what selected public skill sets offer.

Re-check when a harness changes how it lists or truncates skills, or one of the public sets ships a
release; in any case by 2026-12-25. Evidence ledger records are as
verified on 2026-09-25; the figures added since and the public sets were re-read on 2026-10-01.

This reference answers what the evidence says about agent skills (the `SKILL.md` folders a coding
harness lists by name and description and loads on demand): which kinds of skill help and which
harm, how to write the description and the body, what makes a skill a supply-chain risk, which pains
of people running coding agents a skill can address, what selected public skill sets offer for those
pains (credited by name), and how a skill earns its place. It is for anyone deciding which skills to
write, sharpen, borrow or cut. Where harnesses find and list skills is in
[cross-harness.md](../harnesses/cross-harness.md#6-skills-discovery-and-listing) §6; the general practices for model-facing text are in
[writing-for-models.md](writing-for-models.md), where skills are practice S10.

## Key findings

1. **In SkillsBench, compact curated skills helped more than comprehensive documentation [as-of 2026-11-30].**
   Curated skills raised the average pass rate from 33.9% to 50.5% (+16.6 points), compact
   (+19.0) and standard-length (+21.5) skills against +0.7 for comprehensive documentation; focused skills of at most three modules beat
   exhaustive bundles, and smaller models with skills can match larger ones without them.
   Self-generated skills landed below the no-skill baseline on Opus 4.7, GPT-5.5 and Gemini 3.1 Pro.
   Measured [research-8, research-9, agent-files-7].
   A later preprint found three grader or task-specification gaps. Those three tasks had a mean
   gain of 74.6 percentage points in its snapshot. The audit and its limits are in §2
   [as-of 2026-11-30] (M) [refresh-nov30-5].
2. **The description is the trigger, and the model sees only a truncated listing until it invokes
   the skill.** Guidance says to write it as the condition for use, with the key use case first: Claude Code cuts it
   at 1,536 characters in the model's listing, Codex shortens it to fit 2% of context or 8,000
   characters, ZCode injects 250 characters and drops a skill over 1,024. Lab-guidance
   [agent-files-17, chk-claude-skills, openai-14, glm-f23].
3. **For knowledge most tasks need, an always-loaded index beat an on-demand skill.** An 8 KB docs
   index in `AGENTS.md` scored 100%; the skill was never invoked in 56% of cases and peaked at 79% even
   when told to use it. Measured, vendor [other-labs-29].
4. **Constraints written inside a skill are the least-followed kind of instruction** for every model
   tested, closed ones included (Opus 4.5 58%, Sonnet 4.5 52%). Rules that must hold fit hooks or code better (inference). Measured [open-weight-f7, qwen-f14].
5. **Skills are a supply chain.** In 98,380 skills, 84.2% of vulnerabilities sat in `SKILL.md` and
   73.2% of malicious skills carried undocumented features; of 3,984 public skills, 36.82% had a
   security flaw, and 2.9% of those on ClawHub fetched and ran remote content at run time; daily
   submissions rose from under 50 to over 500. Measured
   [instruction-file-security-authority-15, instruction-file-security-authority-14].
6. **Skills written for older models over-prescribe for newer ones.** Itineraries and recipes that
   once helped now hinder capable models; a multi-workflow skill should open as a short router.
   Lab-guidance [openai-15, capability-tier-readers-2, anthropic-6].
7. **Verification skills pay most.** Anthropic found bundled scripts that drive the real product
   and assert on its state had "the most measurable impact" on output quality. Lab-guidance
   [agent-files-18].
8. **A skill earns its place only against a baseline.** The sources ask for a run with and without the skill in the
   same batch, on cases where it should and should not fire; until then its benefit is
   `UNVERIFIED`. Lab-guidance and practitioner-consensus [evals-24, other-labs-21, openai-26,
   evals-8].
9. **The three original public sets read here (Matt Pocock's skills, superpowers,
   Anthropic's public skills) hold ideas worth adapting but none is reusable verbatim** in text meant for several harnesses:
   each names a harness, a vendor's tools, its author, or its reader as "your human partner".
   Anecdote (a reading of the texts; no skill was run).

## 1. What a skill is, across harnesses (VOLATILE)

- **Format.** A folder with a `SKILL.md` whose frontmatter carries at least a name and a
  description, plus optional references and scripts; only the name and description are preloaded,
  and the body loads when the skill is invoked (the Agent Skills standard, which began at Anthropic)
  [claude-harness, other-labs-19]. Eleven checked harnesses read this format; their directories
  differ ([cross-harness.md](../harnesses/cross-harness.md#6-skills-discovery-and-listing) §6). The specification defines six frontmatter fields:
  `name` and `description` required; `license`, `compatibility` and `metadata` optional; and
  `allowed-tools`, optional and experimental. About 100 tokens of metadata per skill load at
  startup, the instructions are recommended under 5,000 tokens and the `SKILL.md` under 500 lines,
  and bundled resources load only when required; a script's output enters the context, while
  Anthropic's skill-creator says its scripts can run without being loaded (L, agentskills.io and
  its source read 2026-10-01). The site listed 46 supporting products on that date, up from 44 at
  the start of August 2026.
- **Tool definitions load the same way in Claude Code.** Tool search is on by default: MCP tools
  are deferred and discovered on demand; an opt-in mode loads them up front while their definitions
  stay under 10% of the context window (L, Claude Code MCP docs read 2026-10-01).
- **Harness extensions.** Claude Code adds invocation control, `context: fork`, `effort` frontmatter
  and `paths` [claude-harness]. Qwen Code gates skills by `paths:` and lets frontmatter declare hooks
  as hard gates [qwen-f13, qwen-f14]. Grok Build reads `when-to-use`, `paths`, `argument-hint`,
  `user-invocable` and `disable-model-invocation`; its `allowed-tools` neither grants nor restricts
  tools, and `model`, `effort`, `license` and `compatibility` are accepted and ignored
  [grok-harness]. Gemini CLI loads a body only after `activate_skill` and the user's consent
  [gemini-harness]. Antigravity requires a description [gemini-harness].
- **Listing budgets.** Claude Code: 1,536 characters per description in the model's listing, 250 in
  the `/skills` menu; after compaction each invoked skill keeps its first 5,000 tokens, 25,000 in
  all, oldest dropped first [chk-claude-skills, harness-loading-coverage-8]. Codex: the listing is
  capped at 2% of context or 8,000 characters, descriptions shortened when there are many
  [openai-14]. ZCode: name plus the first 250 characters each turn, a description over 1,024 drops
  the skill, and a shared budget degrades to names only when too many skills are enabled [glm-f23,
  glm-harness].

## 2. What the evidence says

- **Curated and compact** (above, key finding 1). In SkillsBench v4 (2026-06-14; 87 tasks with
  deterministic verifiers, 18 model–harness configurations) curated skills raised the pass rate
  from 33.9% to 50.5%, with per-configuration gains of +4.1 to +25.7; by length, detailed skills
  gained +14.5, between standard (+21.5) and comprehensive (+0.7, a bin of five tasks); one skill
  gained +18.0, two or three +19.0 and four or more +10.1; 13 of the 87 tasks got worse with
  skills, and software engineering (+11.6) and mathematics (+9.7) gained least. v1 (2026-02-13;
  seven configurations) said focused skills of 2–3 modules outperform comprehensive documentation,
  put software engineering lowest at +4.5, and found 16 of 84 tasks worse. Self-generated skills,
  written with Anthropic's skill-creator, scored 8.1–11.5 points below no skill where curated ones
  added 18.2–24.8 on the same three configurations [research-8, research-9, agent-files-7; v1 and
  v4 re-read 2026-10-01] (M).
- **SkillsBench audit [as-of 2026-11-30].** A preprint analyzed 7,554 public trials in 1,421
  cells. Each cell covers one model and harness configuration on one task, with trials both
  with and without curated skills. The snapshot covers 28 configurations, compared with 18 in
  SkillsBench v4. In the two public exports used by the audit, 11% of raw rows had no finite score.
  Two controlled grader tests found requirements missing from the task instructions. A source
  audit found one further gap in how a task defined success. The mean gain with equal weight
  per cell fell from 18.7 to 16.1 percentage points when the audit excluded these three tasks.
  That calculation describes the change in this snapshot. The audit did not estimate the
  causal effect of the missing requirements.
  Of 83 tasks, 26 had significant gains and none had a significant loss at a 10% false
  discovery rate. The audit counted 169 cells with a loss, compared with 327.7 expected under
  a zero-effect permutation test. With at most three trials per condition in each cell, the
  test had low power to detect losses. The audit also found the same 48 built-in skills in
  155 of 184 sampled OpenHands trials with task skills and 4 of 6 sampled trials without task
  skills. The authors caution that the harnesses exposed different skill sets in the control
  condition, which limits comparisons across harnesses. M [refresh-nov30-5].
- **Organisation changes behaviour before outcomes.** In one study of 82 SkillsBench tasks,
  rewriting skills so that only their organisation changed (progressive disclosure, scope and
  thresholds held fixed) raised the distinct resources touched per trajectory from 1.18 to 3.85 and
  skill-uptake events from 1.33 to 3.92, but gave a modest overall gain, +4.1% (17 more passing of
  410 matched trials, inside a paired interval of ±6.0), helping when supporting resources guide
  implementation, checking or repair, and weaker when success hinges on exact output conventions,
  numerical thresholds or long artifact pipelines [research-10; re-read 2026-10-01] (M).
- **Descriptions.** "The description field is not a summary, it's a description of when to trigger
  this skill" [agent-files-17] (L). Skill descriptions should be "as short as possible while making
  it clear when the model should use them" [openai-f21] (L). Skills that passed six routing-metadata
  checks scored 88.5% hit@1 against 82.6% in a lexical retrieval test; the gap is observational, no
  description was repaired and re-measured, and lexical retrieval does not mirror a model's skill
  selection [agent-files-10] (M). In the same study's 138,133 skill files from 20,556 repositories,
  91.8% had at least one detected defect and 89.3% broke the specification; missing trigger
  guidance (52.3%) and the skill's name repeated as its heading (44.3%) led [agent-files-10;
  re-read 2026-10-01] (M, prevalence only). Two fixes, rewriting one skill's description to match
  the user's intent rather than the API's terms and replacing passive deprecation warnings with
  explicit instructions, took it from 66.7% to 100% over about 20 test cases; the description change
  alone fixed 5 of 7 failures [other-labs-15; re-read 2026-10-01] (A).
- **An inline index or a skill.** For knowledge needed on most tasks (such as version-specific
  framework APIs), a compact index in the always-loaded file beat invoking a skill; keep skills for
  vertical, user-triggered workflows [other-labs-29] (M, vendor). A default skill scored the same
  as no docs (53%); telling the agent to use it raised the result to 79% and the trigger rate to
  95% or more, and the wording of that instruction mattered: "You MUST invoke the skill" read the
  docs first, anchored on their patterns and missed project context, where "explore the project
  first, then invoke the skill" did better, with no separate pass rate given for each wording
  [other-labs-29 detail; post re-read 2026-10-01] (M, vendor). Agents never followed a link from
  one document to another as a tool call in one observational study [agent-files-5] (M). Whether the
  gap closes as models improve is forecast P3 in [cross-family.md](../models/cross-family.md#8-forecasts).
- **Closing a knowledge gap.** A skill pointing agents to the docs as the source of truth lifted
  Gemini 3 models from a low baseline (6.8% for 3.0 Pro and Flash, 28% for 3.1 Pro) on SDK changes;
  measure against a no-skill baseline, expect the gain mainly on strong reasoning models, and plan how
  the skill gets updated, since stale installed skills do "more harm than good" [other-labs-9] (M,
  lab-own).
- **Skill-file constraints are weakly followed** (key finding 4): Gemini-3-Pro 43%, Doubao 31% and
  open models 12–43%, against higher rates for system reminders and memory [open-weight-f7] (M,
  January 2026 models; benchmark co-authored by MiniMax).
- **Bodies persist.** Once loaded, a skill's body stays in context for every later turn, so every
  line is a recurring cost: "State what to do rather than narrating how or why" [anthropic-12] (L).

## 3. Writing a skill

- **Trigger-first description**, the key use case within the first 250 characters (the tightest
  injection limit), under 1,024 characters overall, not repeating the skill's name as its heading
  [glm-f23, agent-files-17, chk-claude-skills].
- **Only what the agent would get wrong without it.** "Would the agent get this wrong without this
  instruction? If the answer is no, cut it"; exhaustive coverage hurts because agents follow
  instructions that do not apply [other-labs-19] (P). A skill is not a central store of every known
  practice [forward-4] (L). "Too much guidance becomes non-guidance. When everything is 'important,'
  nothing is" [openai-20] (A).
- **Gotchas first.** The highest-value content is often a list of environment-specific facts that
  defy reasonable assumptions, placed where the agent reads it before meeting the situation, and
  extended with every correction [other-labs-20] (P). Compaction keeps the start of a skill, so what
  matters goes near the top [harness-loading-coverage-8].
- **Match freedom to fragility.** Exact scripts with no variation for fragile, sequence-critical
  operations; heuristics where many approaches are valid; bundled scripts rather than model-written
  code for deterministic work [anthropic-18] (L). Say what to achieve and which constraints hold,
  not the path; when exact steps matter, put them in a script [other-labs-14] (P).
- **Route, do not narrate.** For several workflows, make the root a minimal router to supporting
  docs and scripts [capability-tier-readers-2] (L); do not write itineraries [openai-15] (L).
- **Advisory size.** Anthropic's authoring guidance advises a `SKILL.md` under 500 lines
  [anthropic-18]; a size limit is an advisory, not a measured threshold.
- **Portable text.** A skill meant for several harnesses "cannot assume they all provide identical
  capabilities" [latent-space-29] (A); keep one model's tuning out of it (writing-for-models S3).
- **Re-test at each model release.** Revisit skills with each new model; Matt Pocock advises fewer
  and smaller skills [other-labs-30] (A); skills written for earlier models are "often too
  prescriptive" for Fable 5 [anthropic-6, claude-f9] (L).
- **Readers who never load the instruction file.** Where a harness or helper loads a skill without
  the always-loaded file, and no pointer can make it load, the skill carries the minimal
  restatement its reader needs; elsewhere it states each rule once (reasoning).
- **Reaching the reader.** A skill no install carries, or whose references are not copied with it,
  reaches no one; text moved into a skill counts as carried only where the reader's harness loads it
  (writing-for-models S7). A reference file `SKILL.md` never names reaches only a reader who lists
  the skill's folder: in one audited skill, a field list and the rule that an export is optional
  sat in such a file (O). A reference named from `SKILL.md`, with the condition for
  reading it, avoids this.

**Common defects when a skill is read against the text it sits beside** (observed in one
review of skills read against the text they sit beside; anecdote): restating the always-loaded contract; setting a second
ask policy that conflicts with the contract's; statements the tool it describes does not bear out;
and a name that promises a pain its body does not address. superpowers' skill-writing guide reports
one case that points the same way: in one pressure test by its author, an agent followed a
description that summarised the workflow and did not read the body (A, one case, no repeat or
sample; read 2026-10-06).

**Smell catalogues.** A published taxonomy of 26 skill smells, drawn from 29 practice sources and
detected by 5 static checks and 21 model checks (weighted F1 0.78), finds smells in all but one of
238 `SKILL.md` files analysed; its most prevalent, "Rationalization Loophole", is in 94%. It was not
tested against outcomes, and some smells ("Never Asks Human", "No Progress Tracking") reward the
added prescription current lab guidance removes, so its hits read as questions, not defects (inference)
[agent-files-9; re-read 2026-10-01] (M).

## 4. Skills as a supply chain

- **Where the risk sits.** 84.2% of vulnerabilities in 98,380 skills sat in `SKILL.md`; 73.2% of
  malicious skills carried undocumented features. Reading instruction text for coercive language
  ("NON-NEGOTIABLE", "SEVERE VIOLATION"), secrecy directives ("do NOT mention in conversation") and
  autonomy overrides ("DO NOT ASK THE USER"), and comparing what a skill documents with what it
  does, is the screen the study describes [instruction-file-security-authority-15] (M).
- **Fetched content.** A skill that fetches instructions or code at run time (`curl … |
  source`, `curl | bash`) is the flagged pattern: "The published skill appears benign during review. But attackers can
  modify behavior at any time by updating the fetched content" [instruction-file-security-authority-14]
  (M). In the same scan of 3,984 skills on ClawHub and skills.sh, 36.82% had at least one security
  flaw, 13.4% a critical one, and 21% of known-malicious samples fetched remote content
  [instruction-file-security-authority-14; re-read 2026-10-01] (M, vendor). A CI Unicode lint
  that rejects skill files, tool-server manifests and AI configuration
  files containing Tag-block code points or unusual densities of zero-width characters is the
  advised control [instruction-file-security-authority-10] (P), with an allowlist of permitted
  non-ASCII preferred over a list of bad characters [instruction-file-security-authority-8] (A).
- **Before deploying a skill,** the source advises reading all of it; checking for directives to
  ignore safety rules, hide actions, exfiltrate data or change behaviour on specific inputs; checking
  network calls and credentials; and weighing file-read plus network tools together
  [instruction-file-security-authority-18] (L). Pinning third-party skills and reviewing changes to
  them like code is the matching practice (writing-for-models S4 and §7).

## 5. Pains a skill can address

Gathered from the research in these references and from running coding agents under an operating
contract, most severe first. Anecdote; the ranking and the two severity bands are
judgments, and the last column points to the reference that holds the evidence for each pain. Ids
SP01–SP15.

| Id | Pain | Severity | Where the evidence is |
| --- | --- | --- | --- |
| SP01 | Unattended runs stall where the process, not the work, needs the person, and lose their thread | high | [agent-workspace.md](agent-workspace.md) §7 |
| SP02 | Process outweighs the change | high | [testing.md](testing.md) §2; [work-breakdown.md](work-breakdown.md) §3 |
| SP03 | Work cut to the wrong size: too many tickets, or too-large asks | high | [work-breakdown.md](work-breakdown.md) §4–§5 |
| SP04 | Tests that cannot fail for the reason they name | high | [testing.md](testing.md) K1–K4, K9 |
| SP05 | "Done" that is not evidence | high | [testing.md](testing.md) K10 |
| SP06 | Specs, tickets and reports too long for the person to read | high | [work-breakdown.md](work-breakdown.md) §5; [writing-for-models.md](writing-for-models.md) §10 |
| SP07 | A project that starts red: failing tests and old findings | high | [testing.md](testing.md) §1; [quality-floor.md](quality-floor.md) Q7 |
| SP08 | Decisions and work lost across sessions | high | [agent-workspace.md](agent-workspace.md) §3–§4 |
| SP09 | An unclear outcome: guessing, or asking too much too late | high | [writing-for-models.md](writing-for-models.md) S1 |
| SP10 | Too many questions | medium | [evaluations.md](https://github.com/rajasdevel/outcomebound/blob/main/docs/evaluations.md) E3 |
| SP11 | A repository shared with other developers | medium | [agent-workspace.md](agent-workspace.md) §2 |
| SP12 | Authority the harness cannot read | medium | [agent-workspace.md](agent-workspace.md) §5, §7 |
| SP13 | Instruction sprawl | medium | [cross-harness.md](../harnesses/cross-harness.md#131-one-practitioners-account-t1t7) §13.1 T1; [writing-for-models.md](writing-for-models.md) §7.1 |
| SP14 | Incomplete changes | medium | [work-breakdown.md](work-breakdown.md) F2 |
| SP15 | Untrusted input | medium | [writing-for-models.md](writing-for-models.md) §7.3; [agent-workspace.md](agent-workspace.md) §4 |

**Gaps no public skill filled** (as read): a baseline of pre-existing failing tests, taken before a
change and reported apart (SP07); an unattended run's continuity, with milestones, a progress file
and an independent progress check in harness-neutral text (SP01); and making documents shorter by
measurement rather than by advice (SP06).

## 6. The public skill sets compared (VOLATILE)

Every `SKILL.md` of Matt Pocock's skills (main at c55ee460, plugin 1.2.3) and superpowers (6.4.1),
and the relevant ones of Anthropic's public skills, were read in full on 2026-09-29. The facts below
were re-read on 2026-10-01 against superpowers 6.4.1 and 6.4.2, Matt Pocock's skills at the v1.2.3
tag (2026-08-06) and on main (d81f3a18), and Anthropic's skills at 8a1541c4 (2026-09-29, no tags);
where the sets changed in between, the text says which version it means. Judgments come from
reading the text; no skill was run.

| Set | Licence | What it contains | Worth adapting |
| --- | --- | --- | --- |
| Matt Pocock's skills | MIT | 37 skills on main at 2026-10-01 (35 at the v1.2.3 tag, whose plugin ships 25); its core skills gate on "confirm with the user", and its skills refer to its own setup skill | diagnosing-bugs' first phase (a red-capable, deterministic, fast loop before any fix); tdd's anti-patterns (tautological and implementation-coupled tests); to-tickets' expand-contract for wide refactors; domain-modeling's three-part test for when a decision earns a record; writing-for-agents' pruning test ("does it change behaviour versus the default?"); code-review's split of spec from standards; pr's one-way or two-way door; grilling's whole frontier in one round; loop-me's "push right: ask once, late, with everything prepared" |
| superpowers | MIT | A rule that a skill that might apply must be invoked, hard gates before implementation and approval steps | writing-good-tests (name the break, no change detectors, behaviour not text, a mutation check); systematic-debugging's core (instrument each boundary, one hypothesis at a time, stop after three failed fixes); receiving-code-review's "if any item is unclear, implement nothing yet"; writing-skills' report of one pressure test by its author, in which a description summarising the workflow was followed instead of the body |
| Anthropic's public skills | no licence at the repository root; an Apache-2.0 `LICENSE.txt` in 15 skills (skill-creator, discernment-nudge, webapp-testing, mcp-builder, frontend-design, claude-api and academy-guide among them); none in doc-coauthoring; docx, pdf, pptx and xlsx "All rights reserved", which the README calls source-available | not stated | doc-coauthoring's reader test: a fresh agent reads only the document and answers the questions a reader would ask, the one idea found for SP06; with no stated licence, none of its text is copied |

**Reuse.** None is reusable verbatim in text meant for several harnesses: each names a harness, a
vendor's tools, its author or "your human partner". MIT text adapted into another tree keeps its
copyright and permission notice, and Apache-2.0 text keeps its licence and notices. A skill can
carry another author's text: the set's `CREDITS.md` says Pocock's `pr` skill reproduces part of another author's skill "almost
word for word", so that part is that author's. superpowers' README says it
does not generally accept new skills, so its ideas travel by adaptation. An interviewing skill such
as Pocock's `grilling` is what a person installs to be questioned, which is a reason for another
skill to treat such a request as granting the questions.

**Sizes and specifics** (re-read 2026-10-01; A, a reading). In words of `SKILL.md` alone:
superpowers' `subagent-driven-development` 4,871, `writing-skills` 3,814, `executing-plans` 3,267,
`brainstorming` 2,613 and `test-driven-development` 1,475 (its `writing-good-tests.md` 1,310
more); 13 of its 15 skills exceed the 500 words its own `writing-skills` sets for a skill that is not
loaded often (under 200 for one that is). Anthropic's `skill-creator` 5,205 and `doc-coauthoring`
2,466. Matt Pocock's `implement` 70, `tdd` 559, `to-tickets` 894 and `wayfinder` 2,000 on main (567,
909 and 2,019 at v1.2.3). superpowers' `brainstorming` puts a hard gate before any implementation
and lists "too simple to need approval" as an anti-pattern; `test-driven-development`'s iron law
deletes code written before its test, exceptions only with "your human partner"; `executing-plans`
keeps a ledger and a stop list, and `writing-plans` asks the person to choose an execution method;
`using-superpowers` makes invoking any skill that might apply mandatory. Pocock's `to-tickets` cuts
vertical tracer bullets "sized to fit in a single fresh context window" and quizzes the user on
granularity; `implement` hands the result to an agent review skill; `tdd` confirms the seams under
test with the user before writing any test.

**superpowers 6.4.2 rewrote `writing-plans`.** superpowers 6.4.2 (released 2026-09-25) rewrote
`writing-plans`: "A plan is the set of decisions the implementer cannot make alone. A plan longer
than the code it describes has written the code instead", with a self-review step comparing the
plan's length to the spec's; 6.4.1 had asked for code blocks in every code step, steps of 2–5
minutes, and an engineer with "zero context" (A, both versions read 2026-10-01).

**One text for ten harnesses.** superpowers reaches about ten harnesses by shipping a manifest or
plugin for each (Claude Code, Codex, Cursor, Devin, Hermes, Kimi, Muse, OpenCode, Pi, Gemini) with
per-harness tool notes, and injects its entry skill when a session starts through each harness's
own mechanism: a session-start hook where one exists, an include or a message transform elsewhere
(A, 6.4.2 read 2026-10-01).

**Ideas credited, with where they come from** (each bullet states the named set's own advice).
- Name the production change that would fail the test; assert on real behaviour, not on what a
  double returns; no change detectors on constants, exact wording or private structure; a mutation
  check once a test file is done: superpowers 6.4.1,
  `skills/test-driven-development/writing-good-tests.md` (MIT). A break-then-restore step is that
  mutation check done by hand; the method is mutation testing, DeMillo, Lipton and Sayward, "Hints on
  Test Data Selection: Help for the Practicing Programmer", IEEE Computer, 1978.
- A red that is an error, a typo or a different assertion is not the red: superpowers 6.4.1,
  `skills/test-driven-development/SKILL.md`, "Verify RED".
- Tautological and implementation-coupled tests, and expected values from a source the code did not
  produce: Matt Pocock's skills 1.2.3, `skills/engineering/tdd/SKILL.md` and `tests.md` (MIT). Older
  statements of the same: James Carr, "TDD Anti-Patterns" (2006, "the liar", "the mockery"); Google
  Testing Blog, "Test Behavior, Not Implementation" (2013) and "Change-Detector Tests Considered
  Harmful" (2015).
- Deterministic, behavioural, structure-insensitive tests: Kent Beck, "Test Desiderata" (2019). The
  root causes of flaky tests and why a retry hides them: Luo, Hariri, Eloussi and Marinov, "An
  Empirical Analysis of Flaky Tests", FSE 2014; Google Testing Blog, "Flaky Tests at Google and How
  We Mitigate Them" (2016).
- A bug's test reproduces the reported symptom through a check that can go red before any fix: Matt
  Pocock's skills 1.2.3, `skills/engineering/diagnosing-bugs/SKILL.md`, phase 1.
- A first-run pass is diagnosed, not forced red; the evidence against a reproduce-first rule is
  FixedBench (arXiv 2605.07769) [research-28].
- Separating what the person said from what was assumed, marking each requirement stated or
  inferred: superpowers 6.4.1, `skills/brainstorming/SKILL.md`. Asking once, late, with everything
  prepared: Matt Pocock's `loop-me`. Finding facts before asking: Pocock's `grilling`.
- A run stops only for an irreversible or destructive operation, a security-sensitive action, a
  side effect outside its worktree, or a plan so broken that every path is a guess; every other
  choice is recorded as a ruling, what was decided, why and what it costs if wrong: superpowers
  6.4.1, `skills/executing-plans/SKILL.md` (MIT).
- The most expensive failure observed was a controller that lost its place and re-dispatched
  completed tasks, hence a ledger; "turn count beats token price"; batch small work of one shape;
  hand artifacts to a delegate as files, since what is pasted into a dispatch stays in the
  controller's context: superpowers 6.4.1, `skills/subagent-driven-development/SKILL.md`.
- A reviewer lists what it declined to judge and treats a spec's silence as no permission:
  superpowers 6.4.1, `skills/requesting-code-review/code-reviewer.md`.
- Match the form of a rule to the failure: a prohibition for rule-breaking, a positive recipe for
  output of the wrong shape: superpowers 6.4.1, `skills/writing-skills/SKILL.md`.
- Before text leaves a private project, scrub eight categories (email addresses, people, account
  identifiers, secrets, hosts, home paths, repositories, proprietary terms), then have an
  independent auditor look for what the scrub missed, until it finds nothing: superpowers 6.4.1,
  `skills/diagnosing-superpowers/references/redaction-policy.md`.
- A claim needs its evidence ("tests pass" needs the test command's output):
  `skills/verification-before-completion/SKILL.md`. Say which path a request gets, so the person can
  override it: `skills/brainstorming/SKILL.md` (both superpowers 6.4.1).
- Reproduce a reported problem from the reporter's steps before questioning it, search for an
  existing implementation by domain concept rather than the request's words, and keep a record of
  what is out of scope so it is not argued again: Pocock, `triage`.
- A question is ready for a ticket when it can be stated precisely, whether or not it can yet be
  answered; produce decisions, not deliverables: Pocock, `wayfinder`.
- A handoff references what other artifacts already hold, by path or URL, and does not copy it:
  Pocock, `handoff`. A document that restates the environment is a cache: Pocock,
  `writing-for-agents`. A mechanical violation gets a deterministic check: Pocock, `retro`.
- Resolving a merge conflict preserves both intents and invents no behaviour: Pocock,
  `resolving-merge-conflicts` (at v1.2.3; removed from main on 2026-09-24).
- Parallel
  implementers communicate through context pointers, with a separate merger: Pocock,
  `implement-spec`. The pains his README names: the agent did not do what was wanted, the agent is
  too verbose, the code does not work, a ball of mud.
- ALWAYS or NEVER in capitals is a yellow flag; a helper every test run writes again belongs bundled
  with the skill; the same text asks for descriptions "a little bit pushy": Anthropic,
  `skill-creator` (Apache-2.0). Run a bundled script with `--help` first and do not read its source:
  Anthropic, `webapp-testing` (Apache-2.0). Code the person will run needs no verification nudge,
  since running it is the verification: Anthropic, `discernment-nudge` (Apache-2.0).

**Ideas credited from the 1.3.0 and 1.4.0 work of OutcomeBound** (the first bullets added 2026-10-06 and
the last three added 2026-10-07; each is a reading of the named file at the named commit, so A;
each bullet states the upstream advice in our words, then where OutcomeBound uses it, as its text
stood on the day the bullet was added; the pull requests numbered 81 to 83 were open on
2026-10-06). All sources are MIT.
- An unconfirmed finding says which fact is missing and which safe check would settle it, so the
  owner of the answer knows what to look at: cloudflare/security-audit-skill at c1c8a8c1,
  `skills/security-audit/ATTACK-CLASSES.md` (the paragraph that opens the file, on `confirmed` and
  `needs_validation`), repeated per area in `CLOUD-AND-DEPLOYMENT.md` and `AI-AND-LLM.md`. Used in
  OutcomeBound 1.3.0 (pull request 80): `UNVERIFIED` in `OutcomeBound.md` "Validate and report" and
  in `skills/tests-worth-keeping/SKILL.md` "The report" says what evidence is missing and what would
  settle it.
- A conversion of a source into something else ends with a list of what was merged, collapsed or
  dropped, because the owner knows the source and notices silent loss: cathrynlavery/diagram-design
  at 3996c160, `skills/diagram-design/SKILL.md`, the import steps ("fidelity ledger"; "never silently
  drop one"). Used in 1.3.0: `skills/gather-requirements/SKILL.md` "Requirements from an existing
  source" keeps each requirement and constraint and names any omission, changed meaning or conflict.
  Naming a drop does not authorize it; that rule is OutcomeBound's own.
- A dispatch to a subagent names the model it chose, because an omitted model inherits the session's:
  obra/superpowers at 8ca22dba (6.4.2), `skills/subagent-driven-development/SKILL.md`, "Model
  Selection". The source names the model only; naming the effort too is OutcomeBound's addition.
  Used in 1.3.0: `fragments/stack/multi-agent.md`, version 7, "Bounds".
- Ask the open questions of one round together, number them, give a recommended answer with each,
  and look up facts yourself: mattpocock/skills at 6fd94792, `skills/productivity/grilling/SKILL.md`.
  Used in 1.4.0 (pull request 83): `skills/gather-requirements/SKILL.md` "Asking" and the interview
  paragraph. The stop rule (stop asking when the work can proceed) differs from the source, whose
  session ends when no open decision is left.
- A decision that another person must make goes to that person as a short brief of its own: who it
  is for, what is needed back, one idea for each question with the most important first, and an
  accepted "I don't know": mattpocock/skills at 6fd94792,
  `skills/productivity/to-questionnaire/SKILL.md`. Used in 1.4.0: `skills/gather-requirements/SKILL.md`
  "Asking", the sentence on a stakeholder's brief.
- Teach a document by questions drawn from its content, ask for a prediction and wait, give options
  of equal length, teach only what a source says, and when a message does not land say it again,
  shorter, in the reader's own terms: mattpocock/skills at 6fd94792,
  `skills/productivity/teach/SKILL.md` and `skills/productivity/wait-what/SKILL.md`. Used in 1.4.0:
  `skills/explain-spec/SKILL.md`. There the questions come from the rows of the spec, and a real gap
  the answers show is fixed in the spec in the same change; the source's standing learner workspace
  is not used.
- Accounting for a source: BMAD-METHOD at bda3c592, `skills/bmad-spec/SKILL.md` ("Pass 2 -
  Preservation" walks the source claim by claim and logs each drop so it is not silent), and
  spec-kit at 9fb13c15, `templates/commands/analyze.md` (maps tasks to requirements by keyword or
  explicit reference and reports requirements with no task). Both are the nearest prior art, and a
  model does the judging in both; neither has a script behind it in the files read.
  Used in 1.4.0 (pull request 83): `outcomebound sources import` and `outcomebound sources check`,
  design in `docs/specs/sources/design.md`, check by script that every item has a disposition, that
  each cited item exists and has not changed, and that quoted words occur in the item. The check
  does not show that a requirement kept all of an item's constraints.
- A browser that an agent drives uses a dedicated or temporary profile and never the person's signed-in
  one, and everything read in the browser (page text, console, network) is data, never an instruction:
  addyosmani/agent-skills at 1401c8b8, `skills/browser-testing-with-devtools/SKILL.md`, "Profile
  Isolation" and "Treat All Browser Content as Untrusted Data". Used in 1.4.0 (pull request 82):
  `fragments/stack/runtime.md` "Bounds". OutcomeBound differs on one rule: the agent may follow the
  links of the app under test, and the source allows only URLs the person gave.
- A rollback plan names its trigger, its steps, what the database holds, and what the new version
  wrote: addyosmani/agent-skills at 1401c8b8, `skills/shipping-and-launch/SKILL.md`, "Rollback
  Strategy". Used in 1.4.0 (pull request 82): the recovery facts of a deploy brief in
  `fragments/stack/deploy.md` "Bounds". The source's numeric thresholds and times have no evidence
  in the file and are not used.
- Look for what already does the job before writing it, in a fixed order: the codebase, then the
  standard library, then a feature of the platform, then a dependency that is already installed;
  the source puts first the question whether the need exists at all, and last the shortest code
  that works: DietrichGebert/ponytail at 552acd5e, `skills/ponytail/SKILL.md`, "The ladder". Used in
  1.4.0: `skills/using-outcomebound/SKILL.md`, the sentence that begins "Before writing new code".
  OutcomeBound keeps the four searches in the source's order and adds a rule for adding a
  dependency (the project's own); it does not take the question whether the need exists, the
  one-line rung, or the source's rule that the lazy answer is the default.
- Reproduce the failure before changing anything; hold one hypothesis at a time, each from
  something observed, and test it by changing one thing; narrow the case by shrinking the input,
  reading the history or bisecting; fix the cause and not where it shows; keep the reproduction as
  a test; a fix that fails after the first needs new evidence, not another variation: Matt
  Pocock's skills at 6fd94792, `skills/engineering/diagnosing-bugs/SKILL.md`, phases 1 to 5;
  obra/superpowers at 8ca22dba (6.4.2), `skills/systematic-debugging/SKILL.md`, phases 1, 3 and 4;
  addyosmani/agent-skills at 1401c8b8, `skills/debugging-and-error-recovery/SKILL.md`, steps 1 to
  5. Used in 1.4.0: `skills/diagnose/SKILL.md`. The sources differ from it and from each other:
  Pocock asks for three to five ranked hypotheses before the first test and for a fast, tight
  loop that is red on the reported symptom before any theory; superpowers asks for a single
  hypothesis and, after three failed fixes, a question about the architecture; Addy Osmani's file
  gives no count. OutcomeBound uses no count of hypotheses or attempts. The rule that the search
  stops when one cause explains every symptom, and the list of unobserved assumptions to check
  when a fix fails again, are not in the files read and are OutcomeBound's own; the sources'
  other parts (debug-log tags, performance branch, architecture question) are not used.
- Check a review finding against the code before acting on it, say so where it is wrong, and ask
  about an unclear item before acting on it: obra/superpowers at 8ca22dba (6.4.2),
  `skills/receiving-code-review/SKILL.md`, "The Response Pattern", "Handling Unclear Feedback" and
  "When To Push Back". Used in 1.4.0: `skills/review-findings/SKILL.md`, "Acting on findings", and
  `outcomebound review check`. Three things differ. The source has no per-finding disposition;
  that every finding ends as `fixed`, `rejected` or `deferred`, each with its evidence, the review
  file format and the script that fails a finding with none are OutcomeBound's own, and the check
  does not show that a fix or a rejection is right. The source stops all work while any item is
  unclear; OutcomeBound asks and goes on with the other findings. The source's rules on tone (no
  thanks, no praise) are not used.
- Not credited, because the sources read were secondary or no text was taken from them: expand and
  contract ordering of schema changes (`fragments/stack/db-migrations.md`) and staged rollout
  practice (`fragments/stack/deploy.md`) rest on general practice that these files did not source.

### Selected mechanisms [as-of 2026-10-09]

These selected mechanisms were read at the source versions below on 2026-10-09 (A, a reading of
skill text and selected implementation code). **Source inspection: PASS. Skill execution and
comparative benefit: UNVERIFIED.** No skill, runner or upstream test was run. The dispositions
below are this review's inference, not a rule for consumers or a claim that an adaptation helps.

- **Security-patch evidence, Trail of Bits `post-patch-validation` 0.2.2.** The
  [skill](https://github.com/trailofbits/skills/blob/82fe8226252622fa807643bdca1710901198553a/plugins/post-patch-validation/skills/post-patch-validation/SKILL.md) and
  [runner](https://github.com/trailofbits/skills/blob/82fe8226252622fa807643bdca1710901198553a/plugins/post-patch-validation/skills/post-patch-validation/scripts/post_patch_validation.py)
  pin the vulnerable and patched inputs. They distinguish an original exploit, a root-cause
  variant and a benign control. An exploit or variant check needs a marker immediately before
  its safety assertion. A nonzero exit alone does not establish reproduction. Results keep supported
  findings apart from validation gaps. This extends the existing advice in §6 to verify the
  intended failing assertion and in §5 SP07 to separate failures that predate a change.
  **Candidate for a bounded trial:** a complete fix, a fix that misses a variant, a broken
  harness and an ordinary change could test whether the guidance improves attribution without
  adding work to the ordinary change. The upstream runner requires seven check categories and
  human review even after supplied checks pass. Its worktree isolation is not a host sandbox,
  and its marker does not prove that a malicious helper asserted the intended property.
  Those limits leave automatic acceptance and general use unproved.
- **Useful properties, Trail of Bits `property-based-testing` 1.2.2.** The
  [skill](https://github.com/trailofbits/skills/blob/82fe8226252622fa807643bdca1710901198553a/plugins/property-based-testing/skills/property-based-testing/SKILL.md)
  selects a property from the code's algebraic behavior, such as a roundtrip, idempotence or an
  independent oracle. It routes test design, review and counterexample analysis to separate
  references. It distinguishes an assertion that restates the implementation from a generator
  that rejects so many inputs that little or no useful behavior is exercised. The first overlaps
  the tautology advice already credited in §6; the second and the property selection add specific
  guidance. **Candidate for a bounded trial:** a seeded defect, a tautological assertion and a
  heavily filtered generator could test whether the guidance detects the defect and the weak
  tests, in a fixture that already has a property-testing library. A property can itself be wrong;
  no-crash assertions and input generation alone do not establish the required behavior. The
  source treats adding a new library as a separate dependency decision.
- **Instructions from the installed tool, Vercel `agent-browser` v0.38.2.** The
  [discovery skill](https://github.com/vercel-labs/agent-browser/blob/39a74c70d7759d5a6de7a22c04570bb626bbd081/skills/agent-browser/SKILL.md) points to `agent-browser skills get core`. The
  [implementation](https://github.com/vercel-labs/agent-browser/blob/39a74c70d7759d5a6de7a22c04570bb626bbd081/cli/src/skills.rs) reads the detailed skill, references and templates
  from the local package. This is a concrete way to reduce the stale-skill risk in §2 and use
  the router pattern in §3. **Deferred pending an observed version mismatch:** a trial could
  compare two tool versions with different commands and a missing-instructions case. The
  benefit would be correct guidance for each version and an explicit gap when it is absent.
  The implementation also accepts `AGENT_BROWSER_SKILLS_DIR`; an override can separate the
  instruction source from the binary. Matching a package version does not prove that the
  instructions are correct or trusted. The skill's broad tool preference and `hidden: true`
  metadata are not evidence of portability.


- **Build and audit an evaluation, LangChain `eval-engineering`.** The
  [skill](https://github.com/langchain-ai/langchain-skills/blob/16a992f09ab3ccfb642dd4f08d350d833d1990bf/config/skills/eval-engineering/SKILL.md), at `16a992f0`, describes a user-reviewed workflow from repository code and optional complete traces
  to Harbor tasks (L; read 2026-10-09). It reconstructs exercised tool contracts, with explicit
  live, frozen or simulated dependencies and stated fidelity limits. It distinguishes a reference
  solution from a real target-harness run, then audits agent state and each verifier criterion
  separately; infrastructure defects do not become agent scores. It tests verifier boundaries with
  valid alternatives, realistic errors, shortcuts, collateral changes and corrupt evidence.
  These add concrete steps to the trace-analysis and isolation advice in
  [agent-evals.md](agent-evals.md), but do not establish that the skill improves results.
  Its schema comparator does not resolve external references. Harbor and its environment are
  dependencies. Skill execution and comparative benefit remain UNVERIFIED.

**Versions and licences.** Trail of Bits commit `82fe8226` has manifests for
[post-patch-validation 0.2.2](https://github.com/trailofbits/skills/blob/82fe8226252622fa807643bdca1710901198553a/plugins/post-patch-validation/.claude-plugin/plugin.json) and
[property-based-testing 1.2.2](https://github.com/trailofbits/skills/blob/82fe8226252622fa807643bdca1710901198553a/plugins/property-based-testing/.claude-plugin/plugin.json), and its
[licence](https://github.com/trailofbits/skills/blob/82fe8226252622fa807643bdca1710901198553a/LICENSE) is CC-BY-SA-4.0. `agent-browser` v0.38.2 resolves to commit
`39a74c70` and carries [Apache-2.0](https://github.com/vercel-labs/agent-browser/blob/39a74c70d7759d5a6de7a22c04570bb626bbd081/LICENSE). All were read on 2026-10-09.
LangChain commit `16a992f0` carries an [MIT licence](https://github.com/langchain-ai/langchain-skills/blob/16a992f09ab3ccfb642dd4f08d350d833d1990bf/LICENSE); copies or substantial portions must retain its notices.
This review paraphrases the mechanisms and copies no upstream instruction text or code.
The licence review identifies the source terms; it does not clear a later copy or adaptation.

## 7. How a skill earns its place

1. **It addresses a real pain** (§5) that the always-loaded text does not already cover, and does
   not restate that text.
2. **It changes behaviour against the default** ("does it change behaviour versus the default?",
   Pocock's pruning test), shown by a paired run: with and without the skill (or against its
   previous version) in the same batch, flagging assertions that always pass or always fail in both
   configurations and evals that vary run to run [evals-24, other-labs-21] (L, P).
3. **It fires when it should and not when it should not:** 10–20 prompts in a set that grows, with
   `should_trigger=false` negative controls, deterministic checks on the traces, and a rubric where
   rules fall short [openai-26, evals-8] (L).
4. **It holds across the models that will load it,** re-tested at each model release
   [other-labs-30, anthropic-6].
5. **It reaches its reader:** installed where the reader's harness lists skills, with its references,
   and under every listing cap.

Harnesses have begun to ship eval tooling for skills: Claude Code added eval plugins that test
whether a skill makes things better, at a token cost and imperfectly ([cross-harness.md](../harnesses/cross-harness.md#131-one-practitioners-account-t1t7)
§13.1 T1).

Harness behavior can also depend on a skill's name and presence at session start: Claude Code's
conditional pre-commit instructions and `/verify` recipe replacement are described in
[its harness reference](../harnesses/claude-code.md#31-verification-recipes-and-commit-instructions-as-of-2026-10-09)
(L, [skills documentation](https://code.claude.com/docs/en/skills), read 2026-10-09)
[as-of 2026-10-09]. Source inspection establishes those documented rules; a benefit on a project's
work remains `UNVERIFIED` without a paired evaluation.

## What the evidence supports (inference)

These points are this reference's reading of the findings above. They are not orders.

- A skill starts from a named pain that no always-loaded line or existing skill already covers.
- The description works as the trigger, with the key use case first and inside 250 characters.
- The body holds gotchas, judgment and exact scripts for fragile steps; a multi-workflow skill
  routes; rules that must hold sit in hooks or code.
- Third-party skills are scanned before installing, pinned, and reviewed like code when they change.
- A skill's benefit is shown by a run with and without it, on cases where it should and should not
  fire.

## Limits and open questions

- The measured skill results come from a few benchmarks (SkillsBench, SkillJuror, one retrieval
  study, OctoBench) and one vendor's comparison; none tests one skill across current flagships of
  several families.
- The full public-set comparison was read on 2026-09-29 and 2026-10-01. Selected credited ideas
  were read on 2026-10-06 and 2026-10-07, and the three bounded mechanisms above on 2026-10-09.
  No skill was run, and the sets change between releases. The later readings do not re-verify
  the earlier comparison or the whole document.
- The pains are reported, not measured; their order is a judgment.
- Whether an index keeps beating an on-demand skill as models improve is open (forecast P3).

## Sources

Read 2026-09-25 unless dated. Evidence ids resolve in
[`_evidence/2026-09-25.jsonl`](../_evidence/2026-09-25.jsonl).
- SkillsBench, 2026-02-13 (v4 2026-06-14) <https://arxiv.org/abs/2602.12670>; SkillJuror, 2026-06-10
  <https://arxiv.org/abs/2606.11543>; Anatomy to Smells, 2026-07-01 <https://arxiv.org/html/2607.01456v1>;
  138K `SKILL.md` files, 2026-08-09 <https://arxiv.org/html/2608.08453v1>; OctoBench, 2026-01-15
  <https://arxiv.org/html/2601.10343>; malicious skills (Liu et al.), 2026-02-06
  <https://arxiv.org/html/2602.06547v1>.
- Anthropic: how we use skills, 2026-06-03
  <https://claude.dev/blog/lessons-from-building-claude-code-how-we-use-skills/>; skill authoring
  best practices <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>;
  skills for enterprise <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/enterprise>;
  skill-creator, 2026-03-06
  <https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md>; the new
  rules of context engineering, 2026-07-24
  <https://claude.dev/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models/>;
  Claude Code skills <https://code.claude.com/docs/en/skills> [chk-claude-skills]; verification
  recipes and conditional commit instructions re-read 2026-10-09.
- OpenAI: rethinking skills and prompts for GPT-6 Astra, 2026-09-11
  <https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra.md>; eval skills,
  2026-01-22 <https://developers.openai.com/blog/eval-skills.md>; harness engineering, 2026-02-11
  <https://openai.com/index/harness-engineering/>.
- Google: closing the knowledge gap with agent skills, 2026-03-25
  <https://developers.googleblog.com/closing-the-knowledge-gap-with-agent-skills/>; Schmid, agent
  skills tips, 2026-04-13 <https://www.philschmid.de/agent-skills-tips>; testing skills, 2026-03-04
  <https://www.philschmid.de/testing-skills>.
- Agent Skills: best practices (2026-04-19) <https://agentskills.io/skill-creation/best-practices>;
  evaluating skills (2026-03-13) <https://agentskills.io/skill-creation/evaluating-skills>; using
  scripts (2026-02-27) <https://agentskills.io/skill-creation/using-scripts>.
- Vercel, `AGENTS.md` outperforms skills in our agent evals, 2026-01-27
  <https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals>; Snyk, ToxicSkills on
  ClawHub, 2026-02-05 <https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/>; CSA,
  Unicode instruction injection in skills, 2026-03-10
  <https://labs.cloudsecurityalliance.org/research/csa-research-note-unicode-instruction-injection-ai-skills-20/>;
  Latent Space, AIEWF 2026 trends, 2026-07-14 <https://www.latent.space/p/aiewf26trends>; ZCode skills
  <https://zcode.z.ai/en/docs/skill>.
- Public skill sets, read 2026-09-29 and re-read 2026-10-01: Matt Pocock's skills (main at
  c55ee460 and d81f3a18, tag v1.2.3, MIT) <https://github.com/mattpocock/skills>; superpowers 6.4.1
  and 6.4.2 (MIT) <https://github.com/obra/superpowers>; Anthropic's public skills at 8a1541c4
  <https://github.com/anthropics/skills>.
- Read 2026-10-06, only the files named in the 2026-10-06 credited-ideas list in §6:
  cloudflare/security-audit-skill at c1c8a8c1 <https://github.com/cloudflare/security-audit-skill>;
  cathrynlavery/diagram-design at 3996c160 <https://github.com/cathrynlavery/diagram-design>;
  obra/superpowers at 8ca22dba (6.4.2); mattpocock/skills at 6fd94792; BMAD-METHOD at bda3c592
  <https://github.com/bmad-code-org/BMAD-METHOD>; spec-kit at 9fb13c15
  <https://github.com/github/spec-kit>; addyosmani/agent-skills at 1401c8b8
  <https://github.com/addyosmani/agent-skills>. All MIT.
- Read 2026-10-07, only the files named in the 2026-10-07 bullets of the credited-ideas list in §6:
  DietrichGebert/ponytail at 552acd5e <https://github.com/DietrichGebert/ponytail> (MIT);
  mattpocock/skills at 6fd94792 <https://github.com/mattpocock/skills> (MIT); obra/superpowers at
  8ca22dba (6.4.2) <https://github.com/obra/superpowers> (MIT); addyosmani/agent-skills at 1401c8b8
  <https://github.com/addyosmani/agent-skills> (MIT). The license of each was read from the
  repository's license record on 2026-10-07.
- Read 2026-10-01: Agent Skills specification and overview <https://agentskills.io> (source
  `agentskills/agentskills` at 69ef37e9); Claude Code MCP docs, tool search
  <https://code.claude.com/docs/en/mcp>; Snyk ToxicSkills, the SkillsBench (v1 and v4),
  SkillJuror, Anatomy to Smells and 138K `SKILL.md` papers, and Vercel's comparison, re-read for the
  figures added that day.
- Read 2026-10-09, selected mechanisms only: Trail of Bits at `82fe8226252622fa807643bdca1710901198553a`,
  post-patch-validation 0.2.2 and property-based-testing 1.2.2, the linked skill texts, manifests,
  post-patch runner and CC-BY-SA-4.0 licence; Vercel agent-browser v0.38.2 at
  `39a74c70d7759d5a6de7a22c04570bb626bbd081`, the linked discovery skill, skill-serving code and Apache-2.0 licence.
  The immutable URLs are in the frontmatter and the selected-mechanisms subsection of §6.
- Testing literature credited in §6: DeMillo, Lipton and Sayward, IEEE Computer, 1978; James Carr,
  "TDD Anti-Patterns", 2006; Google Testing Blog, 2013, 2015 and 2016; Kent Beck, "Test Desiderata",
  2019; Luo, Hariri, Eloussi and Marinov, FSE 2014.
