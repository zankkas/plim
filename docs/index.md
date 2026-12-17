# The manual

The README is the front page. This is the reasoning behind the kit, for the
reader who wants to know why a rule exists before following it.

| Page | Question it answers |
|---|---|
| [Architecture](architecture.md) | What are the layers, and what does the agent load when? |
| [Boot protocol](boot-protocol.md) | How does an agent get from a clone to a working session? |
| [Design](design.md) | Who decides what: human, agent, judgment layer? |
| [Decisions](../decisions/) | Why was each rule chosen? Five ADRs. |
| [Patterns](../patterns/) | How do the recurring procedures work in practice? |
| [Wiki schema](../wiki/SCHEMA.md) | What does durable reference knowledge look like? |

Plim is the written layer. Its runner-agnostic companion,
[capstan](https://github.com/zankkas/capstan) v2, is the machine-enforced layer:
preflight checks, covert secret injection (SOPS or Bitwarden through `--exec`),
dry-run-first GitHub board checks, and GitHub-native human `/approve` gates in a
CLI, an Agent Skill, and a GitHub Action. The
[contract workflow](../.github/workflows/contract-tests.yml) dogfoods capstan's
`mode: scan` on every push to `main` and every pull request, alongside the
doctor and the contract tests.

## Decisions

- [ADR-0001](../decisions/ADR-0001-live-status-and-static-knowledge-never-merge.md): live status and static knowledge never merge.
- [ADR-0002](../decisions/ADR-0002-capture-at-the-moment-of-decision.md): capture at the moment of decision; the close audits.
- [ADR-0003](../decisions/ADR-0003-evals-are-the-regression-gate.md): evals are the regression gate for skills.
- [ADR-0004](../decisions/ADR-0004-gateway-is-shipped-and-onboarding-consumes-it.md): the gateway is shipped, and onboarding consumes it.
- [ADR-0005](../decisions/ADR-0005-cross-family-verification-and-proof-over-promise.md): cross-family verification and proof over promise.

## Patterns

- [Session-notes protocol](../patterns/session-notes-protocol.md): the decision log, its graduation rule, and capture as you go.
- [The two-truths split](../patterns/two-truths-split.md): live status versus static knowledge.
- [Skill anatomy](../patterns/skill-anatomy.md): how to build skills that stay loadable, with references and evals.
- [GitHub as the workspace](../patterns/github-as-the-workspace.md): using the repo as knowledge layer and governance layer, not just code hosting.
- [Multi-intelligence review](../patterns/multi-intelligence-review.md): checkpoint sweeps and parallel panels, to close gaps the primary conversation cannot see.
- [The agent definition stack](../patterns/agent-definition-stack.md): how the kit instantiates agents, from character to schedule.
- [The clone ritual](../patterns/the-clone-ritual.md): gateway, pointer, and trigger phrase for clone-it-and-tell-your-agent repos.
- [Thin orchestrator and worktrees](../patterns/thin-orchestrator-and-worktrees.md): session split between a thin orchestrator and a domain worker, plus worktree isolation for concurrent writers.

## Directives

The hard rules an agent keeps on hand. Each one is also a file in
[`directives/`](../directives/).

- [Agent execution](../directives/agent-execution-directive.md): how an agent executes work, from receiving a task to delivering results.
- [No documentation garbage](../directives/no-documentation-garbage.md): what not to write down.
- [Skill awareness](../directives/skill-awareness-directive.md): when to reach for a skill instead of improvising.
- [Spec location](../directives/spec-location-directive.md): where specifications live and how to find them.
- [Environment plumbing](../directives/environment-plumbing-directive.md): how to fix the files jobs read, wire backends and credentials, and verify the primary instead of the fallback.
