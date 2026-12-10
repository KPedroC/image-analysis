# 15 · Theory: facts for the no-code questions

**Practise:** every past question of this type, by exam: [exam-index → 15](../exam-index.md#15-theory). Each links to the exam's `my-solution.ipynb`.

**What is this?**
One to three questions per exam need no code. They test whether you know what each method is used for.
Learn the one-line description of each method below. The "why" column helps you reason instead of memorising.

## Question types

- "Which statement is NOT correct?" (find the one false sentence)
- "What elements do you need in your system?" (pick the right chain of methods)
- "Which pipeline produced this image?" (pipeline = the steps done one after another)

## From the course

- [Week 5](../../Lecture-Slides/week05-hough-path-tracing.pdf): Hough vs dynamic programming
- [Week 11](../../Lecture-Slides/week11-viola-jones-face-detection.pdf#page=23): Haar features, integral image p23–30
- Exercise: `Exercises/lecture10/lect-10.ipynb`: section 2 (integral image, Haar feature value), section 6 (three past exam questions on Haar / integral image)
- [Week 12a](../../Lecture-Slides/week12a-shape-appearance-models.pdf#page=22): Procrustes p22–33, shape models
- [Week 12b](../../Lecture-Slides/week12b-active-shape-models.pdf): active shape models

## Method → what it does (one line each)

| Method | What it's for | Why it works |
|---|---|---|
| Threshold / Otsu | split an image into foreground and background by brightness | objects are often brighter or darker than the background. Otsu picks the cut value automatically from the histogram (01) |
| Histogram stretch | spread brightness over a wider range (more contrast) | maps the darkest value to 0 and the brightest to 255, so small differences get bigger |
| Mean / Gaussian filter | blur, reduce noise | each pixel becomes an average of its neighbours: random noise averages out (but edges blur too) |
| Median filter | remove salt-and-pepper noise (single white/black dots), keeps edges | takes the middle value of the neighbours: one extreme dot is never the middle, and at an edge the middle value stays on one side |
| Prewitt / Sobel | find edges (strong brightness changes = high gradient) | they subtract the pixels on one side from the other side: big difference = edge |
| Erosion / dilation / opening / closing | shrink, grow or clean binary (black/white) images | erosion shrinks objects (removes specks), dilation grows them (fills gaps). Opening = erode then dilate: removes small objects. Closing = dilate then erode: fills small holes |
| BLOB analysis | find, count and measure separate objects | gives each group of touching foreground pixels its own label, then measures area, perimeter, circularity (03) |
| Min-distance / parametric classifier | sort pixels into classes by value | each class has a typical value (mean); a pixel goes to the closest / most likely class (04) |
| LDA | linear classifier for several features | finds the straight line (or plane) that best separates the classes (09) |
| PCA | find the main directions of variation, reduce dimensions | turns the data so the first axes hold most of the spread; drop the rest and little is lost (05, 06) |
| Change detection | slowly updated background + difference + threshold → moving objects | the background absorbs slow changes (light), so only fast changes (moving things) give a big difference (07) |
| Landmark registration | align images using matching points | the matching points tell which transform makes the points land on each other (11) |
| Procrustes | align **several** point sets together (groupwise) | removes shift, size and rotation from every shape so all match their common mean shape |
| Hough transform | find **lines** (or circles) | every point votes for all lines through it; the line with most votes has the most points on it. Only fixed shapes (line, circle), not free curves (17) |
| Dynamic programming | find the **cheapest path** through an image (e.g. a vessel or border) | adds up costs row by row, keeping the cheapest way to each pixel, so the path can bend freely (17) |
| Haar features + integral image | very fast face detection (Viola-Jones) | a Haar feature = sum of a light rectangle minus sum of a dark one. The integral image gives any rectangle sum with 4 lookups, so it's fast |
| Active shape models | fit a learned shape (e.g. organ outline) to a new image | learned from many outlines: a mean shape plus the allowed variation (PCA). Fitting moves points toward edges but keeps a realistic shape |
| Gradient descent | iterative optimisation (e.g. in registration) | takes small steps "downhill" on the cost until it stops improving (08) |
| NCC / MSE | similarity measures for registration | MSE = average squared difference (0 = identical). NCC = pattern match from −1 to 1, not fooled by overall brightness (10, 13) |

Numbers in brackets = the guide in this folder that explains the method.

## Statements that appeared

| Statement | True? |
|---|---|
| Haar features can be computed fast using an integral image | ✅ any rectangle sum = 4 lookups |
| Procrustes alignment can do groupwise registration of point clouds | ✅ it aligns many point sets to a common mean |
| **The Hough transform can find the shortest curved path through an image** | ❌ that's dynamic programming. Hough finds straight lines/circles |
| The Prewitt filter can detect high gradients | ✅ it's an edge (gradient) filter |
| RGB [255, 255, 255] is white | ✅ red, green and blue all at full strength mix to white ([0, 0, 0] = black) |

## Pipeline questions: think in steps

- Slowly changing light + moving people → **background estimation, difference, analysis of moving objects** (2024-2 ski slope)
  - why: the slow background ignores the light change; the difference shows only the people; then you measure/count them
- Find round coloured signs → colour threshold (HSV/RGB) + BLOB analysis + circularity
  - why: the threshold keeps only the sign colour, BLOB analysis splits it into objects, circularity keeps the round ones
  - HSV = colour described as hue (which colour), saturation (how strong), value (how bright); easier to threshold one colour than RGB
- If unsure, check each option against the picture: does that operation produce that look?

Read the slides for weeks 5, 11 and 12 once (`Lecture-Slides/`): most theory comes from there.
