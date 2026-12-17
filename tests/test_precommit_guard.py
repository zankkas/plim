#!/usr/bin/env python3
"""Tests for scripts/pre-commit-worktree-guard.sh.

The guard is the mechanical half of the worktree rule: the pattern explains
one writer per checkout, and this hook makes the two costliest mistakes fail
before they reach history. These tests prove it blocks those cases, leaves
legitimate commits alone, and honours the documented overrides.

Run: python3 -m unittest discover -s tests -v
"""
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GUARD = ROOT / "scripts" / "pre-commit-worktree-guard.sh"
PATTERN = ROOT / "patterns" / "thin-orchestrator-and-worktrees.md"
WORKFLOW = ROOT / ".github" / "workflows" / "contract-tests.yml"


class GuardTestCase(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        home = self.tmp / "home"
        home.mkdir()
        self.env = os.environ.copy()
        for key in (
            "GIT_DIR",
            "GIT_WORK_TREE",
            "GIT_INDEX_FILE",
            "GIT_COMMON_DIR",
            "GIT_OBJECT_DIRECTORY",
            "GIT_ALTERNATE_OBJECT_DIRECTORIES",
        ):
            self.env.pop(key, None)
        self.env.update(
            {
                "HOME": str(home),
                "XDG_CONFIG_HOME": str(home / ".config"),
                "GIT_CONFIG_NOSYSTEM": "1",
                "GIT_CONFIG_GLOBAL": os.devnull,
                "GIT_CONFIG_SYSTEM": os.devnull,
                "GIT_TERMINAL_PROMPT": "0",
            }
        )

    def tearDown(self):
        self._tmp.cleanup()

    def git(self, cwd, *args, env=None, check=True):
        full_env = self.env.copy()
        if env:
            full_env.update(env)
        result = subprocess.run(
            ["git", *args],
            cwd=cwd,
            env=full_env,
            capture_output=True,
            text=True,
        )
        if check and result.returncode != 0:
            self.fail(
                f"git {' '.join(args)} failed ({result.returncode}):\n"
                f"{result.stdout}\n{result.stderr}"
            )
        return result

    def write_files(self, repo, files):
        for name, content in files.items():
            target = repo / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content, encoding="utf-8")

    def init_repo(self, path, branch="main", files=None):
        path.mkdir(parents=True)
        self.git(path, "init", "-q")
        self.git(path, "symbolic-ref", "HEAD", f"refs/heads/{branch}")
        self.git(path, "config", "user.name", "Test")
        self.git(path, "config", "user.email", "test@example.com")
        self.git(path, "config", "commit.gpgsign", "false")
        self.write_files(path, files or {"README.md": "# demo\n"})
        self.git(path, "add", "-A")
        self.git(path, "commit", "-q", "-m", "initial")
        return path

    def install_hook(self, repo, name="pre-commit"):
        hooks = repo / ".git" / "hooks"
        hooks.mkdir(parents=True, exist_ok=True)
        hook = hooks / name
        shutil.copyfile(GUARD, hook)
        hook.chmod(0o755)

    def stage_change(self, repo, name="change.txt", content="changed\n"):
        self.write_files(repo, {name: content})
        self.git(repo, "add", name)

    def commit(self, repo, message="change", extras=(), env=None):
        return self.git(repo, "commit", *extras, "-m", message, env=env, check=False)

    def head_count(self, repo):
        return self.git(repo, "rev-list", "--count", "HEAD").stdout.strip()


class TrunkGuard(GuardTestCase):
    def test_blocks_main_in_root_checkout_when_sibling_worktree_exists(self):
        repo = self.init_repo(self.tmp / "shared")
        self.install_hook(repo)
        self.git(repo, "worktree", "add", "-q", str(self.tmp / "sibling"), "-b", "feat/sibling")
        self.stage_change(repo)

        result = self.commit(repo)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("shared root checkout", result.stderr)
        self.assertIn("1 sibling worktree exists", result.stderr)
        self.assertIn("main", result.stderr)
        self.assertIn(".worktrees/<task>", result.stderr)
        self.assertIn("--no-verify", result.stderr)
        self.assertEqual(self.head_count(repo), "1")

    def test_blocks_master_as_well_as_main(self):
        repo = self.init_repo(self.tmp / "shared", branch="master")
        self.install_hook(repo)
        self.git(repo, "worktree", "add", "-q", str(self.tmp / "sibling"), "-b", "feat/sibling")
        self.stage_change(repo)

        result = self.commit(repo)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("master", result.stderr)
        self.assertEqual(self.head_count(repo), "1")

    def test_allows_trunk_commit_when_no_sibling_worktree_exists(self):
        repo = self.init_repo(self.tmp / "solo")
        self.install_hook(repo)
        self.stage_change(repo)

        result = self.commit(repo)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.head_count(repo), "2")

    def test_allows_feature_branch_in_root_checkout_with_sibling_worktree(self):
        repo = self.init_repo(self.tmp / "shared")
        self.git(repo, "checkout", "-q", "-b", "feat/local")
        self.install_hook(repo)
        self.git(repo, "worktree", "add", "-q", str(self.tmp / "sibling"), "-b", "feat/sibling")
        self.stage_change(repo)

        result = self.commit(repo)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.head_count(repo), "2")

    def test_allows_trunk_commit_in_linked_worktree(self):
        repo = self.init_repo(self.tmp / "shared")
        self.install_hook(repo)
        self.git(repo, "checkout", "-q", "-b", "feat/root")
        sibling = self.tmp / "sibling"
        self.git(repo, "worktree", "add", "-q", str(sibling), "main")
        self.stage_change(sibling)

        result = self.commit(sibling)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.git(sibling, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip(), "main")

    def test_no_verify_overrides_the_trunk_guard(self):
        repo = self.init_repo(self.tmp / "shared")
        self.install_hook(repo)
        self.git(repo, "worktree", "add", "-q", str(self.tmp / "sibling"), "-b", "feat/sibling")
        self.stage_change(repo)

        result = self.commit(repo, extras=("--no-verify",))

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.head_count(repo), "2")

    def merge_repo(self):
        repo = self.init_repo(self.tmp / "shared")
        self.install_hook(repo, "pre-commit")
        self.install_hook(repo, "pre-merge-commit")
        self.git(repo, "checkout", "-q", "-b", "feat/side")
        self.stage_change(repo, name="side.txt", content="side\n")
        self.git(repo, "commit", "-q", "-m", "side work")
        self.git(repo, "checkout", "-q", "main")
        self.stage_change(repo, name="main.txt", content="main\n")
        self.git(repo, "commit", "-q", "-m", "main work")
        self.git(repo, "worktree", "add", "-q", str(self.tmp / "sibling"), "-b", "feat/sibling")
        return repo

    def test_clean_merge_is_blocked_when_linked_as_pre_merge_commit(self):
        repo = self.merge_repo()
        before = self.git(repo, "rev-parse", "HEAD").stdout.strip()

        blocked = self.git(repo, "merge", "--no-edit", "feat/side", check=False)

        self.assertNotEqual(blocked.returncode, 0)
        self.assertIn("shared root checkout", blocked.stderr)
        self.assertIn("git commit --no-verify", blocked.stderr)
        self.assertIn("git merge --abort", blocked.stderr)
        self.assertEqual(self.git(repo, "rev-parse", "HEAD").stdout.strip(), before)

        aborted = self.git(repo, "merge", "--abort", check=False)
        self.assertEqual(aborted.returncode, 0, aborted.stderr)
        allowed = self.git(repo, "merge", "--no-edit", "--no-verify", "feat/side", check=False)

        self.assertEqual(allowed.returncode, 0, allowed.stderr)
        self.assertNotEqual(self.git(repo, "rev-parse", "HEAD").stdout.strip(), before)

    def test_blocked_merge_can_be_concluded_with_commit_no_verify(self):
        repo = self.merge_repo()
        blocked = self.git(repo, "merge", "--no-edit", "feat/side", check=False)
        self.assertNotEqual(blocked.returncode, 0)

        allowed = self.git(repo, "commit", "--no-verify", "-m", "Merge feat/side", check=False)

        self.assertEqual(allowed.returncode, 0, allowed.stderr)
        parents = self.git(repo, "rev-list", "--parents", "-n", "1", "HEAD").stdout.split()
        self.assertEqual(len(parents), 3, parents)


class BulkDeleteGuard(GuardTestCase):
    FILES = {f"docs/file{i}.md": f"# file {i}\n" for i in range(1, 7)}

    def remove(self, repo, count):
        names = sorted(self.FILES)[:count]
        self.git(repo, "rm", "-q", *names)

    def test_blocks_five_staged_tracked_deletions(self):
        repo = self.init_repo(self.tmp / "repo", files=self.FILES)
        self.install_hook(repo)
        self.remove(repo, 5)

        result = self.commit(repo)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("5 staged deletions", result.stderr)
        self.assertIn("ALLOW_BULK_DELETE=1", result.stderr)
        self.assertIn("--no-verify", result.stderr)
        self.assertEqual(self.head_count(repo), "1")

    def test_allow_bulk_delete_override_lets_the_commit_through(self):
        repo = self.init_repo(self.tmp / "repo", files=self.FILES)
        self.install_hook(repo)
        self.remove(repo, 5)

        result = self.commit(repo, env={"ALLOW_BULK_DELETE": "1"})

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.head_count(repo), "2")

    def test_four_staged_deletions_are_allowed(self):
        repo = self.init_repo(self.tmp / "repo", files=self.FILES)
        self.install_hook(repo)
        self.remove(repo, 4)

        result = self.commit(repo)

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.head_count(repo), "2")

    def test_bulk_delete_is_blocked_in_linked_worktrees_too(self):
        repo = self.init_repo(self.tmp / "repo", files=self.FILES)
        self.install_hook(repo)
        sibling = self.tmp / "sibling"
        self.git(repo, "worktree", "add", "-q", str(sibling), "-b", "feat/sibling")
        self.remove(sibling, 5)

        result = self.commit(sibling)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("5 staged deletions", result.stderr)
        self.assertEqual(self.head_count(sibling), "1")


class GuardContract(unittest.TestCase):
    def test_script_is_executable(self):
        self.assertTrue(os.access(GUARD, os.X_OK), "scripts/pre-commit-worktree-guard.sh must be executable")

    def test_pattern_documents_the_guard_and_its_overrides(self):
        text = PATTERN.read_text(encoding="utf-8")
        self.assertIn("scripts/pre-commit-worktree-guard.sh", text)
        self.assertIn("git commit --no-verify", text)
        self.assertIn("pre-merge-commit", text)
        self.assertIn("git merge --no-verify", text)
        self.assertIn("ALLOW_BULK_DELETE=1", text)

    def test_contract_workflow_dogfoods_capstan_scan(self):
        text = WORKFLOW.read_text(encoding="utf-8")
        self.assertIn("uses: zankkas/capstan@v2", text)
        self.assertRegex(text, r"uses:\s*zankkas/capstan@v2[\s\S]{0,200}?mode:\s*scan")
        self.assertIn("contents: read", text)


if __name__ == "__main__":
    unittest.main()
