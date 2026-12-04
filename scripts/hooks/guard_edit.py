"""PreToolUse hook (Edit|Write).

- sources/ is read-only input (CLAUDE.md, "Working with sources"). Only sources/README.md and
  *.summary.md may be written.
- In a Claude Code cloud session (CLAUDE_CODE_REMOTE=true) no file under
  assessment/{midterm,exam,quizzes}/ may be written. The cloud VM is a clone of the PUBLIC
  repo and is thrown away, so a quiz drafted there would end up in a tracked file, a commit
  message or a PR. Assessment is drafted on the laptop only.
Exit 2 = block.
"""
import json
import os
import re
import sys
from pathlib import Path

data = json.load(sys.stdin)
path = Path(data.get("tool_input", {}).get("file_path", ""))
parts = path.parts
if "sources" in parts:
    if path.name == "README.md" or path.name.endswith(".summary.md"):
        sys.exit(0)
    print("Blocked by repo hook: sources/ is read-only. Adapt material into book/ or slides/ instead.", file=sys.stderr)
    sys.exit(2)
if os.environ.get("CLAUDE_CODE_REMOTE") == "true" and re.search(r"(^|/)assessment/(midterm|exam|quizzes)(/|$)", path.as_posix()):
    print("Blocked by repo hook: quizzes, midterm and exam are drafted on the laptop only, never in a cloud "
          "session. Tell Aleksandr to do this from his laptop or through Remote Control, and do not put the "
          "content in chat, a commit, a PR or any tracked file.", file=sys.stderr)
    sys.exit(2)
sys.exit(0)
