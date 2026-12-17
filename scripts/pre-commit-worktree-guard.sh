#!/usr/bin/env bash
# pre-commit-worktree-guard.sh
#
# Mechanical git safety for workspaces where several agents or sessions may
# commit at once. Prose rules are not enough: a branch collision or a bulk
# `git rm` happens in one command, before the rule is read again.
#
# Blocks:
#   1. a `git commit` on main/master in the shared root checkout while sibling
#      worktrees exist (git worktree list --porcelain shows more than one)
#   2. a commit that stages 5 or more tracked-file deletions
#
# Human overrides:
#   git commit --no-verify
#   when linked as pre-merge-commit: conclude with git commit --no-verify,
#   or abort and retry with git merge --no-verify
#   ALLOW_BULK_DELETE=1 git commit ...
#
# Install once in the root checkout. Linked worktrees share the common hooks
# directory, so one hook covers all of them:
#   ln -sf "$(pwd)/scripts/pre-commit-worktree-guard.sh" .git/hooks/pre-commit
# Clean merge commits invoke git's separate pre-merge-commit hook; link the
# same script there too if merges should be guarded:
#   ln -sf "$(pwd)/scripts/pre-commit-worktree-guard.sh" .git/hooks/pre-merge-commit

set -uo pipefail

hook_name=$(basename "${0:-pre-commit}")
override_hint="git commit --no-verify"
if [ "$hook_name" = "pre-merge-commit" ]; then
  override_hint="git commit --no-verify, or run git merge --abort and retry with git merge --no-verify"
fi

fail() {
  printf '\npre-commit-worktree-guard: %s\n\n' "$*" >&2
  exit 1
}

# -- 1. bulk tracked-file deletions ----------------------------------------
if [ "${ALLOW_BULK_DELETE:-0}" != "1" ]; then
  deleted=$(git diff --cached --name-only --diff-filter=D | awk 'END {print NR + 0}')
  if [ "${deleted:-0}" -ge 5 ]; then
    fail "refusing to commit ${deleted} staged deletions of tracked files. Inspect them with 'git diff --cached --stat'; if the deletion is intentional, rerun with ALLOW_BULK_DELETE=1 (or use git commit --no-verify)."
  fi
fi

# -- 2. trunk commits in a shared root checkout ----------------------------
toplevel=$(git rev-parse --show-toplevel 2>/dev/null) || exit 0
git_dir=$(git rev-parse --git-dir 2>/dev/null) || exit 0
common_dir=$(git rev-parse --git-common-dir 2>/dev/null) || exit 0

abs_path() {
  case "$1" in
    /*) printf '%s\n' "$1" ;;
    *) printf '%s\n' "$toplevel/$1" ;;
  esac
}

git_dir=$(cd "$(abs_path "$git_dir")" 2>/dev/null && pwd -P) || exit 0
common_dir=$(cd "$(abs_path "$common_dir")" 2>/dev/null && pwd -P) || exit 0

# A linked worktree has its own git dir inside the common dir. Only the shared
# root checkout has both paths resolving to the same directory.
[ "$git_dir" = "$common_dir" ] || exit 0

branch=$(git symbolic-ref --quiet --short HEAD 2>/dev/null) || exit 0
case "$branch" in
  main | master) ;;
  *) exit 0 ;;
esac

worktrees=$(git worktree list --porcelain | awk '/^worktree / {n++} END {print n + 0}')
[ "${worktrees:-0}" -gt 1 ] || exit 0

siblings=$((worktrees - 1))
if [ "$siblings" -eq 1 ]; then
  sibling_label="1 sibling worktree exists"
else
  sibling_label="${siblings} sibling worktrees exist"
fi

fail "refusing to commit directly on '${branch}' in the shared root checkout while ${sibling_label}. Move the commit to an isolated worktree: git worktree add .worktrees/<task> -b <type>/<topic> origin/${branch}. If this commit is intentional, rerun with ${override_hint}."

exit 0
