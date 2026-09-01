# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

Personal coursework repo for the DTU "Image Analysis" course, working through the exercises at
https://dtuimageanalysisorg.github.io/DTUImageAnalysis/. Each lecture's exercise is a single Jupyter
notebook plus its accompanying image/data files — there is no application code, build system, test
suite, or linter in this repo (`main.py` is an empty placeholder, unused).

## Environment

- Python via conda (`.vscode/settings.json` sets `python-envs.defaultEnvManager`/`defaultPackageManager`
  to `ms-python.python:conda`). There is no `environment.yml` or `requirements.txt` — packages are
  installed ad hoc into the conda env as notebooks need them.
- Notebooks import: `skimage` (`color`, `io`, `measure`, `img_as_ubyte`, `profile_line`, `rescale`,
  `resize`), `matplotlib`, `numpy`, `pydicom`.
- Run notebooks with Jupyter (via VS Code's notebook UI or `jupyter lab`/`jupyter notebook`).

## Structure and conventions

- `exercise/lectureNN/lect-N.ipynb` — one notebook per lecture, `NN`/`N` matching the lecture number
  (e.g. `exercise/lecture01/lect-1.ipynb`).
- `exercise/lectureNN/data/` — the image/data files that notebook reads, downloaded from the course
  exercise page. Notebook cells reference them with a relative `in_dir = "data/"` path, so notebooks
  must be run with the notebook's own directory as the working directory (this is Jupyter's default
  when opening a notebook in place).
- Each notebook mirrors the structure of its course exercise page section-by-section: a numbered
  markdown cell (`### N. Section Title ###`) lists that section's `- Exercise M: ...` prompts (with a
  short description paragraph from the page beneath the list), immediately followed by one code cell
  containing the worked example/solution code for those exercises, using `# Ex M` comments to mark
  which lines answer which exercise. When adding a new lecture or extending one, follow this same
  paired markdown+code, numbered-section pattern rather than inventing a new layout.
