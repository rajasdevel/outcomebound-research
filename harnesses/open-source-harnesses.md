---
last_checked: 2026-12-22
volatility: VOLATILE (projects are archived, forked and rebuilt)
sources:
  - https://raw.githubusercontent.com/RooCodeInc/Roo-Code/main/README.md (read 2026-12-22)
  - https://raw.githubusercontent.com/Zoo-Code-Org/Zoo-Code/main/README.md (read 2026-12-22)
  - https://raw.githubusercontent.com/Kilo-Org/kilocode/main/README.md (read 2026-12-22)
  - https://blog.kilo.ai/p/thank-you-roo (read 2026-12-22)
  - https://raw.githubusercontent.com/MoonshotAI/kimi-cli/main/README.md (read 2026-12-22)
  - https://raw.githubusercontent.com/continuedev/continue/main/README.md (read 2026-12-22)
  - https://raw.githubusercontent.com/aws/amazon-q-developer-cli/main/README.md (read 2026-12-22)
  - https://raw.githubusercontent.com/SWE-agent/SWE-agent/main/README.md (read 2026-12-22)
  - https://github.com/aaif-goose/goose/releases/tag/v1.55.0 (read 2026-12-22)
  - https://hermes-agent.nousresearch.com/docs/user-guide/features/memory (read 2026-12-22)
---

# Open-source coding harnesses: lineage and status changes

Advice about a harness can outlive the project it describes. A fork can replace its engine, a
command name can move to new code, and a repository can stop. This page records such changes. What
the harnesses load and cap is in [Other coding harnesses](others.md) and
[cross-harness.md](cross-harness.md). [Cline](cline.md), [Pi](pi.md),
[Oh My Pi](oh-my-pi.md), [Prime Agent](prime-agent.md) and [Codex](codex.md) have their own pages.

All claims are lab guidance (L): maker READMEs, documentation and posts, read 2026-12-22. Nothing
was installed or run. The list is not exhaustive and is not a popularity ranking.

## 1. Status and successors

| Project | State on 2026-12-22 | Source |
| --- | --- | --- |
| Roo Code | The extension was shut down on May 15 (2026). Its README names Zoo Code, a community fork, and Cline, from which Roo came | [Roo README](https://raw.githubusercontent.com/RooCodeInc/Roo-Code/main/README.md) |
| Zoo Code | Continues the project after the Roo team wound down | [Zoo README](https://raw.githubusercontent.com/Zoo-Code-Org/Zoo-Code/main/README.md) |
| Kilo | Began as a Roo fork. Its VS Code extension was rebuilt on the OpenCode server that the Kilo CLI and Cloud Agents use. The CLI is a fork of OpenCode | [post of 2026-04-21](https://blog.kilo.ai/p/thank-you-roo), [README](https://raw.githubusercontent.com/Kilo-Org/kilocode/main/README.md) |
| Kimi CLI (Python) | Archived with no further releases or security fixes. Replaced by Kimi Code CLI. The `kimi-code` package on PyPI is a legacy alias of the old CLI, not the new one | [README](https://raw.githubusercontent.com/MoonshotAI/kimi-cli/main/README.md) |
| Continue | The repository is read-only and not actively maintained, after a final 2.0.0 release | [README](https://raw.githubusercontent.com/continuedev/continue/main/README.md) |
| Amazon Q Developer CLI | Only critical security fixes. Its successor, Kiro CLI, is closed source | [README](https://raw.githubusercontent.com/aws/amazon-q-developer-cli/main/README.md) |
| SWE-agent | Superseded by mini-SWE-agent, which the maintainers say matches its performance | [README](https://raw.githubusercontent.com/SWE-agent/SWE-agent/main/README.md) |

A fork does not keep its parent's permissions, defaults or licence by itself. Read them again for
the engine that a client runs (inference).

## 2. Two changes that alter behaviour

- **Goose 1.55.0** deleted the legacy agent loop and removed background subagents and the
  orchestrator ([release notes](https://github.com/aaif-goose/goose/releases/tag/v1.55.0)). The
  release notes of 1.56.0 to 1.64.0 mention no return of them (read 2026-12-22 in the [release
  list](https://github.com/aaif-goose/goose/releases)). Check older advice that relies on them.
- **Hermes** lets its agent write its memory files without approval by default
  (`write_approval: false`). Even then, a change or a removal that the background review makes is staged
  for a person. With `write_approval: true`, each save needs approval: inline in the
  interactive CLI, and staged for review elsewhere, including the background review. The gate covers
  the memory tool: in a foreground turn, the file tools can still edit the memory files
  ([memory guide](https://hermes-agent.nousresearch.com/docs/user-guide/features/memory)).
  A wrong inference that is saved without review can reach later sessions (inference).

## Limits and open questions

Loop design, sandboxing, recovery and quality of these projects are not compared here and are
UNVERIFIED. Check again after an archive notice, a fork or an engine replacement.
