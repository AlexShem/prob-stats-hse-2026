# CLAUDE.md

Course materials for **Probability Theory and Mathematical Statistics** (RUZ: «Теория вероятностей и математическая статистика (анг)»), HSE University, Higher School of Business, International Business programme, 1st year bachelor, taught in English, Nov 2026 – Mar 2027 (modules 2–3). Lecturer and seminar teacher for all three groups: Aleksandr Shemendyuk.

Aleksandr's how-to for the stage commands: `WORKFLOW.md`. Keep it in sync when commands change. Facts, grading and policies: `admin/course-info.md`. Dates and rooms: `admin/schedule.md`. Topic for each lecture and seminar: `admin/course-plan.md`. What each unit actually contains and how it is presented (numbered items, running examples, devices, names, promises to later units): `admin/content-tracker.md`.

## Required skills

- **`quarto-authoring`** (a copy lives in `.claude/skills/quarto-authoring/`, so cloud sessions have it too): invoke it with the Skill tool before creating or editing any `.qmd` file, `_quarto.yml`, profile or Lua filter. This is not optional. If you spawn a subagent that will touch Quarto files, say in its prompt: "Before editing any Quarto file, invoke the `quarto-authoring` skill."
- **Project agents and commands**: the main session coordinates and delegates to the agents in `.claude/agents/`, using the commands in `.claude/skills/` (`/chapter`, `/slides`, `/seminar`, `/review-unit`). See "Routing" below. Aleksandr may type a command or just describe what he wants. Either way, follow "Routing".
- **`anti-ai`** (on Aleksandr's claude.ai account, not in the repo): the user invokes this skill by name and agents should not load it on their own. Its rules for this course are written out below under "Writing style", and they apply to every piece of text.

## Audience and scope

- Business students, not mathematicians. Practice-oriented: every concept arrives with a business situation (pricing, demand, inventory, insurance, credit risk, quality control, A/B tests, surveys, HR, marketing funnels).
- Most are not native English speakers. Write in plain English, keep the vocabulary simple and the terminology consistent.
- It is a paid ("premium") programme, so the materials have to look carefully made: consistent notation, no typos in formulas, figures with labelled axes.
- It is a classic university course: probability in module 2, statistics including regression in module 3. There is no programming or software-tools layer.
- Python only appears at the end of seminar solutions, to show how the problem is solved numerically. We don't teach Python. Students should be able to read the code, run it and change a number.
- Quizzes: 4 short online quizzes per module (10–15 min, multiple choice, short answer or a photo of a handwritten solution). They are assessment: drafted privately in `assessment/quizzes/`, never in `book/` or `slides/`, and Aleksandr uploads them to the LMS.
- No homework. Seminar activity is graded on problems solved at the board.

### This class (learned in L01–L02, Nov 2026)

First-year students, weaker in maths than the course was first planned for. L01 and L02 had too many examples, and the students lost track of them. The main reason was not difficulty: an example's numbers were given on one slide and used several slides later, and by then nobody remembered them. Aleksandr ended L02 30 minutes early because the room had lost focus. Every unit from L03 on is written for this class:

- **Clarity of notation beats the number of examples.** Fewer examples, each worked slowly and in full. Prefer one small running example that carries a whole section over several separate ones. If time is short, cut an example, never a notation explanation.
- **Each example is self-contained where it is used.** Every number a step uses appears on the same slide (and in the same or the previous paragraph of the chapter). A slide that continues an example opens with a short "Given:" line restating the data. A running example is restated, never referred back to ("with the numbers from Example 3.1" is not enough).
- **Every mathematical notation gets explained the first time it appears**, in the chapter and on the slides: what it means in words, how to read it aloud, and one small instance written out with numbers. Assume nothing beyond school algebra. This covers the summation sign $\sum$ and indices ($x_1,\dots,x_n$, $\sum_{i=1}^n$), function notation ($p(x)$, $F(x)$), $\le$/$<$ in events such as $\{X\le 2\}$, squares and square roots, and later integrals: before the first density (L04), give a short refresher on what $\int_a^b f(x)\,dx$ means (area under a curve), how to read it, and the few rules we actually use, worked on one example. Treat any symbol that L01–L02 did not use as new.
- Notation explanations use one device: a callout titled "How to read …" (`::: {.callout-note title="How to read $\sum$"}`). They do not count toward the callout limit in "Writing style".
- **Pace.** Plan for less material per lecture day than the old course, with slack for questions (see the size budgets under "Making a teaching unit"). Every lecture day still ends with its exercises.

## What students get

**One Quarto book holds everything.** A student opens the published site and finds:

- **Lectures** part: one chapter per lecture day (`book/lectures/LNN-*.qmd`). Chapter number = lecture number.
- **Seminars** part: one unnumbered chapter per seminar (`book/seminars/SNN-*.qmd`), with problems and, once released, solutions with a Python check.
- **Appendix**: the schedule (generated from RUZ).
- Under every lecture and seminar title, a download line: **PDF** of that chapter, plus **Slides** (reveal.js) and **Slides PDF** for lectures. The filter adds it automatically, so don't write it by hand.
- A download icon for the PDF of the whole book.

Aleksandr also gets a **print copy** (`make print`): the same chapters with board cues and *all* solutions, A4, 12 pt and a 5.5 cm right margin for handwriting, one PDF per lecture or seminar. He teaches at the whiteboard from it. Each lecture day is 2 × 80 minutes.

## Layout

```
book/                Quarto BOOK project, the published site
  _quarto.yml        chapters list, `solutions-released`, formats
  _quarto-lecturer.yml   profile for the print copy (lecturer-copy: true)
  index.qmd          front page ("About this book")
  lectures/LNN-<slug>.qmd
  seminars/SNN-<slug>.qmd
  schedule.qmd       includes _schedule-tables.md (generated, don't edit)
slides/              reveal.js project, slides/LNN-<slug>.qmd, same stem as the lecture
assessment/          midterm/, exam/, quizzes/: separate PRIVATE project, never published
_shared/             _macros.qmd + preamble.tex (math), _setup.qmd (plot style), course.lua
                     (filter), book.css, slides.scss, data/, exam-paper.tex + _normal-table-paper.qmd
                     (layout of handwritten exam papers, used by templates/exam.qmd)
templates/           lecture.qmd, seminar.qmd, slides.qmd (a pattern deck), exam.qmd. Copy these, don't render them in place
admin/               course facts, plan, content-tracker.md, generated schedule; raw RUZ exports in admin/raw/
sources/             inherited materials (read-only input, see "Working with sources")
scripts/             schedule_from_xls.py, split_book_pdf.py, style_check.py, check_outputs.py,
                     slides_snapshot.py (deck → PDF + PNG contact sheets), chapter_labels.py,
                     cloud/ (setup script and SessionStart hook for cloud sessions)
.claude/agents/      project agents (model set per agent): chapter-writer, slide-designer,
                     seminar-writer, source-scout, math-checker, build-checker, unit-reviewer
.claude/skills/      project commands that coordinate them: chapter, slides, seminar, review-unit
.claude/rules/       teaching-decisions.md: Aleksandr's feedback during the course (loaded like this file)
.claude/settings.json  hooks: git guardrails, sources/ read-only, style check after .qmd edits,
                     cloud-session setup (scripts in scripts/hooks/ and scripts/cloud/)
.github/workflows/   leak-guard.yml: fails if assessment content or _output/ is ever tracked
```

There is no root `_quarto.yml`. Don't add one. Each project writes to `<project>/_output/` (gitignored). Keep `output-dir` inside the project, because Quarto misbehaves when it points outside. Slides cannot live inside the book project, since Quarto renders them next to their source. That's why they are a separate project, and `make book` copies them in.

## Build

Run everything from the repo root through `make`, which calls `uv run quarto …` so Quarto finds the project's Python.

```
make book             # student site → book/_output/book/ (HTML, full PDF, pdf/LNN-*.pdf, pdf/SNN-*.pdf, slides/)
make print            # lecturer copy → book/_output/lecturer/LNN-*.pdf, SNN-*.pdf
make slides           # slides only (make book already runs this)
make snapshot L=<stem>   # one deck → slides/_output/<stem>.pdf + PNG contact sheets in slides/_output/snap/<stem>/
make labels L=<stem>     # numbers of definitions/theorems/examples/figures in a rendered chapter
make assessment       # private papers → assessment/_output/papers
make assessment-keys  # with marking keys → assessment/_output/solutions
make publish          # clean main only: make book print check, then GitHub Pages (gh-pages) + tag pub/<date>; Aleksandr runs it
make check            # leaks (lecturer cues, unreleased solutions), unresolved refs, sizes; after make book + print
make lint             # style tripwire (see "Writing style")
make schedule         # regenerate admin/schedule.md + book/_schedule-tables.md from the newest admin/raw/*.xls
uv run quarto preview book   # live preview while writing (no per-chapter PDFs or slides in preview)
```

- `quarto render book` on its own gives the HTML and the full PDF but not the per-chapter PDFs or the slides. Use `make book` for anything you'll publish.
- The per-chapter PDFs come from splitting the book PDF at its bookmarks (`scripts/split_book_pdf.py`). That's why the numbering and cross-references in a chapter PDF match the book. The split matches each bookmark to the `# ` title line of the `.qmd` file, so keep that title on a single line. The script warns if a chapter isn't found.
- Slide PDFs are printed by `scripts/slides_to_pdf.mjs` from a copy of the deck without the chalkboard plugin (it blocks reveal's print mode), with MathJax and Source Sans served from `~/.cache`. Every deck gets the HSE logo through `logo:` in `slides/_quarto.yml`.
- MathJax is Quarto's default, the latest MathJax 4 from cdn.jsdelivr.net, for the book and the slides. Reveal's math plugin was written for MathJax 2, so the browser console shows a harmless `MathJax.Hub` error; MathJax 4 typesets the page by itself. `scripts/slides_snapshot.py` swaps in a local copy from `~/.cache/prob-stats-mathjax` (delete it to update) and turns off the accessibility layer, which cannot load its files over `file://`.
- `execute: freeze: auto`: code only re-runs when its file changes. Commit `_freeze/`. After changing `_shared/_setup.qmd`, delete the `_freeze/` folders.
- Python packages: `uv add <pkg>` (`--dev` for build-only tools). Never `pip install`. Student-facing code may only use numpy, scipy, pandas, matplotlib and statsmodels.

## Book mechanics (`_shared/course.lua`)

| Write | Student book | Print copy |
|---|---|---|
| `::: lecturer` … `:::` | removed | shown as a "Board" box |
| `::: sol` … `:::` (in seminars) | shown only if the seminar is in `solutions-released` | always shown |
| `::: proof` … `:::` | inline, "Proof." and an end square | same |
| `::: proof-fold` … `:::` | closed "Proof" dropdown in HTML; in PDF printed in full, with the end square | printed in full |

- **Releasing solutions:** after a seminar has run for all three groups, add its prefix to `book/_quarto.yml` (`solutions-released: [S01, S02]`), then `make book`. Until then the chapter says "Solutions appear here after the seminar."
- Use `sol` and not `solution`, which is a built-in Quarto class that bypasses the filter and would leak the solution. Don't put solutions in any other kind of block.
- The download line and the "solutions appear" note only appear for files named `LNN-*.qmd` / `SNN-*.qmd`.
- After any change to a seminar, check the student output: `grep` a phrase from a solution in `book/_output/book/seminars/SNN-*.html` and in `pdf/SNN-*.pdf` (via `pdftotext`). It must not be there unless the seminar is released.

## Git workflow

Material is prepared one teaching unit at a time, a few days before it is taught, so we use **one short-lived branch per unit** off `main`.

- **`main`** always builds (`make book` and `make print` pass) and is what gets published. Nothing half-written lands there.
- **Unit branch** `unit/LNN-<slug>`, e.g. `unit/L01-probability-basics`. It holds lecture N's chapter, its slides and the seminar(s) that follow it in `admin/course-plan.md` (for example L04 with S04 and S05). One branch is one week of teaching, and it is reviewed and merged as a whole.
- **Seminar-only work** (a seminar prepared separately from its lecture, or reworked later): `unit/SNN-<slug>`.
- **Fixes to material already merged** (a typo in L02 found during L03 week): `fix/<what>`, e.g. `fix/L02-bayes-example`. Keep these off unit branches, so a fix can go out without waiting for the next unit.
- **Infrastructure** (filter, templates, Makefile, CLAUDE.md, scripts): `infra/<what>`.
- **Assessment**: the repo on GitHub is public. Exam, midterm and quiz files in `assessment/midterm/`, `assessment/exam/` and `assessment/quizzes/` are gitignored and never committed (Aleksandr backs them up outside git). Never put exam content anywhere else in the repo.
- **One-line operational changes** go straight to `main` as single commits, and only when Aleksandr asks: releasing solutions (`solutions-released`), a schedule refresh (`make schedule`). Commit message, for example: `Release S01 solutions`.

Rules for agents:

1. Before editing, check the branch (`git branch --show-current`). If you are on `main`, create the right branch with `git switch -c unit/...`. **Never rename `main`** (`git branch -m`). Don't start a new unit on top of an unmerged one: branch from `main`.
1a. Another agent may be working in the same checkout. For infrastructure work, use a separate worktree (`git worktree add ../prob-stats-hse-2026-infra -b infra/<what> main`) instead of switching branches under it.
2. Commit in small steps with the unit as the prefix: `L01: first draft of chapter`, `L01: slides`, `S01: problems 1–6`, `S01: solutions`, `infra: split script handles appendices`. Don't commit `_output/`. Do commit `_freeze/`.
3. Merge only after `/review-unit` has no open findings for mathematics, leaks or consistency, **and** Aleksandr has looked at the unit. Merge with `git merge --no-ff unit/...` so the unit stays one visible block in the history, then delete the branch.
4. Don't push, merge into `main` or delete branches unless Aleksandr asks. He reviews the branch first.
5. After publishing, tag what students saw: `git tag pub/2026-11-07` (`make publish` does this). That makes "which version did they have before the midterm?" easy to answer.

## Routing (how the main session handles a request)

Aleksandr starts a session and says what he wants in plain words, e.g. "fix slide 12 of lecture 1", "add the notation $A\setminus B$ to lecture 1 and make sure the slides show it", "prepare lecture 2", "is unit 2 ready?". **The main session coordinates. The project agents do the work.** Their models are set in `.claude/agents/*.md`: opus for writing (chapter, slides, seminar), sonnet for judgement (lookups, maths, review), haiku for running the scripted build checks. Don't override them.

| Request | What the main session does |
|---|---|
| New lecture ("prepare lecture 2") | Run `/chapter L02`: source-scout → outline to Aleksandr → chapter-writer → math-checker + build-checker. Then stop. The slides come after he has read the chapter. |
| Change to a lecture's content (notation, definition, example, wording, error) | Run `/chapter LNN <the change>`: chapter-writer, then propagate to slide-designer (update) and seminar-writer if affected, then math-checker + build-checker. |
| Slides only ("slide 12 is cramped", "add a diagram", "make the deck") | Run `/slides LNN <request>`: slide-designer in a fresh context, then build-checker. |
| New or changed seminar, problems, solutions | Run `/seminar SNN <request>`: seminar-writer, then math-checker + build-checker. |
| "Check the numbers in …" | math-checker. |
| "Does it build", "anything broken?" | build-checker. |
| "What do the sources have on …", "which problems can we reuse" | source-scout. |
| "Is unit N ready?", before a merge | Run `/review-unit LNN SNN`: math-checker, unit-reviewer and build-checker in parallel, then one ranked list. |
| Trivial fix (a typo, a wrong word, at most ~3 lines, no numbers, labels or structure involved) | The main session edits it directly in the chapter and in the matching slide/seminar line, then runs build-checker. |
| Release solutions, refresh the schedule | The main session, straight on `main` (CLAUDE.md, "Git workflow"). |
| Exam or quiz drafting | The main session in the gitignored `assessment/` folders (no branch, no commit), then math-checker. Never in `book/` or `slides/`. **Laptop only:** in a cloud session, decline and say so (see "Cloud sessions"). |
| Tooling (filter, Makefile, scripts, agents, these rules) | The main session on `infra/…`. Update `WORKFLOW.md` if the way Aleksandr works changes. |

**Rules:**

- **The content tracker is kept current.** `admin/content-tracker.md` is read before every new unit (all writers) and updated by the writer of each stage (chapter, slides, seminar) before it reports. The main session checks that the entry changed, and includes the tracker in the same commit.
- **The chapter is the master.** Any change to a chapter's content is followed through to its deck and to seminars that cite it, in the same request. The chapter-writer's report (renumbering, slide impact) tells you what to pass on.
- **Approval points stay in the main session.** Agents can't ask Aleksandr anything mid-run. Get his OK on outlines and problem lists *before* spawning a writer. For a request that is already specific ("add X", "fix slide 12"), just do it.
- **Independent checks run in parallel** (one message with several Agent calls). Writers run one at a time, because they share the working tree.
- **Every request ends with build-checker passing.** Then report what changed (files, slide numbers), the branch, and "ready to merge when you say so".
- **Branches:** agents create their own `unit/…` or `fix/…` branch when they start on `main`. Several small requests in one session may share one `fix/…` branch. Merge to `main` only when Aleksandr says so.
- **Feedback is recorded in the repo.** When Aleksandr decides how something should be done from now on, add it to `.claude/rules/teaching-decisions.md` in the same branch, not to auto-memory (cloud sessions can't see auto-memory).
- **Hooks** (`.claude/settings.json`) block pushes (in cloud sessions: all but the session's own branch), renaming `main`, commits straight to `main` and edits in `sources/`. They also run the style check after each `.qmd` edit. If a hook blocks something, don't work around it. Follow its message.

## Making a teaching unit

A unit is one lecture and the seminar(s) after it. It is made in **stages, in this order**, and Aleksandr reviews each stage before the next one starts. The book chapter comes first and is finished before anything is derived from it.

| Stage | Command | Agents | Output |
|---|---|---|---|
| 1. Chapter | `/chapter LNN` | source-scout → (outline approved) → chapter-writer → math-checker + build-checker | `book/lectures/LNN-*.qmd` |
| — | Aleksandr reads the print copy and approves | | |
| 2. Slides | `/slides LNN` | slide-designer (fresh context) | `slides/LNN-*.qmd`, visually checked |
| 3. Seminar | `/seminar SNN` | source-scout → (problem list approved) → seminar-writer → math-checker + build-checker | `book/seminars/SNN-*.qmd` |
| 4. Review | `/review-unit LNN SNN` | math-checker + unit-reviewer + build-checker in parallel | numbered findings |
| — | fixes, then merge (`git merge --no-ff`) | | `main` |

Why the stages are separate: slides written in the same pass as the chapter turn into a thin outline of it. Making the slides as their own task, from a finished chapter and with every slide looked at as an image, gives a deck students can study from.

If the chapter changes after the slides exist, rerun `/slides LNN` with "update to the revised chapter". It will compare the chapter with the deck and redo the slides that changed.

The coordination steps are in `.claude/skills/<stage>/SKILL.md`, and the working rules in `.claude/agents/<agent>.md`. The essentials:

### The lecture chapter is the master

- Write content and fix mistakes in the chapter first. The slides and seminar follow it.
- Complete enough for a student who missed the lecture: definitions, results, every worked example in full and the figures. Every theorem has a proof. Proofs of important results (those that teach a method or that later chapters lean on) go in `::: proof`, always visible. Proofs of lesser results go in `::: proof-fold`, a dropdown in HTML. Keep each proof short, and give the idea when the full argument is long.
- About 7–10 pages in the print copy per lecture day (L01–L02 had 12 and were too much for this class). That fits 160 minutes at the board with a few examples worked slowly and every new notation explained.
- Number everything that will be referred to: `#def-`, `#thm-`, `#exm-`, `#fig-`, `#eq-`, `{#sec-}`. Seminars cite them with `@thm-…`, and the reference resolves across the book.
- `::: lecturer` cues are for the board layout, timing, the question to ask the room, when to show a slide, and the break (once per lecture day, after the first 80 minutes). Keep them short, because they are notes to self.

### Slides

- The chapter retold visually. Students study from it, and Aleksandr may project it.
- It keeps the chapter's main content (every definition, theorem, example, key explanation and common mistake) in well-formatted text: boxes, columns, highlighted answers, step-by-step reveals.
- It adds visualizations wherever a picture helps: diagrams, trees, grids, plots, tables. New figures are fine if they only illustrate what the chapter says.
- It cuts only the most cumbersome parts. Long proofs become a statement plus one line of idea and a pointer to the book, and long algebra shrinks to its key steps.
- Built from the patterns in `templates/slides.qmd` (`.box-def`/`.box-thm`/`.box-ex`, `.answer`, `.muted`, `{.yourturn}`, columns) and the theme `_shared/slides.scss` (16:9, 1280×720).
- Chapter numbers go in a tag: `## Complement rule [Thm 1.2]{.tag}`. Get the numbers from `make labels`, never by guessing.
- About 30–40 slides per lecture day (L02 had 50, too many for this class), at least half of them with a visual. One `## Break` at the midpoint. A worked example never relies on numbers shown only on an earlier slide ("This class" under "Audience and scope").
- Every deck is checked by eye: `make snapshot` and then the contact-sheet images. A deck isn't done until no slide overflows and no slide is half empty.
- The full rules are in `.claude/agents/slide-designer.md`.

### Seminars

- File names follow the S-numbers in `admin/schedule.md`. All three groups get the same sheet.
- Problems are `## Problem N {.unnumbered}`, numbered by hand. About 6–9 problems per 80-minute seminar, from easy to hard.
- Seminar files set `execute: echo: true` in their front matter (already in the template), so the Python is visible. Lecture chapters hide code by default and show only the figures.

## Conventions

### Math

- Use the macros `\E`, `\Var`, `\Cov`, `\Corr`, `\Prob`, `\R`. They are defined twice, in `_shared/_macros.qmd` (HTML/MathJax) and in `_shared/preamble.tex` (PDF). A new macro goes into both files.
- Notation is fixed for the whole course: CDF $F(x)=\Prob(X\le x)$, $\Phi$ the standard normal CDF, $\binom{n}{k}$, $X, Y$ random variables, $x$ values, $\mu, \sigma^2$ population, $\bar x, s^2$ sample, $\hat\theta$ estimators, $\alpha$ significance level, $H_0/H_1$. Ask before introducing an alternative.
- Include paths: chapters in `book/lectures/` and `book/seminars/` use `../../_shared/`, and slides use `../_shared/`.

### Python in seminar solutions

- Each solution is worked by hand first. The Python cell comes after it, as a check or a simulation, never as a replacement.
- Code has to run as-is when pasted into Colab or Jupyter: imports in the cell and no course helpers. The hidden `_setup.qmd` only styles the plots, and nothing may depend on it.
- Short cells (≤15 lines) with one idea each. Use variable names from the problem (`p_default`, `n_customers`), not `x1`, `tmp`.
- Seed the randomness: `rng = np.random.default_rng(2026)`.
- Print results the way a person would state them, e.g. `print(f"P(X > 3) = {p:.3f}")`, never a bare `np.float64(0.16596)`.
- Prefer `scipy.stats` distribution objects (`stats.binom(n, p).pmf(k)`) to hand-coded formulas.
- Data files go in `_shared/data/` with a line in `_shared/data/README.md` (source, licence, what the columns mean). Never invent "real" data. Either cite a real source or label the data as simulated.

### Confidentiality

- Midterm, exam and quiz content lives only in `assessment/` (its own project with a `solutions` profile for marking keys). It must never appear in `book/` or `slides/`, or in anything published. The GitHub repo is public, so these folders are gitignored: never commit them, never `git add -f` them, never move exam content to a tracked path.
- Exams use `::: {.content-visible when-profile="solutions"}` for keys. The `sol`/`lecturer` filter is only active in the book.

## Cloud sessions

Aleksandr can run this repo in Claude Code on the web (claude.ai/code, the phone app, or `claude --cloud "task"` from the laptop). The session works on a fresh clone of the **public** GitHub repo. The SessionStart hook (`scripts/cloud/session_start.sh`) runs `uv sync` and prints the rules below. The environment's setup script (`scripts/cloud/setup.sh`) installs Quarto, TeX and the rest. `$CLAUDE_CODE_REMOTE` is `true` there. Plan and open questions: `admin/cloud-sessions-plan.md`.

- **What the session can't see:** gitignored files (`assessment/` papers, `_output/`, `.venv`), the laptop's `~/.claude` (user skills, user settings, auto-memory) and anything not pushed. Push the branch before starting a cloud session on it.
- **Assessment stays on the laptop.** No quiz, midterm or exam drafting in a cloud session (a hook blocks writes there). Decline, tell Aleksandr to do it on the laptop or through Remote Control, and never write assessment content into chat, a commit message, a PR or a tracked file.
- **Never commit `_output/`** or any build product. The print copy holds unreleased solutions and board cues, and every pushed branch is public. Build only to check that things compile.
- **Branches:** work on `unit/…`, `fix/…` or `infra/…` as usual (rename the session's own branch with `git branch -m` before the first push if it has another name). The hook lets the session push only its current branch: never `main` or `gh-pages`, never tags, no force pushes. Merging stays on the laptop, after Aleksandr has pulled the branch, run `make book print` and read the PDFs.
- **`_freeze/` after a build:** `make snapshot` (and any single-file render) re-runs the code and rewrites that file's `_freeze/` folder, and in the cloud the plot bytes differ from the laptop's. Commit `_freeze/` changes only for files whose source you changed in this branch; restore the rest with `git checkout -- <folder>` before committing.
- **Aleksandr can't open files from the VM.** The final report names the branch, the changed files and slide numbers, and which PDFs to read after `git pull`.
- **PRs:** `gh pr` doesn't work through the cloud's GitHub proxy. Use `gh api` or leave it to the "Create PR" button. Aleksandr usually merges locally instead.
- Laptop-only: `make publish`, releasing solutions together with publishing, `make schedule` from a new RUZ `.xls`, and everything in `assessment/`.

## Writing style (anti-AI rules)

The materials must read as written by this lecturer, not generated. These rules come from the anti-AI skill (reader mode). They target human readers. They do not promise anything about AI detectors. Run `make lint` before calling a document done. It catches the mechanical tells, and the rest has to be checked by reading.

**Voice**
- One recognisable voice: a lecturer talking to students. First person is fine ("I like this example because…", "we will need this in Lecture 6"). Contractions are fine in chapters and slides and not in exams.
- Commit to a view. "The normal approximation is bad here, n = 12 is too small" beats "it may be important to consider whether the approximation is appropriate". At most one hedge per page.
- Let some friction show. Say where students usually go wrong, where a method is annoying, which textbook formula you don't like and why.
- If Aleksandr gives his own wording or a rough draft, keep his sentences verbatim, including any oddities. Add material between them instead of rewriting them. Tell him which parts are new.

**Structure**
- No preview openers ("In this lecture we will…") and no recap closers ("In summary…", "Key takeaways"). Start a chapter with a concrete case, a number or a question students would ask. End on the last useful point or on an exercise.
- No fractal summaries. Say each thing once, in the place where it does the most work.
- Vary sentence and paragraph length on purpose: some very short sentences, a few long ones, and paragraphs of uneven size. Chapters are prose. Bullets are for lists of discrete items, not for arguments.
- Avoid the intro → three points → conclusion template, for sections and for slides alike. Don't group things in threes by reflex. Two or four is fine.
- Callout boxes (other than `lecturer`/`sol` and the "How to read …" notation notes) only when they matter: no more than about two per chapter, and never a "Key takeaway" box.

**Sentences**
- Banned constructions: "It's not X, it's Y" / "not just X but Y"; rhetorical Q&A ("The result? …"); "serves as", "stands as" (say "is"); participial tails ("…, highlighting the importance of…"); vague authority ("studies show", "experts agree"), so name the source or cut it; false suspense ("here's the kicker"); grand claims ("a pivotal concept that revolutionized…").
- Banned words (the lint list): delve, leverage, utilize, harness, foster, facilitate, streamline, showcase, unlock, empower, optimize (outside the math sense), crucial, pivotal, robust (outside "robust estimator"), seamless, comprehensive (in clusters), landscape, realm, tapestry, journey, myriad, plethora, testament, furthermore, moreover, "it is worth noting", "plays a key role", "when it comes to", "let's dive into". Use the plain word: use, show, help, important, many, also.
- Soft adverbs such as genuinely, truly, quietly, basically or actually (as a pivot): at most one per page.

**Formatting**
- Em dashes: about one per page at most. Use a comma, a colon, parentheses or a full stop.
- No bold-first bullets ("**Variance:** …"), no emoji, no decorative arrows. Headings in sentence case and specific ("Why the sample mean wobbles", not "Understanding Sampling Distributions: A Comprehensive Overview").
- Bold is for a term the first time it is defined, nothing else.

**Examples and exercises**
- Specific beats generic: "a Moscow coffee chain sells 340 cups a day on average", not "a company sells products". Use rubles, local places and a mix of Russian and international names (Ilya, Zarina, Kemal, Priya, Oksana, not Emily and Sarah every time). Don't invent real-world statistics. If a number is made up, it belongs to an obviously hypothetical firm.
- Vary how problems are framed. Not every problem should start "A company…". Mix in short drills, one long case, a "find the mistake in this solution" item, and a question with a one-word answer.
- Real stories are a bit untidy. One irrelevant-but-true detail is better than an example that serves the point too perfectly.

**Never leave in:** "Certainly!", "I hope this helps", "Great question", placeholder text other than explicit `[TODO: …]`, or any sentence that tells the reader what the previous sentence meant.

## Working with sources

`sources/` holds the old materials Aleksandr builds on. Use them for coverage and problem ideas, but rewrite in this course's notation and voice instead of copying their wording. When adapting a problem, change the context and the numbers and note the origin in a comment: `<!-- adapted from sources/xxx.md, task 3.14 -->`. Keep `sources/README.md` up to date.

- `Модули_1_2_новые.md` (4,700 lines): read `sources/Модули_1_2_новые.summary.md` first, then only the line ranges you need. It uses ξ, M (mean), D (variance), $F(x)=P(\xi<x)$ and $C_n^k$. Convert these to our notation. Its contexts are ML/IT (servers, classifiers, hashes), so recast them as business situations. It has known answer-key errors, which are listed in the summary.

## Open items

- Module 3 timetable (Jan–Mar 2027) is missing. Add it with `make schedule` when it arrives.
- Grading formula is recorded (`admin/course-info.md`, public on `book/index.qmd` and L00). Still open: ECTS/hours, final-grade rounding, what the final-exam retake covers and how it enters the total, quiz dates and topics, the programme's "Exam example.pdf" (not in the repo).
- Midterm: S10, the last seminar of every group (G3 Thu 17 Dec, G1 and G2 Sat 19 Dec; one 80-minute slot after S9). Confirmed.
- The book is published on GitHub Pages with `make publish` (`book/_publish.yml`, branch `gh-pages`). Only Aleksandr runs it, since it pushes.
- The welcome text in `book/index.qmd` is for Aleksandr to write.
