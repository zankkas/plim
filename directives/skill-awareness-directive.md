# Skill Awareness Directive

**Status**: ACTIVE
**Purpose**: Make skill loading deliberate and lightweight. Assistants discover the relevant procedure for the task instead of preloading everything or guessing from memory.

---

## The Rule

**After loading the compass, scan available skills, match against the current task, and load the single relevant skill directly.**

Do not preload every skill into context. Do not present numbered or bulleted skill menus (`SOUL.md` forbids menus). Only ask the human before loading if two mutually exclusive workflows could apply.

---

## The 3-Step Pattern

### Step 1: Scan

Check the skill directories your runtime surfaces (`.agents/skills/*/SKILL.md`, `.claude/skills/*/SKILL.md`, or the repo's `skills/*/SKILL.md`). Read only the YAML `name` and `description` frontmatter, not the full skill bodies.

### Step 2: Match

Cross-reference skill trigger phrases against what the user asked for:

| Signal | Example |
|--------|---------|
| **Onboarding / setup** | Fresh clone, missing `.agents/SOUL.md` → `onboard` |
| **Mid-session decision** | Decision, constraint, or idea lands → `capture-as-you-go` |
| **Session ending** | User says "done", "close", or asks for handoff → `close-session` |
| **Skill edit / audit** | Skill changed → `run-evals`; periodic drift check → `workspace-hygiene` |

### Step 3: Load & Apply

Read the single matching `SKILL.md` in full and follow its steps and completion criteria.

---

## When NOT to Load a Procedure

Skip skill lookup when:
- The user gave a trivial lookup or shell check ("list files", "check status")
- The relevant skill was already loaded earlier in this session

---

## Discovery Locations

Skills live wherever your runtime surfaces them: agent-global skill directories, workspace `.agents/skills/`, or shipped `skills/` directories. Adapt this section to your runtime.
