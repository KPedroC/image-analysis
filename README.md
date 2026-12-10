# Image Analysis (DTU 02502/02503)

Course exercises and exam prep.

## Setup

1. Install conda (Miniforge):
   - Windows: `winget install CondaForge.Miniforge3`, then use **Miniforge Prompt** from the Start menu
   - Linux/macOS: installer from github.com/conda-forge/miniforge
2. Create the environment and check it works:
   ```bash
   git clone https://github.com/KPedroC/image-analysis.git
   cd image-analysis
   conda env create -f environment.yml
   conda activate image-analysis
   pytest            # all tests passed = ready
   ```
3. Open the folder in VS Code and pick the `image-analysis` interpreter/kernel.

For the exam (offline): set up and run `pytest` beforehand.

## Updating (other PC)

```bash
git pull
conda env update -f environment.yml --prune   # only needed when environment.yml changed
```

## Where to start

- **Learn a topic:** [Notes/guides/](Notes/guides/README.md), in reading order
- **Look up a word:** [Notes/glossary.md](Notes/glossary.md), every term A–Z in plain words
- **Confusing Python line?** [Notes/python-cheatsheet.md](Notes/python-cheatsheet.md): masks, `img[mask]`, list comprehensions, `max(key=…)`, uint8 vs float
- **Recognise a question:** [Notes/exam-overview.md](Notes/exam-overview.md)
- **Past questions by type:** [Notes/exam-index.md](Notes/exam-index.md)
- **Practise by topic:** [Notes/exam-index.md → Practice by type](Notes/exam-index.md#practice-by-type): every past scenario per topic, linking to the exam notebook that solves it
- **Solve a full exam:** open `Exams/<exam>/my-solution.ipynb` (one section per scenario) and paste cells from `exam_template.ipynb`

## Layout

| Path | What |
|---|---|
| `Exercises/lectureNN/` | Weekly exercise notebooks (`lect-N.ipynb`, own work) + data + the course's `course-solution.ipynb` and `course-imports.md` |
| `Lecture-Slides/` | Slides per week |
| `Exams/<exam>/` | Exam PDF (with answers), `data/`, `course-solution.py`, `my-solution.ipynb` (own work, one section per scenario) |
| `course_functions.py` | The functions the course itself hands out (`LDA`, `imshow_orthogonal_view`, `show_comparison`, …), copied from its `imports_and_functions` pages |
| `exam_template.ipynb` | One cell per question type |
| `Notes/` | Overview, question index, beginner guides |
| `tests/` | `pytest` checks for the helpers |
