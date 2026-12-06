# Wiki: Starter

The wiki is the reference layer: the shortest accurate version of what the workspace durably knows. The schema defines the rules. This file gets you from zero to a living wiki in one pass.

## Bootstrap, in order

1. **Initialized during onboarding.** Running `onboard` (`skills/onboard/fill.py`) automatically creates `wiki/index.md`, `wiki/log.md`, `wiki/ledger.md`, and the `wiki/sources/`, `wiki/entities/`, and `wiki/concepts/` folders from `wiki/templates/`. If setting up by hand, copy those three files from `wiki/templates/` yourself or ask your agent to run [`wiki-ingest`](../skills/wiki-ingest/SKILL.md).
2. **Create `wiki/log.md`** from `wiki/templates/log.md`. Append-only. One entry per wiki operation, newest first. The log is the wiki's own session note: what changed, when, and why.
3. **Write your first page** when the first durable fact appears. Do not seed pages from imagination. A wiki that starts empty and grows from real ingests stays true; a wiki that starts decorated starts lying.
4. **Wired into boot.** The boot adapter and `compass.md` already point sessions at `wiki/index.md` for reference questions so agents check compiled knowledge before re-fetching sources.
5. **Schedule the lint.** The schema's lint operation runs on a pass cadence: verify pages still match reality, prune what rotted, tombstone what graduated elsewhere.

## What makes it work

The value does not come from the schema. It comes from three habits:

- **Pages are the shortest accurate version.** Depth lives in sources and the ledger, not in the page. A page longer than what it replaced is a failure.
- **The log is append-only and honest.** Every operation recorded, including the failed ones.
- **The wiki is maintained in the same pass that changes things.** A page write without a log entry is a lost decision.

## What it is not

It is not a dump of every document. Sources stay where they live; the wiki holds the compiled truth and points at the source for the full version. It is not a status system either: the live tracker owns status, the wiki owns what is durably true.
