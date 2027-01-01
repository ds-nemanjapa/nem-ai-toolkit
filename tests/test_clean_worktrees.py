import json
import os
import shutil
import subprocess
import tempfile
import time
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

HOOK = Path(__file__).resolve().parent.parent / "hooks" / "clean-worktrees.py"


class CleanWorktrees(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.repo = self.root / "repo"
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.env = {
            "PATH": f"{self.bin}:{os.environ['PATH']}",
            "HOME": str(self.root),
            "GIT_CONFIG_GLOBAL": str(self.root / "gitconfig"),
            "GIT_CONFIG_NOSYSTEM": "1",
        }
        self.git(self.root, "config", "--global", "user.name", "t")
        self.git(self.root, "config", "--global", "user.email", "t@example.com")
        self.git(self.root, "config", "--global", "protocol.file.allow", "always")
        self.git(self.root, "init", "-q", "-b", "main", str(self.repo))
        self.git(self.repo, "remote", "add", "origin", "git@github.com:o/r.git")
        (self.repo / ".gitignore").write_text("*.log\n")
        self.git(self.repo, "add", ".")
        self.git(self.repo, "commit", "-qm", "init")
        self.prs = []
        self.fake("lsof", "echo n/")

    def fake(self, name, body):
        path = self.bin / name
        path.write_text(f"#!/bin/sh\n{body}\n")
        path.chmod(0o755)

    def git(self, cwd, *args):
        return subprocess.run(["git", "-C", str(cwd), *args], env=self.env, check=True,
                              capture_output=True, text=True).stdout.strip()

    def worktree(self, name, merged_hours_ago=48):
        path = self.root / name
        self.git(self.repo, "worktree", "add", "-q", "-b", name, str(path))
        self.git(path, "commit", "-q", "--allow-empty", "-m", name)
        if merged_hours_ago is not None:
            merged = datetime.now(timezone.utc) - timedelta(hours=merged_hours_ago)
            self.prs.append({"number": len(self.prs) + 1, "headRefName": name,
                             "headRefOid": self.git(path, "rev-parse", "HEAD"),
                             "mergedAt": merged.strftime("%Y-%m-%dT%H:%M:%SZ")})
        return path

    def run_hook(self, *args, stdin="", cwd=None):
        (self.root / "prs.json").write_text(json.dumps(self.prs))
        if not (self.bin / "gh").exists():
            self.fake("gh", f"cat '{self.root}/prs.json'")
        return subprocess.run(["python3", str(HOOK), *args], cwd=cwd or self.repo, env=self.env,
                              input=stdin, capture_output=True, text=True, check=True).stdout

    def report(self):
        return json.loads(self.run_hook(stdin=json.dumps({"cwd": str(self.root)})))["systemMessage"]

    def branches(self):
        return self.git(self.repo, "branch", "--format=%(refname:short)").split()

    def assert_kept(self, path):
        self.run_hook("--run", str(self.repo))
        self.assertTrue(path.exists())
        self.assertIn(path.name, self.branches())

    def test_removes_merged_worktree_and_branch(self):
        path = self.worktree("done")
        (path / "build.log").write_text("ignored")
        self.run_hook("--run", str(self.repo))
        self.assertFalse(path.exists())
        self.assertEqual(self.branches(), ["main"])

    def test_removes_worktree_behind_the_merged_head(self):
        path = self.worktree("behind")
        self.git(path, "reset", "-q", "--hard", "HEAD~1")
        self.run_hook("--run", str(self.repo))
        self.assertFalse(path.exists())

    def test_keeps_worktree_without_merged_pr(self):
        self.assert_kept(self.worktree("open", merged_hours_ago=None))

    def test_keeps_recently_merged(self):
        self.assert_kept(self.worktree("fresh", merged_hours_ago=1))

    def test_keeps_modified_file(self):
        path = self.worktree("modified")
        (path / ".gitignore").write_text("changed")
        self.assert_kept(path)

    def test_keeps_untracked_file_even_when_git_hides_them(self):
        self.git(self.root, "config", "--global", "status.showUntrackedFiles", "no")
        path = self.worktree("untracked")
        (path / "notes.txt").write_text("mine")
        self.assert_kept(path)

    def test_keeps_commit_missing_from_pr(self):
        path = self.worktree("ahead")
        self.git(path, "commit", "-q", "--allow-empty", "-m", "later")
        self.assert_kept(path)

    def test_keeps_locked(self):
        path = self.worktree("locked")
        self.git(self.repo, "worktree", "lock", str(path))
        self.assert_kept(path)

    def test_keeps_worktree_in_use(self):
        path = self.worktree("busy")
        self.fake("lsof", f"echo 'n{path}/sub'")
        self.assert_kept(path)

    def test_keeps_everything_when_processes_cannot_be_listed(self):
        path = self.worktree("unknown")
        self.fake("lsof", "exit 1")
        self.assert_kept(path)

    def add_submodule(self, path):
        lib = self.root / "lib"
        self.git(self.root, "init", "-q", "-b", "main", str(lib))
        self.git(lib, "commit", "-q", "--allow-empty", "-m", "lib")
        self.git(path, "submodule", "--quiet", "add", str(lib), "lib")
        self.git(path, "commit", "-qm", "sub")
        self.prs[-1]["headRefOid"] = self.git(path, "rev-parse", "HEAD")
        return path / "lib"

    def test_removes_worktree_with_clean_submodule(self):
        path = self.worktree("sub")
        self.add_submodule(path)
        self.run_hook("--run", str(self.repo))
        self.assertFalse(path.exists())

    def test_keeps_worktree_with_unpushed_submodule_branch(self):
        path = self.worktree("subwork")
        sub = self.add_submodule(path)
        self.git(sub, "switch", "-qc", "wip")
        self.git(sub, "commit", "-q", "--allow-empty", "-m", "wip")
        self.git(sub, "switch", "-q", "--detach", "main")
        self.assert_kept(path)

    def test_keeps_file_created_while_another_worktree_is_removed(self):
        self.worktree("first")
        path = self.worktree("second")
        self.add_submodule(path)
        self.during_removal_of_first(f"echo mine > '{path}/notes.txt'")
        self.assert_kept(path)
        self.assertFalse((self.root / "first").exists())

    def test_keeps_worktree_with_submodule_stash(self):
        path = self.worktree("substash")
        sub = self.add_submodule(path)
        (sub / "file").write_text("one")
        self.git(sub, "stash", "-q", "--include-untracked")
        self.assert_kept(path)

    def test_keeps_untracked_submodule_file_even_when_git_hides_them(self):
        self.git(self.root, "config", "--global", "status.showUntrackedFiles", "no")
        path = self.worktree("subuntracked")
        (self.add_submodule(path) / "notes.txt").write_text("mine")
        self.assert_kept(path)

    def test_keeps_unpushed_commit_of_deinitialised_submodule(self):
        path = self.worktree("subdeinit")
        sub = self.add_submodule(path)
        self.git(sub, "switch", "-qc", "wip")
        self.git(sub, "commit", "-q", "--allow-empty", "-m", "wip")
        self.git(path, "submodule", "--quiet", "deinit", "-f", "lib")
        self.assert_kept(path)

    def test_keeps_worktree_that_contains_another(self):
        path = self.worktree("outer")
        inner = path / "inner.log"
        self.git(self.repo, "worktree", "add", "-q", "-b", "inner", str(inner))
        (inner / "notes.txt").write_text("mine")
        self.assert_kept(path)

    def test_reports_what_a_failed_removal_leaves_behind(self):
        path = self.worktree("readonly")
        cache = path / "cache.log"
        cache.mkdir()
        (cache / "module").write_text("x")
        cache.chmod(0o555)
        self.addCleanup(cache.chmod, 0o755)
        self.run_hook("--run", str(self.repo))
        self.assertTrue((cache / "module").exists())
        self.assertIn(str(path), self.report())

    def during_removal_of_first(self, command):
        real = shutil.which("git")
        self.fake("git", f"""case "$*" in *"worktree remove"*first) {command.replace('git ', real + ' ')};; esac
exec '{real}' "$@\"""")

    def test_keeps_commit_made_while_another_worktree_is_removed(self):
        self.worktree("first")
        path = self.worktree("second")
        self.during_removal_of_first(f"git -C '{path}' commit -q --allow-empty -m late")
        self.assert_kept(path)

    def test_keeps_worktree_nested_while_another_is_removed(self):
        self.worktree("first")
        path = self.worktree("second")
        self.during_removal_of_first(f"git -C '{self.repo}' worktree add -q -b inner '{path}/inner.log'")
        self.assert_kept(path)

    def test_keeps_submodule_with_its_own_git_folder(self):
        path = self.worktree("subown")
        lib = self.root / "lib"
        self.git(self.root, "init", "-q", "-b", "main", str(lib))
        self.git(lib, "commit", "-q", "--allow-empty", "-m", "lib")
        self.git(self.root, "clone", "-q", str(lib), str(path / "lib"))
        self.git(path, "submodule", "--quiet", "add", str(lib), "lib")
        self.git(path, "commit", "-qm", "sub")
        self.prs[-1]["headRefOid"] = self.git(path, "rev-parse", "HEAD")
        self.assert_kept(path)

    def test_removes_worktree_with_clean_deinitialised_submodule(self):
        path = self.worktree("subgone")
        self.add_submodule(path)
        self.git(path, "submodule", "--quiet", "deinit", "-f", "lib")
        self.run_hook("--run", str(self.repo))
        self.assertFalse(path.exists())

    def test_removes_worktree_when_the_merged_head_is_only_on_github(self):
        remote = self.root / "remote"
        path = self.worktree("updated")
        self.git(self.root, "clone", "-q", "--bare", str(self.repo), str(remote))
        other = self.root / "other"
        self.git(self.root, "clone", "-q", "-b", "updated", str(remote), str(other))
        self.git(other, "commit", "-q", "--allow-empty", "-m", "update branch")
        self.git(other, "push", "-q", "origin", "HEAD:refs/pull/1/head")
        self.prs[0]["headRefOid"] = self.git(other, "rev-parse", "HEAD")
        self.git(self.repo, "remote", "set-url", "origin", str(remote))
        self.run_hook("--run", str(self.repo))
        self.assertFalse(path.exists())

    def test_report_keeps_an_unread_one(self):
        self.worktree("one")
        self.run_hook("--run", str(self.repo))
        self.worktree("two")
        self.run_hook("--run", str(self.repo))
        message = self.report()
        self.assertIn("one", message)
        self.assertIn("two", message)

    def test_dry_run_lists_and_removes_nothing(self):
        path = self.worktree("done")
        self.assertIn(str(path), self.run_hook("--dry-run", str(self.repo)))
        self.assertTrue(path.exists())

    def test_session_start_removes_in_background_and_reports_once(self):
        path = self.worktree("done")
        other = self.worktree("other", merged_hours_ago=None)
        event = json.dumps({"cwd": str(other)})
        self.assertEqual(self.run_hook(stdin=event), "")
        deadline = time.time() + 20
        report = ""
        while not report and time.time() < deadline:
            time.sleep(0.2)
            report = self.run_hook(stdin=event)
        self.assertFalse(path.exists())
        self.assertIn("done", json.loads(report)["systemMessage"])
        self.assertEqual(self.run_hook(stdin=event), "")

    def test_reports_github_failure(self):
        path = self.worktree("done")
        self.fake("gh", "echo 'not logged in' >&2; exit 1")
        self.run_hook("--run", str(self.repo))
        self.assertTrue(path.exists())
        self.assertIn("not logged in", self.report())


if __name__ == "__main__":
    unittest.main()
