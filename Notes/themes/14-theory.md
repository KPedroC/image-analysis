# 14 · Theory: facts for the no-code questions

**In one sentence:** 1–3 questions per exam test whether you know what each method is for.

## Question types

- "Which statement is NOT correct?"
- "What elements do you need in your system?"
- "Which pipeline produced this image?"

## From the course

- [Week 5](../../Lecture-Slides/week05-hough-path-tracing.pdf): Hough vs dynamic programming
- [Week 11](../../Lecture-Slides/week11-viola-jones-face-detection.pdf#page=23): Haar features, integral image p23–30
- [Week 12a](../../Lecture-Slides/week12a-shape-appearance-models.pdf#page=22): Procrustes p22–33, shape models
- [Week 12b](../../Lecture-Slides/week12b-active-shape-models.pdf): active shape models

## Method → what it does (one line each)

| Method | What it's for |
|---|---|
| Threshold / Otsu | split an image into foreground and background by brightness |
| Histogram stretch | spread brightness over a wider range (more contrast) |
| Mean / Gaussian filter | blur, reduce noise |
| Median filter | remove salt-and-pepper noise, keeps edges |
| Prewitt / Sobel | find edges (strong brightness changes = high gradient) |
| Erosion / dilation / opening / closing | shrink, grow or clean binary images |
| BLOB analysis | find, count and measure separate objects |
| Min-distance / parametric classifier | sort pixels into classes by value |
| LDA | linear classifier for several features |
| PCA | find the main directions of variation, reduce dimensions |
| Change detection | slowly updated background + difference + threshold → moving objects |
| Landmark registration | align images using matching points |
| Procrustes | align **several** point sets together (groupwise) |
| Hough transform | find **lines** (or circles) |
| Dynamic programming | find the **cheapest path** through an image (e.g. a vessel or border) |
| Haar features + integral image | very fast face detection (Viola-Jones) |
| Active shape models | fit a learned shape (e.g. organ outline) to a new image |
| Gradient descent | iterative optimisation (e.g. in registration) |
| NCC / MSE | similarity measures for registration |

## Statements that appeared

| Statement | True? |
|---|---|
| Haar features can be computed fast using an integral image | ✅ |
| Procrustes alignment can do groupwise registration of point clouds | ✅ |
| **The Hough transform can find the shortest curved path through an image** | ❌ that's dynamic programming |
| The Prewitt filter can detect high gradients | ✅ |
| RGB [255, 255, 255] is white | ✅ |

## Pipeline questions: think in steps

- Slowly changing light + moving people → **background estimation, difference, analysis of moving objects** (2024-2 ski slope)
- Find round coloured signs → colour threshold (HSV/RGB) + BLOB analysis + circularity
- If unsure, check each option against the picture: does that operation produce that look?

Read the slides for weeks 5, 11 and 12 once (`Lecture-Slides/`): most theory comes from there.
