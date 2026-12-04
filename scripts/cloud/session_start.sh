#!/usr/bin/env bash
# SessionStart hook (.claude/settings.json). Does nothing on the laptop.
# In a Claude Code cloud session: installs the Python environment and prints the cloud
# rules; what it prints is added to Claude's context at the start of the session.
[ "$CLAUDE_CODE_REMOTE" = "true" ] || exit 0
cd "${CLAUDE_PROJECT_DIR:-.}" || exit 0

uv sync --quiet >/dev/null 2>&1 || echo "WARNING: \`uv sync\` failed; builds will not work until it does."

missing=""
for t in quarto xelatex make pdftotext node; do command -v "$t" >/dev/null || missing="$missing $t"; done
[ -n "$missing" ] && echo "WARNING: missing in this cloud environment:$missing. The environment's setup script (scripts/cloud/setup.sh) did not run or failed. Tell Aleksandr; builds will fail."

cat <<'MSG'
This is a Claude Code CLOUD session on a clone of the PUBLIC GitHub repo. Extra rules (CLAUDE.md, "Cloud sessions"):
- Never commit or push anything under _output/ (the print copy holds unreleased solutions and board cues). Build only to check that things compile.
- No quiz, midterm or exam work here, and never write assessment content into chat, commits, PRs or tracked files. Tell Aleksandr to do it on his laptop.
- Work on a unit/, fix/ or infra/ branch and push only that branch. Never main or gh-pages, never tags. Aleksandr reviews and merges on his laptop.
- Aleksandr cannot open files from this VM. Report what changed, the branch name, and which PDFs he should look at after `git pull` + `make book print` on his laptop.
MSG
exit 0
