<div align="center">

<img src="assets/plim-mark.svg" alt="plim mark" width="68" height="68" />

# plim

**Written rules. Live tracker. One source of truth.**

Governance for agent workspaces.
No status mirrors. No forgotten decisions. Verified by a doctor.

<p>
  <a href="https://github.com/zankkas/plim/generate"><img src="https://img.shields.io/badge/Use%20this%20template-GitHub-238636?style=for-the-badge&logo=github" alt="Use this template" /></a>
  <a href="https://github.com/zankkas/plim/actions/workflows/contract-tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/zankkas/plim/contract-tests.yml?style=for-the-badge&label=Contract%20Tests" alt="Contract Tests" /></a>
  <a href="https://skills.sh/zankkas/plim"><img src="https://skills.sh/b/zankkas/plim" alt="skills.sh" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-52525B?style=for-the-badge" alt="License: MIT" /></a>
</p>

<p>
  <img src="https://img.shields.io/badge/doctor-stdlib%20only-0F766E?style=flat-square" alt="stdlib doctor" />
  <img src="https://img.shields.io/badge/skills-6%20eval--gated-0F766E?style=flat-square" alt="6 eval-gated skills" />
  <img src="https://img.shields.io/badge/ADRs-5-0F766E?style=flat-square" alt="5 ADRs" />
  <img src="https://img.shields.io/badge/agents-Claude%20%7C%20Codex%20%7C%20Cursor%20%7C%20any-27272A?style=flat-square" alt="Works with any agent" />
</p>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/plim-hero-dark.png" />
  <img src="assets/plim-hero-light.png" alt="Plim governance model: Live Tracker never merges with Written Memory, 5-step session loop, and stdlib doctor" width="100%" />
</picture>

<br /><br />

[Start](#start) · [Agent Plugins](#agent-plugins) · [What you get](#what-you-get) · [Why believe it](#why-believe-it) · [The one rule](#the-one-rule) · [Wiki](#the-wiki) · [Capstan](https://github.com/zankkas/capstan)

</div>

---

Plim is a small kit of files that gives an AI agent written rules, memory, and
one source of truth for status, so sessions start with shared habits instead of
improvised ones. It was extracted from a workspace that has run daily across
several projects. The artifacts are generic: copy them, fill the placeholders,
and adapt them to your agent and your projects.

## The problem

An agent with no governance layer fails in the same six ways:

- It reconstructs current status from memory and gets it wrong.
- It copies status into static files, which then contradict the live source.
- It creates a new document instead of updating the existing one.
- It forgets decisions between sessions because nothing recorded them.
- It loads every procedure into context instead of the relevant ones.
- It applies its own judgment where the workspace named an authority.

None of these are model problems. They are missing-structure problems.

## Start

<p>
  <a href="https://github.com/zankkas/plim/generate"><img src="https://img.shields.io/badge/Use%20this%20template-GitHub-238636?style=for-the-badge&logo=github" alt="Use this template" /></a>
  <a href="https://cursor.com/link/prompt?text=Read%20https%3A%2F%2Fgithub.com%2Fzankkas%2Fplim%2Fblob%2Fmain%2FSETUP.md%20and%20run%20plim%2C%20setup%20workspace"><img src="https://img.shields.io/badge/Open%20in%20Cursor-2--Click%20Setup-18181B?style=for-the-badge&logo=cursor&logoColor=white" alt="Open in Cursor" /></a>
  <a href="https://claude.ai/new?q=Read%20https%3A%2F%2Fgithub.com%2Fzankkas%2Fplim%2Fblob%2Fmain%2FSETUP.md%20and%20guide%20me%20through%20setting%20up%20a%20Plim%20workspace"><img src="https://img.shields.io/badge/Open%20in%20Claude-Start%20Setup-D97757?style=for-the-badge&logo=anthropic&logoColor=white" alt="Open in Claude" /></a>
  <a href="https://github.com/zankkas/plim/releases/latest/download/plim-skills.zip"><img src="https://img.shields.io/badge/Download%20Skills-.zip%20(Claude%20Desktop)-52525B?style=for-the-badge" alt="Download Skills .zip" /></a>
</p>

*For Claude.ai / Claude Desktop: download `plim-skills.zip` and upload it under **Settings → Capabilities → Skills**. Or paste [**SETUP.md**](https://github.com/zankkas/plim/blob/main/SETUP.md) ([same file here](SETUP.md)) into any agent.*

<details>
<summary><strong>Or install via terminal (skills.sh, Claude Code, Codex, gh CLI)</strong></summary>

- **Universal (`skills.sh` — Claude Code, Codex, Cursor, Antigravity, OpenCode, Copilot):**
  ```sh
  npx skills add zankkas/plim
  ```
- **Claude Code (`.claude-plugin`):**
  ```sh
  /plugin marketplace add zankkas/plim
  /plugin install plim@plim
  ```
- **OpenAI Codex (`.codex-plugin`):**
  ```sh
  codex plugin marketplace add zankkas/plim
  codex plugin add plim@plim
  ```
- **GitHub CLI (template):**
  ```sh
  gh repo create my-workspace --template zankkas/plim --clone
  ```

</details>

Either way, the doctor decides whether the result is sound:

```console
$ python3 scripts/doctor.py
  skills: clean
  budget: clean
  evals: clean
  links: clean
  mirrors: clean

no drift found.
```

Until it prints `no drift found`, do not trust the workspace.

## What you get

| Piece | What it is |
|---|---|
| `AGENTS.md` | the gateway a fresh clone boots into; onboarding replaces it with your adapter |
| `templates/` | SOUL, PROFILE, compass and boot adapter, with placeholders |
| `skills/` | six procedures: `onboard`, `capture-as-you-go`, `close-session`, `run-evals`, `workspace-hygiene`, `wiki-ingest` |
| `directives/` | five always-on rules: agent-execution-directive, no-documentation-garbage, skill-awareness-directive, spec-location-directive, environment-plumbing-directive |
| `wiki/` | built-in reference wiki: schema, starter guide, and page templates |
| `scripts/doctor.py` | the check above |
| `scripts/pre-commit-worktree-guard.sh` | optional pre-commit guard against trunk commits in a shared checkout and accidental bulk deletions |
| `tests/` | contract tests for the kit's own promises |

## Why believe it

The claims are checkable, and that is the whole design:

- **The doctor checks five things** (skill shape, description budget, eval
  cases, relative links, and status mirrors) and exits non-zero on drift.
  It does not check ADRs, session notes, the wiki, or your judgment; it checks
  the layer it was written for.
- **Evals gate every skill.** A skill edit without a recorded eval pass does not
  ship (ADR-0003).
- **`tests/` checks the kit's own contracts**: ADR format, wiki frontmatter, one
  H1 per template, every relative link resolves, every skill and ADR reachable
  from this file.
- **The git guard is tested, not asserted.** `tests/test_precommit_guard.py`
  runs 15 real-git behavioral tests proving `scripts/pre-commit-worktree-guard.sh`
  blocks direct trunk commits in shared checkouts and accidental bulk
  deletions, while respecting the explicit human overrides documented in
  `patterns/thin-orchestrator-and-worktrees.md`.
- **CI runs what it preaches.** The contract workflow runs the doctor and the
  contract tests, then dogfoods capstan v2 in `mode: scan` on every push to
  `main` and every pull request.

## The one rule

Live status and written knowledge never merge. The tracker (issues, board,
whatever live system you use) owns what is active now. The files own
orientation, knowledge, and decisions. When the tracker is unreachable, report
state as **unverified**, and never reconstruct it from memory or a local copy. A
static copy of status becomes a second, lying authority within days.

A conversation is not the record either. A decision that exists only in a chat
thread is lost, because the next session cannot read it.

See `patterns/two-truths-split.md` and ADR-0001.

## A session

1. **Boot.** The agent reads the adapter, identity, profile, and compass, then
   fetches live status once and reuses it.
2. **Work.** It loads the one relevant skill instead of every procedure.
3. **Capture.** A decision is written down when it happens, not reconstructed
   at the end.
4. **Verify.** Another model family or a deterministic check confirms the result
   before anything is called done.
5. **Close.** It audits what capture recorded and leaves one handoff.

## The wiki

Plim ships a built-in reference wiki in [`wiki/`](wiki/SCHEMA.md), adapted from
Andrej Karpathy's
[LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f)
pattern. Instead of re-reading long documents or URLs in every session, the
agent compiles each source once into short entity and concept pages
(`wiki/entities/`, `wiki/concepts/`), tracks contradictions in `wiki/ledger.md`,
and logs every change in `wiki/log.md`.

Onboarding initializes `wiki/index.md`, `wiki/log.md`, and `wiki/ledger.md`
automatically; use `wiki-ingest` whenever you want the agent to ingest a topic,
doc, or URL (see [`wiki/STARTER.md`](wiki/STARTER.md)).

## What it is not

- Not a framework you install and forget. It decays without hygiene; run the
  workspace-hygiene skill weekly.
- Not a task manager. Status lives in your tracker.
- Not a memory system. Session notes record decisions, not conversation.
- Not a product. It is a set of files that earn their keep by being read.

## Pairs with capstan

Plim is the written layer: rules, memory, and one source of truth.
[capstan](https://github.com/zankkas/capstan) v2 is the companion that makes
the machine enforce those rules for any agent or pipeline runner. It checks the
host before a run, keeps API keys out of an agent's shell, previews GitHub
Project board setup before writing, and holds irreversible steps until the
owner comments `/approve`. It ships as a CLI, an Agent Skill, and a GitHub
Action.

Plim decides what an agent should keep. Capstan proves the machine held it.
They install independently and share one rule: proof over promise. This
repository dogfoods that pairing: the [contract workflow](.github/workflows/contract-tests.yml)
runs capstan's `mode: scan` on every push to `main` and every pull request.

## The manual

The reasoning is one click away, starting at [docs/index.md](docs/index.md).

- **ADRs:** [ADR-0001](decisions/ADR-0001-live-status-and-static-knowledge-never-merge.md)
  live status and static knowledge never merge · [ADR-0002](decisions/ADR-0002-capture-at-the-moment-of-decision.md)
  capture at the moment of decision · [ADR-0003](decisions/ADR-0003-evals-are-the-regression-gate.md)
  evals are the regression gate · [ADR-0004](decisions/ADR-0004-gateway-is-shipped-and-onboarding-consumes-it.md)
  the gateway is shipped, and onboarding consumes it · [ADR-0005](decisions/ADR-0005-cross-family-verification-and-proof-over-promise.md)
  cross-family verification and proof over promise.
- **Patterns:** session-notes-protocol · two-truths-split · skill-anatomy ·
  github-as-the-workspace · multi-intelligence-review · agent-definition-stack ·
  the-clone-ritual · thin-orchestrator-and-worktrees.

## License

MIT. See `LICENSE`.
