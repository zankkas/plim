# Thin Orchestrator and Worktrees

Two habits keep a multi-agent workspace from dissolving into wasted context and colliding writes. A session is either thin and coordinating, or it owns one domain; and any session that may write while another may write takes its own git worktree.

## The split

Sessions divide by concern.

- **The orchestrator** is thin. It holds the human's decisions, cross-domain conflicts, the live board, and what needs the human. It dispatches work and verifies what comes back. It does not read the domain files or do the domain work, because every file it loads is paid for on every later call and crowds out the work it is supposed to coordinate.
- **The domain worker** owns one domain or one issue. It reads that domain's files, works in its own worktree, writes its decisions to the domain's notes and issue, and returns. It is not also running the board.

When the orchestrator starts doing the work itself, the split has failed.

## The handoff

Chat is not the handoff. A decision lands in the domain's written record the moment it happens; the session posts a short status and any open decision on the owning issue. Other sessions read issues and notes, never transcripts.

### The `.handoff/` drop-box

When an orchestrator dispatches work to a separate worker session, do not copy-paste long prompts or verification logs through chat. Use a gitignored `.handoff/` directory on shared disk as ephemeral transport:

- **Brief in:** write one self-contained prompt per worker to `.handoff/prompts/<issue>-<worker>.md` (worktree path, exact scope, stop conditions, and required checks). Give the human a single launch line: `Read and execute .handoff/prompts/<issue>-<worker>.md`.
- **Report out:** the worker works in its own worktree, writes its complete verification output (commands, counts, diffs) to `.handoff/reports/<issue>-<worker>.md`, and ends chat with a three-line summary pointing to the report.
- **Verify across families:** the human replies `verify <issue>` to the orchestrator; the orchestrator reads the report and independently audits the worktree in a different model family.
- **Ephemeral only:** `.handoff/` is gitignored transport, never a source of truth and never a status mirror. Discard files once verified; live status stays on the tracker.

## One writer per checkout

Several agents on several surfaces write at once. Sharing one checkout switches branches under each other: commits land on another agent's branch, a push reports success against a ref nobody advanced, and files appear to vanish.

- Start each writing session in a worktree inside the workspace, named after the track or issue: `git worktree add .worktrees/<task> -b <type>/<topic> origin/<trunk>`.
- Work, commit, and push the branch; merge to the trunk; then remove the worktree. A worktree outside the workspace splits the one shared mental model and is a defect.
- Before committing, confirm the branch. After pushing, confirm the remote ref moved with `git log --oneline -1 origin/<trunk>`. A push exit code is not evidence; the remote ref is.
- Nothing may remain reachable from no remote ref.

## Mechanical enforcement

Prose rules only work while the agent remembers them. A branch collision or a careless `git rm` happens in one command, before any rule is re-read. The workspace therefore ships a generic pre-commit hook, [`scripts/pre-commit-worktree-guard.sh`](../scripts/pre-commit-worktree-guard.sh), that refuses two mistakes at commit time:

- **Trunk commits in a shared root checkout.** When `git worktree list --porcelain` shows more than one worktree, a `git commit` on `main` or `master` from the shared root checkout is refused, and the message names the `.worktrees/<task>` remedy. Linked worktrees and single-checkout repos are unaffected.
- **Bulk tracked-file deletions.** Five or more staged `D` entries in one commit are refused so an accidental cleanup cannot silently erase tracked files.

Install the hook once in the root checkout; linked worktrees share the common hooks directory, so one hook covers all of them:

```sh
ln -sf "$(pwd)/scripts/pre-commit-worktree-guard.sh" .git/hooks/pre-commit
```

Clean merge commits invoke git's separate `pre-merge-commit` hook and are not intercepted by `pre-commit`. To guard those too, link the same script there as well:

```sh
ln -sf "$(pwd)/scripts/pre-commit-worktree-guard.sh" .git/hooks/pre-merge-commit
```

A refused merge stays in progress: conclude it with `git commit --no-verify` once the staged result is reviewed, or run `git merge --abort` and retry with `git merge --no-verify`. For a refused `git commit`, the human override is `git commit --no-verify`; a deliberate bulk deletion can pass with `ALLOW_BULK_DELETE=1`. The hook is local and mechanical, not a replacement for review or the contract tests: `.github/workflows/contract-tests.yml` runs the doctor, the contract tests, and the [capstan](https://github.com/zankkas/capstan) v2 secret scan on every push to `main` and every pull request.

## Tracks and chunks

Work with more than one seam runs as a track: a lead decomposes, one builder per card in its own worktree, a separate QA that can reject, then the human gate. Single-seam work stays a chunk, because the ceremony costs more than it protects. Never let the agent that wrote a card grade it, and never let judgment be the only check (see [ADR-0005](../decisions/ADR-0005-cross-family-verification-and-proof-over-promise.md)).

## What this is not

- Not a command to split every small edit. A one-file change with one writer needs a worktree only when another agent may write at the same time.
- Not a status copy. The board stays the only live status; the orchestrator's memory is not a second tracker.
- Not a ban on conversation. The human talks to whichever session owns the question; the written record is what survives.

## Why it works

Context is a budget. The orchestrator stays cheap and sharp because it never carries domain detail; each worker gets a clean, full context for its own slice. Worktrees remove the shared mutable checkout, so parallelism stops producing cross-branch commits and phantom pushes. And a brief-in-a-file, report-in-a-file handoff is auditable: the report names the commands, and the next model family can rerun them.
