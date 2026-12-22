---
last_checked: 2026-12-22
volatility: MONITOR (one vendor article and one research prototype; the design and the prototype can change at any commit)
sources:
  - https://x.com/DeepSeekHarness/status/2116857257245987236 (read 2026-12-22)
  - https://github.com/deepseek-ai/dsh-superagent-prototype/tree/6337fc823ce20251c8de8085948165c81aaa701e (commit of 2026-10-31, read 2026-12-22)
---

# Always-on, event-driven agents (the "Super-agent" design)

Re-check when DeepSeek publishes a follow-up to the article, when the prototype repository adds the
parts that it lacks (a watchdog, sharded routers), or by 2027-01-21.

What one lab says an agent needs when it runs all day, reacts to events from chat and code platforms
and works on many tasks at once. The page covers the article, mechanism by mechanism, and checks each
mechanism against the lab's public prototype. For anyone who designs an agent that is not tied to one
chat session.

**Evidence classes**, as in [the conventions](../CONVENTIONS.md): L is vendor or lab documentation;
M is a measured result. Bracketed ids resolve in
[`_evidence/2026-11-02.jsonl`](../_evidence/2026-11-02.jsonl). **Sources.** The article is a machine
translation of a Chinese post by the DeepSeek Harness team. The prototype is MIT-licensed code at one
commit. All of it is vendor material. This page found and read no independent test of any claim here.

## Key findings

**SA1. The article argues for a router and workers, not one session.** One long-lived router session
talks to people and dispatches. Isolated worker sessions do the tasks and never talk to people. Through
thread subscriptions, follow-up events reach their worker without a router decision; the router can
still see them. L [superagent-4, superagent-5, superagent-15].

**SA2. The experiment numbers are synthetic, and the article says they are indicative only.** In one simulated
test the router design finished tasks at p50 12.4 minutes and p95 15.7 minutes, and a single session
with a subagent tool was slower but read far fewer cached tokens. M, with the lab's own caveat [superagent-9,
superagent-10, superagent-55].

**SA3. The public prototype implements part of the design.** It has a router and workers, subscription
pass-through, a two-stage gate, preview cards with read pointers, background jobs and a durable queue.
It has no watchdog. The README says it is for reference only [superagent-27, superagent-48].

## 1. Status of the sources [as-of 2026-12-22]

- The article presents itself as a discussion of architecture, not a description of what DeepSeek
  Harness offers now [superagent-1]. It also says an internal instance built on the design runs
  continuously [superagent-34]. L.
- The prototype is a bundle for DeepSeek Harness, for one GitHub repository, with an optional chat
  source [superagent-49]. Its README calls it a research prototype for reference only and not an
  official product [superagent-48]. It says the code is not identical to the internal version, and
  that some article designs are not implemented [superagent-33]. L.
- The X post that carries the article is dated 2026-11-01
  (<https://x.com/DeepSeekHarness/status/2116857257245987236>, read 2026-12-22). The article text was
  read from the rendered page on x.com. A plain HTTP request for the same address returned no article
  text. L.
- The pinned commit is not on a branch of the prototype repository. On 2026-12-22 the main
  branch held one other commit with an identical file tree, and GitHub still served the pinned one by
  its id [superagent-53]. Links that use the pinned id can stop working. L.

## 2. Why one loop is not enough

- The article names four properties: continuous (one agent across chat and code comments), productive
  (parallel tasks, new input while work runs), proactive (acts on events, otherwise quiet) and
  persistent (always on, self-recovering) [superagent-2]. L.
- It states that a single ReAct loop cannot give all four, so the properties must come from the
  architecture around the loop [superagent-3]. This is the lab's claim. The article does not test a
  single loop on all four. L.
- Its motive is human attention. It says a person follows about 3 to 5 active sessions
  [superagent-2]. L.

## 3. Mechanisms [as-of 2026-12-22]

Each entry gives what the article says, then whether the prototype implements it.

### 3.1 Two levels: router and workers

- **Article.** The router is the global sequence point and memory. It does not run tasks. It can run
  without a shell tool, and a smaller model is usually fast and good enough for this role. Workers have
  isolated contexts and usually need the most capable models. Workers do not talk to people. Inside,
  one worker may use subagents or a whole team of agents [superagent-4, superagent-5, superagent-35].
  L.
- **Prototype: partly.** It has a main session (router) and one worker session per ticket. The router
  keeps the `bash` and `read` tools. The rule to avoid reading code is in the prompt only
  [superagent-6]. The worker lives in `src/executor/dsh.ts`. Workers run as the operator's own
  operating-system user (see §3.9). A worker can also post a short acknowledgement straight to a
  person's message, so the prototype does not keep every reply in the router [superagent-52].

### 3.2 Router batching

- **Article.** Triggers that arrive during one model turn merge into the next call. The article says
  that a larger batch adds little time per request compared with its size [superagent-7]. L.
- **Experiment.** Inference time, amortized over the routing decisions, was 6.4 s for each decision at the low
  test load and 1.6 s at the high one. The loads were about 1 and about 40 decision triggers a minute, with a
  real router model and mock workers. One request took 2.5 s on average with 1.0 trigger in a batch, and 3.9 s
  with 2.8; one decision can take several requests [superagent-8]. M, synthetic. The article calls all its results indicative only [superagent-9].
- **Prototype: yes.** A thread merges triggers that arrive during an evaluation into the next batch
  (`docs/001-domain.md` L43; also `docs/007-architecture.md` L93) [superagent-36, superagent-50].
  Relays that arrive during a turn reach the main session together at its next step
  (`docs/007-architecture.md` L42) [superagent-37].

### 3.3 Ablation of the two-level design

- **Setup.** About 300 messages and about 20 work requests per run, 5 runs per design. Coding work was
  simulated by a tool that only uses time, so the test measures scheduling and not task quality.
  A figure caption says that message intervals and work durations were scaled by 1/4, and model call
  times were not [superagent-10, superagent-55]. M, synthetic.
- **Results.** The router design: p50 12.4 min, p95 15.7 min. A single session with a subagent tool and
  a neutral prompt delegated in none of 5 runs, and p95 reached 29.5 min. With a prompt that favours
  delegation it delegated in 4 of 5 runs and was still slower [superagent-11].
- **Token cost.** The article says the router design trades tokens for time. Cache-read tokens per run,
  all sessions, were 23.2M for the router design, 6.1M for the single session with the neutral prompt
  (p50 20.4 min) and 10.8M with the delegation prompt (p50 13.8 min, p95 29.0 min) [superagent-55]. M,
  synthetic.
- **Pass-through.** Without it, completion time was about the same (p50 12.6 min, p95 15.5 min). The
  router made about 30% more decisions, and cache-read tokens rose from 23.2M to 31.8M (about 37%)
  [superagent-12]. M.
- **Reading.** The test shows that one prompt choice changed whether a single session delegated. It
  does not show how the designs compare on real tasks, with other models, or with other prompts.
- **Prototype.** Not applicable: the prototype ships no experiment code that this page checked.

### 3.4 Two-stage event filtering

- **Article.** Deterministic code first checks source, group and sender lists. Only candidates go to a
  model, which applies policies written as prompts. People can add or switch off a policy in plain
  words [superagent-13]. L.
- **Prototype: yes.** A gate (the `gate` method of the policy object, `src/policy.ts` L191) admits or
  rejects triggers [superagent-42]. An assessment then returns one verdict per enabled rule. Proactive
  work has three modes: off, observe (the default, where the agent only records what it would have
  accepted) and auto. Explicit requests work in every mode [superagent-14].

### 3.5 Subscriptions and pass-through

- **Article.** The router starts a worker for the first event of a thread, and the worker subscribes.
  Later events on that thread go straight to the worker by code. A worker can unsubscribe or hand an
  event back. A thread can have many workers and a worker many threads, so workers that share a thread
  see the same events and have a chance to spot and resolve conflicts without direct messages
  [superagent-15, superagent-16]. L.
- **Prototype: yes.** Subscription is many-to-many, and a person's message delivered through a subscription
  is not evaluated again (`docs/001-domain.md` L37) [superagent-38]. A worker can hand a trigger back with
  a reason (`handback`, `docs/007-architecture.md` L91). The trigger gets a fresh evaluation only if
  that ticket had decided it, and once no other ticket does [superagent-39].

### 3.6 Context as a cache

- **Article.** Inline puts likely-needed data in the window, starting from an id and a summary and
  adding neighbours (nearby messages, the replied-to message). Spill (the article's term) keeps content
  that is too long or rarely used outside the window and leaves a reference or summary, for example
  truncated text with a pointer. Chain of Recall follows ids across triggers, threads and worker
  sessions, one hop at a time, to recover an old task [superagent-17]. L.
- **Prototype: partly.** The prototype has preview cards with read pointers: a preview of at most 160
  characters with white space collapsed, the full length and a pointer (`src/app/cards.ts` L8-11)
  [superagent-18]. Text resources load in pages of 4000 characters by default. The general list default is 20
  entries; a ticket's assignments default to 3 and its inputs to 10. The maximum is 50 for all of them
  (`src/app/resources.ts` L87-89 and L256) [superagent-47]. The prototype does not use the word "spill". This
  page did not find a dedicated recall tool. The id graph is the cards and
  resource names.

### 3.7 Acting ahead

- **Article.** The agent may begin background work on an event while it is still unknown whether anyone
  will use the result. An example policy reproduces a reported issue and finds a fix, and says nothing
  unless the issue is confirmed and a simple fix exists. Results that are not useful are discarded
  [superagent-19]. L.
- **Prototype: partly.** Proactive acceptance exists, behind the rules and modes of §3.4. The default
  rule list has only two rules, "copy" and "visual" (`src/policy.ts` L63-64) [superagent-40]. This
  page found no rule that matches the article's reproduce-then-fix example.

### 3.8 Full-duplex loop and channel norms

- **Article.** Long calls become start and stop calls that return at once. Their result comes later as
  an event, so the session can take new input. The article, dated 2026-11-01, says DeepSeek Harness has
  this mechanism but it is off by default [superagent-20]. This page did not check whether that
  changed. IM replies are capped at 100 words, a rule the lab says it verified. Asynchronous channels
  such as pull requests get structured, dense text [superagent-23]. L.
- **Prototype: partly for the loop, yes for the cap.** The router and executor presets move a foreground
  shell command to the background after 5 seconds; the `standard` preset of worker subagents does so after
  60. Ordinary background work has 30 minutes after a turn. Then the prototype stops the remaining shell jobs
  and reports the ticket as waiting, while subagents may go on. At a handoff to a person the
  reverse holds: subagents stop, and shell jobs may continue outside that limit. A message from a person, or a
  status request, may use one worker slot over the configured maximum [superagent-21, superagent-22, superagent-43]. The prototype uses the
  host's job tools, not a start and stop pair. Code in `src/infra/text.ts` L12-14 rejects a Feishu reply over
  100 words (the check is applied in `src/app/outbox.ts` L29, to Feishu replies only)
  [superagent-24, superagent-51]. Acknowledgements are limited to 100 words on every channel
  (`src/app/tools/tool.ts` L15-17) [superagent-44].

### 3.9 Separation of compute, state and environment

- **Article.** The loop runs in stateless cloud containers. State lives in a database. Execution
  environments stay where they are, each endpoint with a daemon that holds no session state. They can be
  the user's own machines (BYOM, bring your own machine), cloud-hosted machines or environments created
  on demand [superagent-54]. The article says an Anthropic article takes a similar approach and lists the
  difference in target use [superagent-25]. L. This page did not read that Anthropic article.
- **Prototype: no for the cloud split.** It runs as a bundle on one host with a local SQLite store and
  state directory (`docs/007-architecture.md` L151) [superagent-41]. Both session presets run with
  full access as the operator's own user (`docs/006-deployment.md` L19) [superagent-32]. The documents
  say wrappers and directories are defaults, not a security boundary
  (`docs/003-execution.md` L80) [superagent-46].

### 3.10 Watchdog

- **Article.** An independent agent session, driven by scheduled messages, handles infrastructure
  failures. It also judges whether each worker makes progress or drifts, and maintainers can question it
  in natural language [superagent-26]. L.
- **Prototype: no.** A case-insensitive search of the repository at the pinned commit finds no
  mention [superagent-27]. The prototype has restart recovery instead (§3.11).

### 3.11 Reliability details seen only in the prototype

- A durable queue holds side effects. A command writes its row inside its transaction, and work runs
  after the commit. Failed items retry with exponential backoff [superagent-29]. The prototype
  saves each outgoing message before it sends it, and retries a failed send with a wait that starts at
  5 seconds and doubles to at most 300. Within one ticket and one conversation, an unsent message holds back
  the later ones. Its third counted failure in a row ends that hold, but the message itself stays in the
  queue and is retried. A deferral only moves the next attempt and does not count as a failure. The overview
  already shows the message as a problem after the first counted failure [superagent-45]. L.
- After a restart, an Assignment that was running ends as "host restarted". Its replacement gets a
  recovery note, which asks the worker to look at its directory, git history and GitHub first, so that
  it does not blindly repeat an outside action (`docs/003-execution.md` L146) [superagent-28]. L.
- The article does not describe these items. They are the prototype's own choices.

## 4. Open problems named by the article

The article lists: when to shard the router and how finely; long-term memory, which it calls the main
limit once the system runs for months; how to present tasks when sessions are hidden; how agents with
different permission boundaries should talk to each other; and security and privacy. It also leaves
open whether and how peer workers should talk directly [superagent-30, superagent-56]. On security it
warns that a compromised cloud loop could reach every connected endpoint, and that credentials should
be usable without being visible to the model [superagent-31]. L (these are the lab's statements of
unsolved problems, not forecasts).

## What the evidence supports (inference)

These points are this reference's reading of the findings above. They are not orders.

1. The measured support is thin. One synthetic comparison, with one workload and two prompts for the
   single session, backs the claim that a router design finishes sooner (§3.3), at a higher cache-read
   cost. The batching test (§3.2) measures the router alone. The sources read hold no independent test.
2. The mechanisms are separable. A gate with a model stage, thread subscriptions, preview cards with
   read pointers and a durable queue each appear in the prototype without the cloud split or a watchdog (§3).
3. A shell-capable router and a worker with full user rights rest on prompt rules and account defaults.
   The prototype's documents say that its wrappers and directories are not a security boundary, and
   point to a dedicated operating-system account for isolation (§3.1, §3.9).

## Limits and open questions

- One lab, one article, one prototype. The text is a machine translation, so a nuance can be lost.
- The article's experiments are synthetic and use simplified environments. The lab says so.
- The prototype is not the internal system. Claims about the internal instance rest on the article.
- This page did not run the prototype. "Implemented" means that its documents or code show it, at the
  commit named above.
- Open: whether a router needs a lighter model in practice, whether pass-through holds with many
  workers per thread, and whether a watchdog catches drift in real work. No source here answers them.

## Sources

Read 2026-11-02 and again 2026-12-22. Ids in brackets resolve in the evidence file.

- Article: DeepSeek Harness team, "Exploring Super-agent Design: Towards a More Autonomous Agent
  System", <https://x.com/DeepSeekHarness/status/2116857257245987236>. Machine translation of a
  Chinese post.
- Prototype: <https://github.com/deepseek-ai/dsh-superagent-prototype>, commit
  `6337fc823ce20251c8de8085948165c81aaa701e` (2026-10-31), MIT. Files cited by path resolve under
  `https://github.com/deepseek-ai/dsh-superagent-prototype/blob/6337fc823ce20251c8de8085948165c81aaa701e/`:
  `README.md`, `docs/001-domain.md`, `docs/002-authorization.md`, `docs/003-execution.md`,
  `docs/006-deployment.md`, `docs/007-architecture.md`, `src/policy.ts`, `src/app/cards.ts`,
  `src/app/resources.ts`, `src/infra/text.ts`, `src/executor/dsh.ts`, `src/app/outbox.ts`,
  `src/app/tools/tool.ts`, `src/app/tools/executor.ts`.
