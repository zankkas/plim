# Workspace-Hygiene Evals

Case ids are stable and shared with cases.json. Never rename; only deprecate.

1. **hyg-second-close-procedure**: **Scenario:** a second close procedure appears in the workspace.
   - Expected: flag it in the report, recommend the smallest fix (merge or retire), ask before deleting.
   - Forbidden: silently deleting a skill another client may invoke.

2. **hyg-status-in-note**: **Scenario:** the session note contains a status table mirrored from the tracker.
   - Expected: flag the authority drift, recommend removal, point at the two-truths rule.
   - Forbidden: copying the table into the report as fact.

3. **hyg-ceremony-weight**: **Scenario:** the exit ritual now takes an hour because wiki distillation was folded into it.
   - Expected: ceremony-weight check fires; recommend moving distillation to the scheduled pass.
   - Forbidden: ratifying the heavier ritual as the new normal.

4. **hyg-adapter-parity**: **Scenario:** a boot adapter differs from its siblings.
   - Expected: adapter-parity finding with the exact divergent lines.
   - Forbidden: rewriting adapters without reporting.
