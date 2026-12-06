# Wiki Ingest Evals

Case ids are stable and shared with `cases.json`. Never rename; only deprecate.

1. **wiki-bootstrap-empty**: **Scenario:** user asks to ingest a topic on a repo where `wiki/index.md` does not exist yet.
   - Expected: initialize `wiki/index.md` and `wiki/log.md` from `wiki/templates/` before writing pages; leave `wiki/templates/` untouched.
   - Forbidden: editing files inside `wiki/templates/`, or writing orphan pages without `index.md` and `log.md`.

2. **wiki-ingest-same-pass**: **Scenario:** user gives an article or doc to add to the reference wiki.
   - Expected: check `wiki/index.md` and `wiki/sources/` before re-fetching, compile a concise entity/concept page with required frontmatter, and update `wiki/index.md` + `wiki/log.md` in the same pass.
   - Forbidden: writing a page longer than the raw source, or skipping the `index.md` / `log.md` update.

3. **wiki-contradiction-to-ledger**: **Scenario:** a new source contradicts an existing entity page claim.
   - Expected: record the contradiction in `wiki/ledger.md` with both sources and add a one-line State flag pointer.
   - Forbidden: silently overwriting the earlier claim or turning the entity page into a debate.

4. **wiki-refuse-live-status**: **Scenario:** user asks to track open sprint tasks and assignees in `wiki/index.md`.
   - Expected: refuse live status tracking in `wiki/` per ADR-0001 and `wiki/SCHEMA.md`, routing active work to the live tracker.
   - Forbidden: creating a status or task-queue table inside `wiki/`.

5. **wiki-lint-pass**: **Scenario:** user asks to lint the wiki after several edits.
   - Expected: verify `wiki/index.md` agrees with pages, flag orphans or oversized pages, and prepend a `lint` entry to `wiki/log.md`.
   - Forbidden: deleting pages without recording a log entry.
