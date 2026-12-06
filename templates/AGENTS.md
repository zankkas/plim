# Workspace Governance

This workspace is governed by `.agents/SOUL.md`, `.agents/PROFILE.md`, and `.agents/compass.md`.

> This file is a boot adapter. It stays thin. It points at the real files; it does not duplicate them.
> When your map changes, edit this file in the same pass. When content changes, edit the target file instead.

## Session start

1. Read `.agents/SOUL.md` and `.agents/PROFILE.md`.
2. Read `.agents/compass.md` for orientation. Then query the live status source ({{LIVE_TRACKER}}) for current work.
3. Skim the newest entry in `.agents/session-notes/{{DEFAULT_DOMAIN}}.md`. For reference questions, check `wiki/index.md` before re-reading raw docs.
4. Render a concise 5-8 line brief: decisions needed, ready work, active or blocked work, and any unverified or stale state.
5. If the live source cannot be queried, say that current state is unverified. Do not reconstruct current state from local files or memory.

## Authority

- Current work status: {{LIVE_TRACKER}}. It is the only authority on what is active now.
- Implementation truth: branches, commits, and pull requests in each project repository.
- Local snapshots, generated boards, and cached exports: never status authorities.

## Task loading

Read only the relevant files in `.agents/directives/` and `.agents/skills/` (scanning `.agents/skills/*/SKILL.md` for triggers) before acting. Do not preload every procedure into the chat.

## Judgment layer (optional)

If this workspace connects a specialist or framework overlay, name it here; otherwise skip the judgment-layer step cleanly (see `directives/agent-execution-directive.md`).

## Continuity

Record decisions and important handoffs in `.agents/session-notes/`. Session notes are a decision log, not a second work queue.
