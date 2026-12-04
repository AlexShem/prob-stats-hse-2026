"""PreToolUse hook (Bash): git guardrails from CLAUDE.md, "Git workflow".

Everywhere:
  - never rename `main`;
  - no commits on `main` (except solution releases, schedule refreshes and finishing a merge);
  - no `git add -f`, and no `git add` of assessment content or build output (the repo is public).
In a cloud session, no command may mention assessment/{midterm,exam,quizzes} at all.
On the laptop: no pushing at all (Aleksandr pushes himself).
In a Claude Code cloud session (CLAUDE_CODE_REMOTE=true): the session may push its own
unit/, fix/, infra/ or claude/ branch, because that is the only way its work gets out.
Never main or gh-pages, never tags, deletions, --all/--mirror or force pushes.

The branch is checked in the folder the command actually runs in (`cd <dir> && ...`,
`git -C <dir> ...`), so commits in a git worktree are judged by the worktree's branch.
Exit 2 = block; the message goes to Claude.
"""
import json
import os
import re
import shlex
import subprocess
import sys
from pathlib import Path

REMOTE = os.environ.get("CLAUDE_CODE_REMOTE") == "true"
PUSHABLE = re.compile(r"^(unit|fix|infra|claude)/[\w.\-/]+$")
PROTECTED = {"main", "gh-pages"}
PRIVATE = re.compile(r"(^|/)(assessment/(midterm|exam|quizzes)|_output)(/|$)")


def block(msg):
    print(f"Blocked by repo hook: {msg}", file=sys.stderr)
    sys.exit(2)


def branch(where):
    r = subprocess.run(["git", "branch", "--show-current"], cwd=where, capture_output=True, text=True)
    return r.stdout.strip()


def git_args(p, where):
    """For a `git ...` command return (folder it runs in, args after `git` and any -C)."""
    try:
        words = shlex.split(p)
    except ValueError:
        words = p.split()
    if not words or words[0] != "git":
        return where, None
    words = words[1:]
    while len(words) >= 2 and words[0] == "-C":
        where = str(Path(where, os.path.expanduser(words[1])))
        words = words[2:]
    return where, words


def check_push(args, where):
    if not REMOTE:
        block("agents don't push. Aleksandr pushes himself. Tell him the branch is ready.")
    current = branch(where)
    if current in PROTECTED or not PUSHABLE.match(current):
        block(f"a cloud session may only push its own unit/, fix/, infra/ or claude/ branch, not `{current}`. "
              "Create one with `git switch -c` first.")
    bad = {"--tags", "--all", "--mirror", "--delete", "-d", "--force", "-f", "--prune"}
    if any(a in bad or a.startswith("--force") for a in args):
        block("no tags, deletions, --all/--mirror or force pushes from a cloud session.")
    refs = [a for a in args[1:] if not a.startswith("-")][1:]  # drop the remote name
    for ref in refs:
        src, _, dst = ref.lstrip("+").partition(":")
        if ref.startswith("+") or (not src and dst):
            block("no force pushes or deletions from a cloud session.")
        for name in (src, dst or src):
            name = name.removeprefix("refs/heads/")
            if name not in ("HEAD", current):
                block(f"a cloud session pushes only its current branch `{current}`, not `{ref}`.")


def check_add(args):
    if any(a in ("-f", "--force") or (re.fullmatch(r"-[a-zA-Z]+", a) and "f" in a) for a in args[1:]):
        block("no `git add -f`: ignored files are ignored on purpose (assessment content, build output).")
    for a in args[1:]:
        if PRIVATE.search(a.lstrip("./")):
            block("assessment content and build output never go into git; the GitHub repo is public.")


data = json.load(sys.stdin)
cmd = data.get("tool_input", {}).get("command", "")
where = data.get("cwd") or "."

if REMOTE and re.search(r"assessment/+(midterm|exam|quizzes)\b", cmd):
    # Edit/Write are blocked by guard_edit.py; this covers heredocs, python -c, cp, mv, cat ...
    block("quizzes, midterm and exam are laptop-only, never touched in a cloud session (the repo is public). "
          "Tell Aleksandr to do this on his laptop or through Remote Control.")

for part in re.split(r"&&|\|\||;|\n|\|", cmd):
    p = part.strip()
    m = re.match(r"cd\s+(\S+)$", p)
    if m:
        where = str(Path(where, os.path.expanduser(m.group(1).strip("'\""))))
        continue
    where_git, args = git_args(p, where)
    if not args:
        continue
    sub = args[0]
    if sub == "branch" and any(a in ("-m", "-M", "--move") for a in args) and (
            "main" in args or branch(where_git) == "main"):
        block("never rename `main`. Create a branch with `git switch -c <name>` instead.")
    if sub == "push":
        check_push(args, where_git)
    if sub == "add":
        check_add(args)
    if sub == "commit" and branch(where_git) == "main":
        git_dir = subprocess.run(["git", "rev-parse", "--absolute-git-dir"], cwd=where_git,
                                 capture_output=True, text=True).stdout.strip()
        merging = bool(git_dir) and (Path(git_dir) / "MERGE_HEAD").exists()
        allowed = re.search(r"Release S\d\d|[Ss]chedule", p)
        if not (merging or allowed):
            block("no commits straight to `main`. Create `unit/…`, `fix/…` or `infra/…` with `git switch -c` "
                  "and commit there. (Exceptions: 'Release SNN solutions', schedule refresh.)")
sys.exit(0)
