# Plan: running this repo in Claude Code cloud sessions

Status (2026-12-04, branch `infra/cloud-sessions`):

- **Done in the repo:**
  - Phase 1 scripts (`scripts/cloud/setup.sh`, the SessionStart hook)
  - Phase 2 hooks and the CI alarm (`.github/workflows/leak-guard.yml`)
  - Phase 3: `quarto-authoring` committed, memory moved to `.claude/rules/teaching-decisions.md`
  - Phase 4 docs (CLAUDE.md "Cloud sessions", WORKFLOW.md "Working from the cloud")
  - D1 is taken as (a): laptop only. D2 as "keep course branch names". D4 as "commit a copy". Revert the matching commit to choose otherwise.
- **Still open, for Aleksandr:**
  - Phase 0 smoke test. The TeX package list in `setup.sh` is untested in the cloud.
  - Create the cloud environment.
  - D3 GitHub ruleset.
  - D5 `anti-ai` on the account.
  - Phase 5 trial run.
  - Push and merge this branch: cloud sessions only see what is on GitHub `main`.

Docs checked 2026-12-04:
[Claude Code on the web](https://code.claude.com/docs/en/claude-code-on-the-web.md),
[cloud environments](https://code.claude.com/docs/en/cloud-environments.md),
[hooks](https://code.claude.com/docs/en/hooks.md),
[settings](https://code.claude.com/docs/en/settings.md),
[skills](https://code.claude.com/docs/en/skills.md),
[memory](https://code.claude.com/docs/en/memory.md),
[Remote Control](https://code.claude.com/docs/en/remote-control.md).

## How a cloud session works (the parts that matter here)

- It clones the **GitHub** repo at a chosen branch into a fresh Ubuntu 24.04 VM (4 vCPU, 16 GB, 30 GB disk). Untracked and gitignored files never arrive. `claude --cloud "task"` (the old name was `--remote`) clones your current branch *as pushed*, so push first.
- Each task gets its own branch. Git goes through a GitHub proxy. The proxy blocks tags and branch deletions, but it does **not** restrict which branches a push can update. `gh pr` / `gh issue` (GraphQL) return 403. Use the "Create PR" button or `gh api`.
- **Loaded from the repo:** `CLAUDE.md`, `.claude/settings.json` (hooks, permissions), `.claude/agents/`, `.claude/skills/`, `.claude/rules/`, `.mcp.json`.
- **Not loaded:** everything in `~/.claude`, which means user skills, user settings, user `CLAUDE.md`, plugins enabled only there, and auto-memory, which is machine-local.
- **Skills enabled on the claude.ai account** do load (claude.ai/customize/skills).
- Environment (set on claude.ai/code, `/remote-env` in the CLI): network level (None / Limited / Full), extra allowed domains, environment variables, and a **setup script**.
  - The setup script runs as root before Claude starts, so `apt install` works.
  - If it finishes in about 5 minutes, the filesystem is snapshotted and reused for about 7 days.
  - Environment variables are readable by anyone using the environment, so no secrets go in them.
- `SessionStart` hooks in `.claude/settings.json` run in cloud and locally on every start and resume. `$CLAUDE_CODE_REMOTE` is `"true"` only in cloud.
- The default "Limited" allowlist includes PyPI, npm, GitHub (including release downloads), Ubuntu apt mirrors, `*.googleapis.com` and Google Fonts.
  - Not included: `mirror.ctan.org`, `cdn.jsdelivr.net`, `astral.sh`, `deb.debian.org`.
  - Domains can be added.
- Image already has Python 3 + `uv`, Node 22 + npm, Chrome for Testing at `/usr/bin/google-chrome` (`$CHROME_PATH`), git, gh. It does **not** list Quarto, TeX, `make` or poppler.
- There is **no file download** from a cloud session. You see output only through what is pushed, or by teleporting / pulling the branch to the laptop.
- `claude --teleport` pulls a cloud session into the local terminal. It needs a clean working tree, the same repo and a pushed branch.
- Remote Control does the opposite: the session runs on the laptop and you drive it from the browser or phone. `remoteControlAtStartup` is already on in the user settings.

## What ties this repo to the laptop today

| Dependency | Where it lives now | In a cloud session |
|---|---|---|
| Quarto 1.10.18 | system install | missing, install in setup script |
| xelatex + KOMA-Script (`scrbook`, `scrreprt`), DejaVu Sans Mono | `texlive-full` via apt | missing, install a subset via apt (CTAN is not allowlisted) |
| `pdftotext` (`make check`), `make` | apt | likely missing, apt |
| Python 3.14 + packages | `uv`, `.venv` | `uv sync` (Python 3.14 cached by the setup script) |
| Headless Chrome for slide PDFs | `~/.local/share/quarto/chrome-headless-shell` | `slides_snapshot.py` falls back to `which google-chrome`, which exists. Verify it prints correctly |
| MathJax 4 + Source Sans copies | `~/.cache/prob-stats-*`, fetched with npm | npm is allowlisted, so the script refetches them. Verify |
| `quarto-authoring` skill (named in 3 agents' frontmatter) | `~/.claude/skills` (user level) | **not loaded** |
| `anti-ai` skill | user level, and also synced from the claude.ai account | probably loads via the account. Confirm |
| Auto-memory (6 feedback files the agents rely on) | `~/.claude/projects/…/memory/` | **not loaded** |
| Git guard hook | `.claude/settings.json` blocks every `git push` | **blocks the cloud session from delivering anything** |
| Midterm, exam, quizzes | gitignored `assessment/{midterm,exam,quizzes}/` | **never arrive, and must never be pushed** |
| Print copy review, `make publish`, `make schedule` from a new `.xls` | laptop | stay on the laptop |

## Hard rules for cloud work

1. **Assessment content never touches the public repo.** Students would find quizzes, midterm and exam solutions. Cloud sessions in the public repo cannot see these folders, and that is how it stays.
2. **Nothing under `_output/` is ever committed or pushed.** There is no download button, so committing PDFs looks like the obvious workaround, and it is the one real leak path. The lecturer print copy (`make print`) holds every unreleased solution and all board cues, and any pushed branch of a public repo is public. Cloud sessions build only to check that things compile. Aleksandr reads PDFs on the laptop after `git pull`, or through Remote Control.
3. `main` and `gh-pages` are protected on GitHub (see Phase 2), because the proxy does not stop a session from pushing to them.
4. Publishing (`make publish`) stays a laptop-only action. It pushes tags, which the proxy rejects anyway.

(Pre-existing, unchanged by cloud: seminar solutions sit in the public `.qmd` sources before release. The `sol` filter only hides them on the site.)

## Decisions needed from Aleksandr

- **D1. Assessment.**
  - (a) Laptop / Remote Control only. **Recommended**: no setup and no exposure, and Remote Control already gives phone access.
  - (b) A separate **private** GitHub repo for `assessment/` with its own cloud environment.
    - Its `_quarto.yml` includes `../_shared/preamble.tex`, so it would need its own copy of the preamble and macros.
    - Never open it in a multi-repo session together with the public repo. Multi-repo sessions skip repo hooks, and nothing would stop content being copied across.
- **D2. Branch naming in the cloud.** Keep `unit/…`, `fix/…`, `infra/…` (the session is told to rename its branch before pushing), or accept the cloud's own branch names and rename when merging. Recommended: keep the course names, so CLAUDE.md stays true.
- **D3. GitHub ruleset** on `main` and `gh-pages` (no direct pushes, admin bypass so `make publish` still works). This is a change on GitHub, so Aleksandr applies it, or Claude does it with his explicit OK.
- **D4. `quarto-authoring` skill.** It is third-party: posit-dev/skills, MIT licence, © Posit PBC, written by Mickaël Canouil. Either commit a copy with its licence to `.claude/skills/quarto-authoring/` (simple, versioned with the repo) or upload it to the claude.ai account. Recommended: commit it.
- **D5. `anti-ai` skill.** It is personal and should stay off a public repo. Check at claude.ai/customize/skills that it is enabled on the account.

## Phases

### Phase 0: smoke test (one throwaway cloud session, ~15 min). PASSED 2026-12-04

Result:
- Environment "prob-stats-hse-2026": Limited network + package managers, no extra domains, the setup script pasted in, this repo only.
- `make book print check` gave ALL PASS: 12 chapter PDFs, 6 decks as HTML and PDF, no missing `.sty`, no leaks, references resolve. The apt TeX list is enough.
- `make snapshot L=L05-…` gave 55 pages with correct maths, fonts and plots.
- The startup hook printed the rules. The apt TeX install finished in under a minute.
- Two findings, both fixed:
  - The setup script cached Python 3.13, but the repo uses 3.14. It now installs 3.14.
  - `make snapshot` rewrote the tracked `slides/_freeze/L05-…/`. Quarto always re-runs the code when it renders a single file, and the plot bytes differ in the cloud. The rule is in CLAUDE.md "Cloud sessions".

Original checklist:

Create a cloud environment "prob-stats" (network: Limited + package managers, no setup script yet) and start one session on `main` that only runs checks:

- `check-tools`, `python3 --version`, `uv --version`, `node --version`, `google-chrome --version`, `which make pdftotext quarto xelatex`
- `curl -sI` against: github.com (Quarto release .deb), pypi.org, registry.npmjs.org, fonts.googleapis.com, cdn.jsdelivr.net, mirror.ctan.org
- `time apt-get install -y texlive-xetex texlive-latex-extra texlive-fonts-recommended fonts-dejavu poppler-utils make`. This is the key timing: does setup fit in the ~5-minute cache window?
- `uv sync` (does it get Python 3.14?)
- After installing the apt TeX subset and the pinned Quarto .deb, run `make print` (the heaviest PDF path: `scrreprt`, 5.5 cm margin) and `make book`, and record which LaTeX packages are missing. The laptop has `texlive-full`, so only a real render shows whether the subset is enough.

The result decides the setup script in Phase 1. Nothing is pushed.

### Phase 1: toolchain (setup script + SessionStart hook)

- `scripts/cloud/setup.sh`: the master copy of the environment's setup script, pasted into the environment dialog.
  - It must be self-contained, because the repo may not be cloned yet when it runs.
  - It installs: Quarto **1.10.18** (pinned, to match the laptop and `_freeze/`) from the GitHub .deb; the apt TeX subset; fonts-dejavu; poppler-utils; make.
  - It stays under ~5 minutes. If the apt TeX install is too slow, fall back to TinyTeX with `mirror.ctan.org` added to the allowed domains, or trim the package list.
- `scripts/cloud/session_start.sh`, wired as a `SessionStart` hook (`startup|resume`). It does nothing unless `CLAUDE_CODE_REMOTE=true`. In the cloud it runs `uv sync` and pre-fetches the MathJax/font caches with npm.
- Done when `make book print check lint` passes in a fresh cloud session.

### Phase 2: guardrails for cloud

- `scripts/hooks/guard_bash.py`:
  - Locally, unchanged (no pushes).
  - When `CLAUDE_CODE_REMOTE=true`, allow `git push` only of the current branch, only if it matches `unit/|fix/|infra/|claude/`, and never `main`, `gh-pages` or tags.
  - Fix an existing bug: the hook checks the branch of the session's starting folder, not of the folder the command runs in (`cd <worktree> && git commit`, `git -C`). It blocked committing this plan on `infra/cloud-sessions` in a worktree because the main checkout was on `main`.
  - Everywhere, block `git add -f`/`--force` and any `git add` that names `assessment/midterm|exam|quizzes` or anything under `_output/`.
- `scripts/hooks/guard_edit.py`: when `CLAUDE_CODE_REMOTE=true`, block any write under `assessment/{midterm,exam,quizzes}/`. A cloud VM is thrown away, so a quiz drafted there would sooner or later be moved to a tracked path or pasted into a PR body. Both are public.
- `.github/workflows/leak-guard.yml`: fails a push or PR if any tracked file is under `assessment/{midterm,exam,quizzes}/` or `*/_output/`. This is a second line of defence that also covers mistakes made on the laptop.
- GitHub ruleset on `main` and `gh-pages` (D3).

### Phase 3: skills and memory into the repo

- Copy `quarto-authoring` into `.claude/skills/` with its LICENSE (D4).
- Move the six auto-memory notes (orphan figures OK, explicit X mapping, speaker notes OK, math first, deck pacing, seminar pairs) into a committed `.claude/rules/teaching-decisions.md`, or a CLAUDE.md section. Check each one for personal details first, and for anything that points students to unreleased material. The "orphan solution figures" note says solution images can be reached on the student site, so rephrase it or keep it local.
- Add a rule to CLAUDE.md: feedback given in a cloud session is written to that file, not to auto-memory, which is lost when the VM goes.
- Confirm `anti-ai` on the account (D5).

### Phase 4: workflow and docs

- Add "Working from the cloud" to `WORKFLOW.md` (CLAUDE.md requires keeping it in sync) and a short section in CLAUDE.md:

  | Task | Where |
  |---|---|
  | `/chapter`, `/slides`, `/seminar`, `/review-unit`, math checks, lint, small fixes | cloud or laptop |
  | Reading the print copy and slide PDFs | laptop (`git pull` + `make print`), or Remote Control |
  | Quizzes, midterm, exam | laptop / Remote Control only (or the private repo, if D1 = b) |
  | `make publish`, releasing solutions + publish, `make schedule` from a new RUZ `.xls` | laptop |

- CLAUDE.md routing line: in a cloud session, the agent declines quiz, midterm and exam drafting and says to do it on the laptop or through Remote Control. Assessment content never goes into chat, a PR, a commit message or a tracked file.
- How to start: from the laptop, push the branch, then `claude --cloud "prepare lecture 7"`. From the phone, use the Code tab in the Claude app. To bring a cloud session back, run `claude --teleport` (clean tree needed).
- Slide checking: the slide-designer looks at PNG contact sheets inside the session (`make snapshot`). This works in the cloud if Phase 0 confirms Chrome prints the decks. The PNGs stay in `_output/` and are not committed.
- Approval points (outline, problem list) work the same: the main session stops and asks, and Aleksandr answers in the web UI.

### Phase 5: trial run

- Run one real small task in the cloud, e.g. `/review-unit` on an existing unit or a `fix/…`.
- Pull its branch on the laptop, check `git diff main --stat` for stray files and run `make book print check`, then merge as usual.
- Adjust the rules from what went wrong.

## Order and effort

Phase 0 first. It costs nothing and decides the setup script. Phases 1–3 together are one `infra/cloud-sessions` branch (~1–2 hours of work plus D1–D5). Phase 4 is documentation. Phase 5 is the acceptance test.
