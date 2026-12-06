---
name: wiki-ingest
description: >
  Bootstrap the optional reference wiki from templates, compile a source or
  topic into short entity/concept pages, log contradictions to the ledger,
  or run a lint pass. Follows Andrej Karpathy's LLM Wiki pattern.
---

# Wiki Ingest

**Why:** Re-reading raw docs or external links every session wastes context and drifts over time. Compile each source once into short linked pages, keep `wiki/index.md` and `wiki/log.md` current in the same pass, and let agents query `wiki/index.md` first.

Read [`wiki/SCHEMA.md`](../../wiki/SCHEMA.md) before writing pages.

## Operations

### 1. Bootstrap (when `wiki/index.md` does not exist yet)

1. Ensure directories exist: `wiki/sources/`, `wiki/entities/`, `wiki/concepts/`. Do not modify `wiki/templates/`.
2. Copy `wiki/templates/index.md` to `wiki/index.md` and `wiki/templates/log.md` to `wiki/log.md`, replacing `{{DOMAIN}}` and `{{YYYY-MM-DD}}` placeholders cleanly (remove template example lines). Create `wiki/ledger.md` from `wiki/templates/ledger.md` when the first contradiction or verification note needs it.
3. Add an entry to `wiki/log.md`: `## [YYYY-MM-DD] create | initialize wiki`.
4. Confirm `.agents/compass.md` (or your boot adapter) already tells future sessions to read `wiki/index.md` first for reference questions.

### 2. Ingest a source or topic

1. **Check before fetching:** inspect `wiki/index.md` and `wiki/sources/` first. Never re-fetch a URL or source already captured under `wiki/sources/<domain>/`.
2. **Preserve the raw source:** place immutable source extracts, clipped notes, or primary citations in `wiki/sources/<domain>/<slug>.md` with a `source:` frontmatter URL or file path (or point `sources:` directly at existing repo docs instead of duplicating them).
3. **Compile, do not dump:** create or update lowercase-hyphen pages in `wiki/entities/<slug>.md` or `wiki/concepts/<slug>.md` using `wiki/templates/entity-page.md` or `wiki/templates/concept-page.md`. Every page MUST carry YAML frontmatter (`domain`, `type`, `updated`, `sources`) and be **shorter than the raw source it replaces**.
4. **Flag contradictions:** if the new source conflicts with an existing page, record the dispute in `wiki/ledger.md` and add a one-line pointer under `## State flags` on the affected pages instead of silently overwriting.
5. **Update `index.md` and `log.md` in the same pass:** add or update one line per page in `wiki/index.md` (name and what it holds, never prose summaries) and prepend `## [YYYY-MM-DD] ingest | <subject>` to `wiki/log.md`.

### 3. Lint pass (periodic hygiene)

1. Compare `wiki/index.md` against actual files in `wiki/entities/`, `wiki/concepts/`, and `wiki/sources/`. Fix missing or dangling index entries.
2. Flag orphan pages (no inbound links), stale claims superseded by newer sources, unresolved `wiki/ledger.md` items, and compiled pages longer than their sources.
3. Prepend `## [YYYY-MM-DD] lint | <scope>` to `wiki/log.md`.

## Boundaries

- **Never put live status here:** tasks, sprints, and "who is next" belong in the live tracker (ADR-0001).
- **Never duplicate session logs or procedures:** session decisions belong in session notes; repeatable workflows belong in skills.
- **Never expose private strategy or secrets** in shared wiki pages.
