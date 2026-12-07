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
- **Practise by topic (2021–2023):** open `Theme-Solutions/NN-topic.ipynb`: one section per past question of that type
- **Solve a full exam (2024–2025):** open `Exams/<exam>/my-solution.ipynb` and paste cells from `exam_template.ipynb`

## Layout

| Path | What |
|---|---|
| `Exercises/lectureNN/` | Weekly exercise notebooks + data |
| `Lecture-Slides/` | Slides per week |
| `Theme-Solutions/` | Own work on 2021–2023 questions, one notebook per topic |
| `Exams/<exam>/` | Exam PDF (with answers), `data/`, `course-solution.py`, `my-solution.ipynb` (2024–2025) |
| `exam_helpers.py` | Ready-made functions per question type (`help(name)` for inputs) |
| `exam_template.ipynb` | One cell per question type |
| `Notes/` | Overview, question index, beginner guides |
| `tests/` | `pytest` checks for the helpers |
