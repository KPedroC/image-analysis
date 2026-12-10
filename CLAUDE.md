# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Personal coursework repo for the DTU "Image Analysis" course, working through the exercises at
https://dtuimageanalysisorg.github.io/DTUImageAnalysis/, plus exam prep for the 02502/02503 exam.
Each lecture is a Jupyter notebook plus its data files, sometimes with standalone `.py` scripts.
No build system or linter. Tests: `pytest` from the repo root
(`tests/test_course_functions.py`: checks of the course's functions + the 2025-2 smoke test;
`tests/test_my_functions.py`: own helpers).

## Environment

- Conda env `image-analysis` (Linux: `~/miniforge3-dtu`, Windows: `~/Miniconda3`). Pick it per machine
  with VS Code's "Python: Select Interpreter"; `.vscode/settings.json` holds no machine paths.
- `environment.yml` lists the packages, pinned to versions that pass `pytest` (solves on Linux and Windows). Create the env with
  `conda env create -f environment.yml`; add new packages there (pinned) when a notebook needs them.
- Run notebooks with Jupyter (VS Code notebook UI or `jupyter lab`/`jupyter notebook`).

## Structure and conventions

- `Exercises/lectureNN[b]/lect-N[b].ipynb` — one notebook per lecture; `b` marks the second exercise
  of a lecture (e.g. `lecture04b/lect-4b.ipynb`).
- `Exercises/lectureNN[b]/course-solution.ipynb` and `course-imports.md` — the course's own solution and its
  `imports_and_functions` page, copied from the course repo (`dtuimageanalysisorg/DTUImageAnalysis`, `exercises/exN-*`;
  no imports page for `01b` and `02`). Read-only reference: compare own answers with it. Lectures 01–11 (10 = Viola-Jones,
  11 = dynamic programming).
- `Exercises/lectureNN[b]/data/` — files the notebook reads, downloaded from the course page. Accessed
  via `in_dir = "data/"`, so run notebooks from their own directory (Jupyter's default). `lecture02`
  has no data folder. `lecture06b/data/LDA.py` is the course's original; the notebook imports the same `LDA` from `course_functions.py`.
- `Exercises/lectureNN[b]/*.py` — standalone OpenCV webcam/video scripts from the course
  (`lecture02b`, `03`, `04`, `07`, `10`); run directly, not from the notebook.
- Notebook layout:
  - First cell: a code cell with all imports.
  - Then one pair per course-page section: a markdown cell `### N. Section Title ###` listing the
    `- Exercise M: ...` prompts (plus a short description from the page), followed by one code cell
    with the solutions, marked by `# Ex M` comments.
  - Follow this pattern when adding or extending a lecture.
- Generated files: own notebooks and scripts write them to an `out/` folder next to themselves
  (`out/` is ignored everywhere). Only files the course's own code writes into `data/` get their own
  `.gitignore` entry (last section there).

## Exam prep

- Plain calls are the standard: code examples use skimage/numpy/scipy/sklearn directly. Images are `img[row, col]`;
  points are `(x, y) = (col, row)`. Name the trap a step hides in a comment (e.g. sort after `np.linalg.eig`, gray
  saved as 3 channels → `[..., 0]`).
- `course_functions.py` — only the functions the course itself hands out (its `imports_and_functions` pages +
  `lecture06b/data/LDA.py`): `LDA`, `imshow_orthogonal_view`, `overlay_slices`, `composite2affine`, `show_comparison`,
  `plot_comparison`, the cats helpers. Copied verbatim; any change is marked `# changed:` (e.g. `io.show` → `plt.show`).
  Never add own helpers there.
- `my_functions.py` — own helpers, only where the user asked for one. Now: `gradient_descent` (+ `numeric_gradient`)
  for guide 08. Keep each function readable (docstring per argument, comment per step) and tested in `tests/test_my_functions.py`;
  the guide shows the plain code next to the call.
- Helping with a `my-solution.ipynb` question: give one copy-paste cell in plain code whose steps follow the
  question text line by line (named variables, a comment per step, `print` each answer). Check it against
  the PDF's answer and `course-solution.py`; say how the course script does it and, if a library call is simpler
  and gives the same result, show that too (e.g. sklearn `PCA` vs `np.cov` + `np.linalg.eig`). Teach it; don't
  just hand over the number.
- In code examples (answers, notes, guides, template), pass arguments by keyword wherever the function
  allows it: `rescale_intensity(gray, out_range=(0.2, 0.8))`, `dilation(binary, footprint=disk(8))`,
  not `dilation(binary, disk(8))`. The first argument (the image/data) can stay positional.
- `exam_template.ipynb` — a "Jump to" table on top (clickable links to every block), then one `## NN Topic` block
  per guide, numbered like `Notes/guides/` (no punctuation in the heading, so the `#nn-topic` link works; 15 Theory has
  no code). Each block: a short "Steps" markdown (the usual steps, other question forms as one-liners), then one or two
  plain cells that solve a past question in the question's step order (descriptive names, comments only on traps, a labelled
  print per answer). No parameter blocks or do-everything cells: cut rather than add. Uses the shared import cell (`course_functions`,
  `my_functions`) and reads `Exams/<exam>/data/...`, so run from the repo root. When rewriting it, compare every
  printed number before and after.
- `Exams/YYYY-1-spring|YYYY-2-fall/` — one folder per past exam: the PDF (same name, with answers), `data/`,
  `course-solution.py` (the course's script, run from that folder), and `my-solution.ipynb` (own work, runs from
  its folder, `D = "data/"`; 2024–2025 solved without help). Layout (all ten exams): intro + the shared import cell, then per scenario a
  `## <scenario>` markdown (PDF page link + the scenario text from the PDF), then `### Qa–Qb — topic` markdown cells with one
  `#### Qn — type: short` block per question (`Guide:` link, question text, options without the PDF's X answer marker and
  "Do not know"), each group followed by the code cell that solves it, in PDF page order, so later questions reuse earlier
  steps. The topic view lives in `Notes/exam-index.md` → "Practice by type" (one list per guide, each entry links the exam
  notebook and is named exactly like its `##` heading); add new scenarios there too, and link guides to it, not to notebooks. All ten exams have `data/` and the course
  script: `course-solution.m` (Matlab) for 2021-1, 2021-2 and 2022-1, `course-solution.py` for the rest; Matlab helpers
  and `LDA.py` sit next to the script. In 2021-2, 2022-1 and 2024-2 the course script's paths were changed to point at `data/`.
  `python Exams/2025-2-fall/smoke-test.py` solves 2025-2 in plain code and checks it against the official key
  (smoke test).
- `Notes/` — `glossary.md` (every term A–Z in plain words; add new terms there too), `python-cheatsheet.md` (Python/numpy patterns that confuse; add new ones there), `partial-derivatives.md` (derivative rules + term table for gradient descent), `exam-overview.md` (topic sections 1–17), `exam-index.md` (past questions by exam
  and type), `guides/NN-topic.md` (beginner guide per topic, same numbers; see its README).
- `Lecture-Slides/` — course slides as `weekNN[a|b]-topic.pdf`.
- When changing `course_functions.py` or a template recipe, keep the template, guides, smoke test and the import cell
  of the `my-solution.ipynb` notebooks in sync, and rerun `pytest`.

## Commits

- Conventional commits: `feat:`, `fix:`, `docs:`, `chore:`.
- 1–2 lines max, no body, e.g. `fix: keep dp_path off zeroed border columns`.
- No `Co-Authored-By` or other Claude attribution.
