# ADR-0005: Cross-family verification and proof over promise

## Status

Accepted (2026-12-11)

## Context

An agent is a poor judge of its own work. A builder that reports `GATE: pass` can be wrong while the tree is empty, and a reviewer that shares the writer's model family shares its training, its habits, and its blind spots. Asking the same intelligence to check what it just produced produces agreement, not verification.

Two failures get mixed together. The first is who checks: one family verifies its own output. The second is what counts as a pass: a confident reading, a summary, or a model's verdict is treated as evidence even though no command ran and nothing was re-read.

A workspace that cannot tell a claim from a check will report green while the work is missing.

## Decision

Separate the writer from the reviewer, and make the check stronger than the opinion.

1. **A writer never verifies its own artifact.** Every review, grade, or acceptance decision runs in an agent from a different model family than the one that wrote the artifact. When only one family is available, the artifact is checked by a deterministic gate or by a human; without one of those, its state is **unverified**.
2. **Judgment never passes without a deterministic check.** A reviewer may explain, prioritize, and reject, but acceptance rests on evidence a machine can rerun: tests, the doctor, schema validation, link checks, or a live read-back of the changed state. "Looks good", `GATE: pass`, and a model summary are not evidence.
3. **Report what ran, not what is likely.** A claim names the command and its result. If no check covers the claim, say so and mark it unverified. A missing or failed check blocks the claim even when the author is confident.
4. **Choose the verifier from the difference, not from memory.** A verifier is selected to be a different family from the writer, using a dated price and benchmark snapshot rather than vendor impression. The recorded route stays inspectable so a later reader can see why that pair was used.

Proof over promise means the default answer to "did it work?" is a command someone else can rerun, not a sentence from the agent that did the work.

## Consequences

- Verification costs more than self-review: a second family, or a second process, or a human. That is the price of a pass that means something.
- Single-provider setups still work, but only behind a deterministic gate or a human sign-off. Without either, nothing is reported as passed.
- Review instructions carry commands, not just a diff. A review that cannot name its check is an opinion.
- The quality of a pass is bounded by its check. A weak check produces a weak green, so checks live in the repo and are reviewed like code.
- A failed or absent check is a result. It belongs in the report, not in a retry loop that hides it.
