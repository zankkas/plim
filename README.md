<div align="center">

<img src="assets/plim-mark.svg" alt="plim mark" width="68" height="68" />

# plim

**Stop re-explaining your work to your AI every morning.**

Plim gives your AI workspace written rules, lasting decision memory, and one live view of what matters today.
Every session starts grounded, so nothing slips out of sight and you can focus on real work.

<p>
  <a href="https://github.com/zankkas/plim/generate"><img src="https://img.shields.io/badge/Use%20this%20template-GitHub-238636?style=for-the-badge&logo=github" alt="Use this template" /></a>
  <a href="https://plim.zankkasz.com"><img src="https://img.shields.io/badge/Website-plim.zankkasz.com-1f6f78?style=for-the-badge" alt="plim.zankkasz.com" /></a>
  <a href="https://github.com/zankkas/plim/actions/workflows/contract-tests.yml"><img src="https://img.shields.io/github/actions/workflow/status/zankkas/plim/contract-tests.yml?style=for-the-badge&label=Contract%20Tests" alt="Contract Tests" /></a>
  <a href="https://skills.sh/zankkas/plim"><img src="https://img.shields.io/badge/skills.sh-6%20skills-111827?style=for-the-badge" alt="skills.sh: 6 skills" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-52525B?style=for-the-badge" alt="License: MIT" /></a>
</p>

<br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/plim-hero-dark.png" />
  <img src="assets/plim-hero-light.png" alt="Plim workspace kit: live tracker for active work, workspace files for written rules and decisions, 5-step session loop, and one-command health check" width="100%" />
</picture>

<br /><br />

[Website](https://plim.zankkasz.com) · [The problem](#the-problem) · [How a session works](#how-a-session-works) · [The one rule](#the-one-rule) · [Start](#start) · [What is inside](#what-is-inside) · [Built to stay honest](#built-to-stay-honest) · [Capstan](https://github.com/zankkas/capstan)

</div>

---

Plim is a small set of plain markdown files extracted from a workspace that runs daily across multiple projects. When you run several AI agents at once, the hard part stops being intelligence and becomes the sheer volume of information and daily decisions. Plim brings calm and balance back to your day: copy it, answer a few setup questions in your agent, and it adapts to your tools and habits.

It is also opinionated on purpose. Its starter personality (`templates/SOUL.template.md`) ships with clear defaults (direct, calm, no sycophancy, clear boundaries between your judgment and the agent's work), and you can keep what fits or rewrite the rest in plain English.

## The problem

An agent with no structure fails in the same six ways:

- It guesses what is active today from memory and gets it wrong.
- It copies your to-do list into a markdown file that goes stale within days.
- It creates a brand-new document instead of updating the one you already have.
- It forgets yesterday's decisions because nothing wrote them down.
- It loads every instruction at once, crowding out the task in front of it.
- It improvises its own answer instead of following the rules you already set.

None of these are model problems. They are missing-structure problems.

## How a session works

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/plim-session-dark.png" />
  <img src="assets/plim-session-light.png" alt="Five calm steps from open chat to tomorrow: Boot, Work, Capture, Verify, Close" width="100%" />
</picture>

<br /><br />

1. **Boot.** The agent reads your rules and checks your live tracker once, so you start with today's real picture.
2. **Work.** It loads only the one workflow needed right now, keeping context lean and focused.
3. **Capture.** Decisions are written down the moment they land, never reconstructed from memory at the end.
4. **Verify.** A real check or a second model pass confirms the result before anything is called done.
5. **Close.** It audits what was recorded and leaves one clean handoff for tomorrow.

## The one rule

Never let an AI keep a to-do list inside a static markdown file. Within days it disagrees with your real task board, and your agent starts briefing you from stale guesses.

Plim keeps two things strictly apart:

- **Your live tracker** (GitHub Issues, Linear, Jira, or whatever you already use) owns what is active right now. If the tracker is unreachable, the agent reports state as **unverified** instead of guessing.
- **Your workspace files** own rules, context, reference knowledge, and past decisions. A chat thread does not count as a record because the next session cannot read it.

Want the full design note? See [two-truths-split](patterns/two-truths-split.md) and [ADR-0001](decisions/ADR-0001-live-status-and-static-knowledge-never-merge.md).

## Start

<p>
  <a href="https://github.com/zankkas/plim/generate"><img src="https://img.shields.io/badge/Use%20this%20template-GitHub-238636?style=for-the-badge&logo=github" alt="Use this template" /></a>
  <a href="https://plim.zankkasz.com"><img src="https://img.shields.io/badge/Website-plim.zankkasz.com-1f6f78?style=for-the-badge" alt="plim.zankkasz.com" /></a>
  <a href="https://cursor.com/link/prompt?text=Read%20https%3A%2F%2Fgithub.com%2Fzankkas%2Fplim%2Fblob%2Fmain%2FSETUP.md%20and%20run%20plim%2C%20setup%20workspace"><img src="https://img.shields.io/badge/Open%20in%20Cursor-2--Click%20Setup-18181B?style=for-the-badge&logo=cursor&logoColor=white" alt="Open in Cursor" /></a>
  <a href="https://claude.ai/new?q=Read%20https%3A%2F%2Fgithub.com%2Fzankkas%2Fplim%2Fblob%2Fmain%2FSETUP.md%20and%20guide%20me%20through%20setting%20up%20a%20Plim%20workspace"><img src="https://img.shields.io/badge/Open%20in%20Claude-Start%20Setup-D97757?style=for-the-badge&logo=anthropic&logoColor=white" alt="Open in Claude" /></a>
  <a href="https://github.com/zankkas/plim/releases/latest/download/plim-skills.zip"><img src="https://img.shields.io/badge/Download%20Skills-.zip%20(Claude%20Desktop)-52525B?style=for-the-badge" alt="Download Skills .zip" /></a>
</p>

*For Claude.ai / Claude Desktop: download `plim-skills.zip` and upload it under **Settings → Capabilities → Skills**. Or paste [**SETUP.md**](https://github.com/zankkas/plim/blob/main/SETUP.md) ([same file here](SETUP.md)) into any agent.*

<details>
<summary><strong>Or install via terminal (skills.sh, Claude Code, Codex, gh CLI)</strong></summary>

- **Universal (`skills.sh`: Claude Code, Codex, Cursor, Antigravity, OpenCode, Copilot):**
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

Once setup finishes, run Plim's built-in health check. One command scans your skills, links, and files to confirm everything is wired cleanly before your first real session:

```console
$ python3 scripts/doctor.py
  skills: clean
  budget: clean
  evals: clean
  links: clean
  mirrors: clean

no drift found.
```

When it prints `no drift found.`, your workspace is ready to use.

## What is inside

| What it gives you | Where it lives |
|---|---|
| Guided first-time setup with opinionated, plain-English starter defaults (SOUL, PROFILE, compass, and boot adapter) | `AGENTS.md` and `templates/` |
| Six repeatable workflows (`onboard`, `capture-as-you-go`, `close-session`, `run-evals`, `workspace-hygiene`, `wiki-ingest`) | `skills/` |
| Five always-on house rules (`agent-execution-directive`, `no-documentation-garbage`, `skill-awareness-directive`, `spec-location-directive`, `environment-plumbing-directive`) | `directives/` |
| Built-in reference wiki (schema, starter guide, and page templates) | `wiki/` |
| One-command health check | `scripts/doctor.py` |
| Git safety guard so multiple agents in one workspace do not overwrite shared work or delete files by mistake | `scripts/pre-commit-worktree-guard.sh` |
| Automated contract tests | `tests/` |

### The wiki

Plim ships a built-in reference wiki in [`wiki/`](wiki/SCHEMA.md), adapted from Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern. Instead of re-reading long documents or URLs in every session, the agent compiles each source once into short entity and concept pages (`wiki/entities/`, `wiki/concepts/`), tracks contradictions in `wiki/ledger.md`, and logs every change in `wiki/log.md`.

Onboarding initializes `wiki/index.md`, `wiki/log.md`, and `wiki/ledger.md` automatically. Use `wiki-ingest` whenever you want the agent to ingest a topic, doc, or URL (see [`wiki/STARTER.md`](wiki/STARTER.md)).

## Fits the tools you already use

- **Keep your task tracker.** Plim was built by a non-developer who uses GitHub as a calm command center for knowledge work, not just software. Adapting developer tools to everyday thinking is part of working well with AI. Plim connects your agent to GitHub Issues, Linear, Jira, or whatever tracker you already trust so you start the morning knowing nothing slipped out of sight.
- **Opinionated defaults, easy to change.** Plim does not drop you into a blank file. Its starter rules give your agent a calm, direct voice with clear boundaries from day one, and every line is plain text you can edit.
- **Keep your files simple.** Everything lives in plain markdown you can read, edit, and version in git, not inside a closed app or heavy framework.
- **Record decisions, not chat logs.** Session notes capture what was decided and why, keeping context light instead of turning into a transcript dump.
- **Stay tidy without relying on memory.** Workspaces drift when nobody looks. Run `workspace-hygiene` once a week, or put it on a weekly schedule if you run an always-on agent, so your rules stay sharp automatically.

## Built to stay honest

- **Drift gets caught automatically.** `scripts/doctor.py` handles the mechanical checks before you start work (missing rules, oversized prompts, untested workflows, broken links, and accidental status copies) and fails fast if anything slips.
- **Every workflow is tested before changes ship.** Each of the six skills ships with pass/fail scenarios, so an edit cannot silently break a habit (`ADR-0003`).
- **The kit checks its own promises.** The automated test suite in `tests/` verifies every link, template, wiki header, skill, and architecture note on every commit and pull request.
- **Parallel agents cannot quietly overwrite each other.** Even one person running multiple agents in a single workspace needs a guardrail. A git safety guard stops agents from saving changes on top of each other in a shared folder or deleting files by mistake, while still letting you override it when you mean to (enable in one command via [thin-orchestrator-and-worktrees](patterns/thin-orchestrator-and-worktrees.md); backed by 15 automated git tests in `tests/test_precommit_guard.py`).

## Pairs with Capstan

Plim sets the written house rules: what an agent should read, remember, and check. [Capstan](https://github.com/zankkas/capstan) enforces those rules at the machine level: checking the environment before a run, keeping API keys out of the agent's shell, previewing board changes before writing, and pausing irreversible actions until you reply `/approve`.

They work independently or together. Every update to this repository runs Capstan automatically in [the contract workflow](.github/workflows/contract-tests.yml) to verify the repo stays clean.

## Tested daily on

Plim works with any agent and any live tracker. If you want a concrete starting point, here is the stack I run it on every day, and the builders whose work makes it possible:

- **Live tracker:** [GitHub Issues](https://github.com/features/issues) and [GitHub Projects](https://github.com/features/issues), used as a daily command center for knowledge work.
- **Agents and harnesses:** [Claude Code](https://docs.anthropic.com/en/docs/claude-code), [Cursor](https://cursor.com), [Google Antigravity](https://antigravity.google), [OpenCode](https://opencode.ai), [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness), [Hermes Agent](https://github.com/NousResearch/hermes-agent) (Nous Research), and [Pi](https://github.com/earendil-works/pi) (Mario Zechner).
- **Routing, execution, and secrets:** [Magpie](https://usemagpie.ai) for model routing and shared instructions, [Machinist](https://github.com/owainlewis/machinist) (Owain Lewis) for structured job runs, [Bitwarden Secrets Manager](https://bitwarden.com/products/secrets-manager/) for credentials, and [Capstan](https://github.com/zankkas/capstan) for machine-level guardrails.
- **Standing on the shoulders of:** Andrej Karpathy's [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) pattern, Michael Nygard's [Architecture Decision Records](https://adr.github.io), plain Markdown, and Git worktrees.

## Go deeper

Start at [docs/index.md](docs/index.md) for the full map.

- **Architecture decisions (ADRs):** [ADR-0001](decisions/ADR-0001-live-status-and-static-knowledge-never-merge.md) live status and static knowledge never merge · [ADR-0002](decisions/ADR-0002-capture-at-the-moment-of-decision.md) capture at the moment of decision · [ADR-0003](decisions/ADR-0003-evals-are-the-regression-gate.md) evals are the regression gate · [ADR-0004](decisions/ADR-0004-gateway-is-shipped-and-onboarding-consumes-it.md) the gateway is shipped, and onboarding consumes it · [ADR-0005](decisions/ADR-0005-cross-family-verification-and-proof-over-promise.md) cross-family verification and proof over promise.
- **Patterns:** [agent-definition-stack](patterns/agent-definition-stack.md) · [github-as-the-workspace](patterns/github-as-the-workspace.md) · [multi-intelligence-review](patterns/multi-intelligence-review.md) · [session-notes-protocol](patterns/session-notes-protocol.md) · [skill-anatomy](patterns/skill-anatomy.md) · [the-clone-ritual](patterns/the-clone-ritual.md) · [thin-orchestrator-and-worktrees](patterns/thin-orchestrator-and-worktrees.md) · [two-truths-split](patterns/two-truths-split.md).

## License

MIT. See [LICENSE](LICENSE).
