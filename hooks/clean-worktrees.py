#!/usr/bin/env python3
"""SessionStart hook: remove worktrees and local branches whose PR has merged.

The removal runs in the background and the next session start reports it.
List what would be removed: clean-worktrees.py --dry-run [repo]
"""
import fcntl
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

STATE = Path.home() / ".cache" / "nem-ai-kit"
REPORT = STATE / "worktrees-report.txt"
LOG = STATE / "worktrees.log"
# A session may still be open in a worktree right after its PR merges.
GRACE = timedelta(hours=24)


def run(*cmd, **options):
    # A command that hangs would hold the lock and stop every later cleanup.
    return subprocess.run(cmd, capture_output=True, text=True, timeout=600, **options)


def git(path, *args):
    return run("git", "-C", path, *args)


def worktrees(repo):
    blocks = git(repo, "worktree", "list", "--porcelain").stdout.strip().split("\n\n")
    return [dict((line + " ").split(" ", 1) for line in block.splitlines()) for block in blocks if block]


def merged_prs(repo):
    result = run("gh", "pr", "list", "--author", "@me", "--state", "merged", "--limit", "500",
                 "--json", "number,headRefName,headRefOid,mergedAt", cwd=repo)
    if result.returncode:
        raise RuntimeError(result.stderr.strip())
    cutoff = datetime.now(timezone.utc) - GRACE
    return [pr for pr in json.loads(result.stdout)
            if datetime.fromisoformat(pr["mergedAt"].replace("Z", "+00:00")) < cutoff]


def contains(repo, pr, head):
    if git(repo, "cat-file", "-e", pr["headRefOid"]).returncode:
        git(repo, "fetch", "--quiet", "origin", f"refs/pull/{pr['number']}/head")
    return git(repo, "merge-base", "--is-ancestor", head, pr["headRefOid"]).returncode == 0


def in_use(path):
    dirs = [line[1:] for line in run("lsof", "-a", "-d", "cwd", "-Fn").stdout.splitlines() if line.startswith("n")]
    if not dirs:
        raise RuntimeError("lsof listed no processes")
    return any(d == path or d.startswith(path + "/") for d in dirs)


def submodule_repos(path):
    return os.path.join(git(path, "rev-parse", "--absolute-git-dir").stdout.strip(), "modules")


def has_local_work(path):
    # Set as config, because submodules ignore the --untracked-files option.
    status = git(path, "-c", "status.showUntrackedFiles=normal", "status", "--porcelain", "--ignore-submodules=none")
    if status.returncode or status.stdout:
        return True
    # A submodule with its own .git folder is not in submodule_repos.
    if git(path, "submodule", "foreach", "--quiet", "--recursive", "test -f .git").returncode:
        return True
    # Reads the repositories directly, because a deinitialised submodule keeps its commits there.
    for folder, subfolders, files in os.walk(submodule_repos(path)):
        if "HEAD" not in files:
            continue
        subfolders[:] = [name for name in subfolders if name == "modules"]
        unpushed = run("git", f"--git-dir={folder}", "--work-tree=.", "log", "--oneline", "-1",
                       "HEAD", "--branches", "--glob=refs/stas[h]", "--not", "--remotes")
        if unpushed.returncode or unpushed.stdout:
            return True
    return False


def removable(repo):
    """Yield one worktree at a time, so each is checked right before it is removed."""
    linked = worktrees(repo)[1:]
    prs = merged_prs(repo) if linked else []
    for path in [tree["worktree"].strip() for tree in linked]:
        # Read again, because removing the previous worktree can take long enough for a new commit here.
        trees = {tree["worktree"].strip(): tree for tree in worktrees(repo)}
        tree = trees.get(path, {})
        if "branch" not in tree or "locked" in tree or any(other.startswith(path + "/") for other in trees):
            continue
        head, branch = tree["HEAD"].strip(), tree["branch"].strip().removeprefix("refs/heads/")
        pr = next((pr for pr in prs if pr["headRefName"] == branch and contains(repo, pr, head)), None)
        if pr and not in_use(path) and not has_local_work(path):
            yield path, branch, head, pr["number"]


def clean(repo):
    removed, failed = [], []
    for path, branch, head, number in removable(repo):
        # git refuses to remove a worktree that has submodule repositories unless forced.
        force = ["--force"] if os.path.isdir(submodule_repos(path)) else []
        result = git(repo, "worktree", "remove", *force, path)
        if result.returncode:
            failed.append(f"{path}: {result.stderr.strip()}")
            continue
        git(repo, "branch", "-D", branch)
        removed.append(branch)
        with LOG.open("a") as log:
            log.write(f"{datetime.now():%Y-%m-%d %H:%M} {path} {branch} {head} PR {number}\n")
    lines = []
    if removed:
        lines.append(f"Removed {len(removed)} merged worktrees and their local branches: {', '.join(removed)}. Log: {LOG}")
    if failed:
        lines.append("Could not fully remove, check by hand: " + "; ".join(failed))
    return "\n".join(lines)


def main():
    if sys.argv[1:2] == ["--dry-run"]:
        for path, branch, _, number in removable(sys.argv[2] if len(sys.argv) > 2 else os.getcwd()):
            print(f"{path}  {branch}  PR {number}")
        return
    STATE.mkdir(parents=True, exist_ok=True)
    if sys.argv[1:2] == ["--run"]:
        with (STATE / "worktrees.lock").open("w") as lock:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except BlockingIOError:
                return
            try:
                report = clean(sys.argv[2])
            except (RuntimeError, OSError, subprocess.TimeoutExpired) as error:
                report = f"Worktree cleanup stopped: {error}"
            if report:
                with REPORT.open("a") as file:
                    file.write(report + "\n")
        return
    cwd = json.load(sys.stdin).get("cwd", "")
    claimed = REPORT.with_suffix(f".{os.getpid()}")
    try:
        # Renaming lets only one of several sessions that start together show the report.
        REPORT.rename(claimed)
        print(json.dumps({"systemMessage": claimed.read_text().strip()}))
        claimed.unlink()
    except FileNotFoundError:
        pass
    trees = worktrees(cwd)
    if len(trees) > 1 and "github.com" in git(cwd, "remote", "get-url", "origin").stdout:
        # Detached, because deleting large worktrees can outlast the session.
        subprocess.Popen([sys.executable, __file__, "--run", trees[0]["worktree"].strip()], start_new_session=True,
                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


main()
