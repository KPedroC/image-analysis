# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Personal coursework repo for the DTU "Image Analysis" course, working through the exercises at
https://dtuimageanalysisorg.github.io/DTUImageAnalysis/, plus exam prep for the 02502/02503 exam.
Each lecture is a Jupyter notebook plus its data files, sometimes with standalone `.py` scripts.
No build system or linter. Tests: `pytest` from the repo root
(`tests/test_exam_helpers.py`: hand-checked cases per helper + the 2025-2 smoke test).

## Environment

- Conda env `image-analysis` (Linux: `~/miniforge3-dtu`, Windows: `~/Miniconda3`). Pick it per machine
  with VS Code's "Python: Select Interpreter"; `.vscode/settings.json` holds no machine paths.
- `environment.yml` lists the packages, pinned to versions that pass `pytest` (solves on Linux and Windows). Create the env with
  `conda env create -f environment.yml`; add new packages there (pinned) when a notebook needs them.
- Run notebooks with Jupyter (VS Code notebook UI or `jupyter lab`/`jupyter notebook`).

## Structure and conventions

- `Exercises/lectureNN[b]/lect-N[b].ipynb` — one notebook per lecture; `b` marks the second exercise
  of a lecture (e.g. `lecture04b/lect-4b.ipynb`).
- `Exercises/lectureNN[b]/data/` — files the notebook reads, downloaded from the course page. Accessed
  via `in_dir = "data/"`, so run notebooks from their own directory (Jupyter's default). `lecture02`
  has no data folder. `lecture06b/data/LDA.py` is a helper module the notebook imports.
- `Exercises/lectureNN[b]/*.py` — standalone OpenCV webcam/video scripts from the course
  (`lecture02b`, `03`, `04`, `07`); run directly, not from the notebook.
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

- `exam_helpers.py` — functions grouped by exam topic, section comments numbered like
  `Notes/exam-overview.md`. Images are `img[row, col]`; points are `(x, y) = (col, row)`.
- Plain calls are the standard: new code examples use skimage/numpy/scipy/sklearn directly, never
  `exam_helpers`. The helpers are a backup being phased out topic by topic; when a topic comes up,
  convert its guide section and template cell to plain code (name the trap a helper hid, e.g. sort
  after `np.linalg.eig`). Only add a helper when the user asks for one (e.g. `dice`).
- Helping with a `my-solution.ipynb` question: give one copy-paste cell in plain code whose steps follow the
  question text line by line (named variables, a comment per step, `print` each answer). Check it against
  the PDF's answer and `course-solution.py`; say how the course script does it and, if a library call is simpler
  and gives the same result, show that too (e.g. sklearn `PCA` vs `np.cov` + `np.linalg.eig`). Teach it; don't
  just hand over the number.
- In code examples (answers, notes, guides, template), pass arguments by keyword wherever the function
  allows it: `rescale_intensity(gray, out_range=(0.2, 0.8))`, `dilation(binary, footprint=disk(8))`,
  not `dilation(binary, disk(8))`. The first argument (the image/data) can stay positional.
- `exam_template.ipynb` — one `## N. Topic` markdown + code cell per question type (own numbering,
  not the overview's), each with a `# --- parameters` block on top. Imports `exam_helpers` and
  reads `Exams/<exam>/data/...`, so run from the repo root.
- `Exams/YYYY-1-spring|YYYY-2-fall/` — one folder per past exam: the PDF (same name, with answers), `data/`,
  `course-solution.py` (the course's script, run from that folder), and `my-solution.ipynb` (own work, runs from
  its folder, `D = "data/"`; 2024–2025 solved without help). Layout: intro + import cell, then per scenario a `## <scenario>`
  markdown (PDF pages, `Guide:` links, the questions) and the code cells that solve it, in PDF page order, so later
  questions reuse earlier steps. The topic view lives in `Notes/exam-index.md` → "Practice by type" (one list per guide,
  each entry links the exam notebook); add new scenarios there too, and link guides to it, not to notebooks. All ten exams have `data/` and the course
  script: `course-solution.m` (Matlab) for 2021-1, 2021-2 and 2022-1, `course-solution.py` for the rest; Matlab helpers
  and `LDA.py` sit next to the script. In 2021-2, 2022-1 and 2024-2 the course script's paths were changed to point at `data/`.
  `python Exams/2025-2-fall/smoke-test.py` checks the helpers against the official key
  (smoke test).
- `Notes/` — `glossary.md` (every term A–Z in plain words; add new terms there too), `python-cheatsheet.md` (Python/numpy patterns that confuse; add new ones there), `exam-overview.md` (topic sections 1–17), `exam-index.md` (past questions by exam
  and type), `guides/NN-topic.md` (beginner guide per topic, same numbers; see its README).
- `Lecture-Slides/` — course slides as `weekNN[a|b]-topic.pdf`.
- When changing a helper, keep the template, notes, solution script and the import list in the
  `my-solution.ipynb` notebooks in sync, and rerun the
  smoke test (`pytest` runs it too).

## Commits

- Conventional commits: `feat:`, `fix:`, `docs:`, `chore:`.
- 1–2 lines max, no body, e.g. `fix: keep dp_path off zeroed border columns`.
- No `Co-Authored-By` or other Claude attribution.
