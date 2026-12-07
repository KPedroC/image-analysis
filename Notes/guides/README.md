# Theme guides

Beginner guides, one per exam theme. Unknown word? Look it up in the [glossary](../glossary.md). Confusing Python line? See the [Python cheat sheet](../python-cheatsheet.md).

## 📖 Reading order: start here

The file numbers follow this order. Each step builds on the one before.

| Step | Guide | Why now |
|---|---|---|
| **1** | [00 · Basics](00-basics.md) | What an image is in code. Everything else needs this |
| **2** | [01 · Building blocks](01-pixelwise-filters-morphology.md) | Threshold, Otsu, filters, erosion: used in almost every question |
| **3** | [02 · CT segmentation + DICE](02-ct-segmentation.md) | The most common scenario. Uses step 2 |
| **4** | [03 · BLOB analysis](03-blob-analysis.md) | Counting and measuring white spots. Part of step 3 |
| **5** | [04 · Pixel classifiers](04-pixel-classifiers.md) | Finding the cut-off between tissue types |
| **6** | [05 · PCA on a table](05-pca-table.md) | Asked in almost every exam |
| **7** | [06 · PCA on images](06-pca-images.md) | Same as step 6, with photos |
| **8** | [07 · Change detection](07-change-detection.md) | Short and easy points |
| **9** | [08 · Gradient descent](08-gradient-descent.md) | In every 2024–25 exam |
| **10** | The rest, in order | 09 LDA · 10 NCC · 11 landmarks · 12 transforms · 13 3D · 14 metrics · 15 theory · 16 frame rate · 17 DP/Hough |

Steps 1–9 cover about 70% of the 2024–25 questions.

## What's in each guide

1. **What is this?** and **The idea:** what it is, in plain words
2. **Words you need:** new terms in plain words
3. **How the exam asks it**
4. **How to solve it:** steps, and which cell of `exam_template.ipynb` to use
5. **Worked example:** a real exam question with the real answer
6. **From the course:** slide pages and exercise sections to practise on
7. **Traps:** mistakes that cost points

## All guides

| File | Theme | Questions in 2024–25 |
|---|---|---|
| [00-basics](00-basics.md) | What an image is in code | needed everywhere |
| [01-pixelwise-filters-morphology](01-pixelwise-filters-morphology.md) | Building blocks: threshold, Otsu, filters, erosion | in most questions |
| [02-ct-segmentation](02-ct-segmentation.md) | Cutting out organs in CT + DICE | 11 |
| [03-blob-analysis](03-blob-analysis.md) | Counting and measuring objects | 11 |
| [04-pixel-classifiers](04-pixel-classifiers.md) | Thresholds between classes | 8 |
| [05-pca-table](05-pca-table.md) | PCA on a table of numbers | 14 |
| [06-pca-images](06-pca-images.md) | PCA on photos | 12 |
| [07-change-detection](07-change-detection.md) | What changed between frames | 8 |
| [08-gradient-descent](08-gradient-descent.md) | Walking downhill on a function | 7 |
| [09-lda](09-lda.md) | Linear classifier | 6 |
| [10-ncc](10-ncc.md) | How similar two images are | 5 |
| [11-landmark-registration](11-landmark-registration.md) | Moving points onto points | 3 |
| [12-2d-transforms](12-2d-transforms.md) | Rotating and moving images | 3 |
| [13-3d-registration](13-3d-registration.md) | 3D volumes with SimpleITK | 3 |
| [14-metrics](14-metrics.md) | Sensitivity, precision, accuracy | 3 |
| [15-theory](15-theory.md) | Facts for the no-code questions | 3 |
| [16-frame-rate-camera](16-frame-rate-camera.md) | fps, bandwidth, camera size | older exams |
| [17-dp-hough](17-dp-hough.md) | Shortest path and line detection | 1 |
