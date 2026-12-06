# Spec Location Directive

**Status**: ACTIVE
**Purpose**: Standardize where specs are created

---

## The Rule

When your workspace uses spec and strategy directories (configured in `.agents/compass.md`, defaulting to `_spec/` and `_strategy/` when enabled), **all specs go in `{specs_dir}/{project}/{status}/{feature-name}/`**, never in the strategy folder or `.agents/`.

- `{specs_dir}/` (default `_spec/`) → executable specs (requirements.md, design.md, tasks.md)
- `{strategy_dir}/{project}-STRATEGY.md` (default `_strategy/`) → strategic vision only
- `{strategy_dir}/` → research and strategic analysis only

If your workspace omits `specs_dir` / `strategy_dir` from `.agents/compass.md`, skip this layout until you add them.

## Structure

```
_spec/{project}/{status}/{feature-name}/
├── requirements.md
├── design.md
└── tasks.md
```

For projects that need orchestration-level detail, add a `blueprints/` subfolder holding the scrutinized, detail-rich task blueprints. Not every project earns blueprints. Projects that need consolidation and stability do.

<!-- The principle: specs are executable work inputs, strategy is direction.
     They live in different places so the agent never treats a strategy note
     as something to implement, or a spec as something to debate. -->
