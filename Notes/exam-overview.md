# 02502/02503 Exam Overview

Based on 10 past exams in `Exams/` (2021–2025). Focus: 2024–2025.

- **Start here at the exam:** `exam_template.ipynb` (repo root). One cell per question type: copy the cell, change the parameters block, read off the answers
- **New to a topic? Beginner guides per theme:** [guides/](guides/README.md)
- **Unknown word? Glossary A–Z:** [glossary.md](glossary.md)
- **Past questions by exam and by type:** [exam-index.md](exam-index.md)
- Code: `exam_helpers.py` (repo root), one function per topic below
- Past exam data for practice: `Exams/2023-2-fall/data/`, `Exams/2024-1-spring/data/`, `Exams/2025-2-fall/data/`
- Worked example: `Exams/2025-2-fall/smoke-test.py`. It solves 17/17 numeric questions and doubles as a smoke test (`python Exams/2025-2-fall/smoke-test.py`)
- Fallback if a helper breaks: the recipes in this file and the `Exercises/` notebooks are plain code without the helpers

## Format

- 4 hours, all aids, 25 questions, +5 correct / −1 wrong / 0 "do not know"
- About 6–9 **scenarios** per exam, 2–5 questions each, every question one step of the same pipeline
- Answers are often ranges ("between 3000 and 4000"), so small rounding differences rarely matter
- "Which plot/image looks like this" questions are common: plot every result
- Submit your code/notebook in the "mellemregninger" (appendix) part

## Priority (2024–25: 100 questions)

| § | Topic | Qs | Week (slides) | Repo | Status |
|---|---|---|---|---|---|
| 5 | [PCA on a data table](#5-pca-on-a-data-table) | 14 | 1 | `lecture01b` | ✅ |
| 6 | [PCA on images](#6-pca-on-images) | 12 | 3 | `lecture08` | ✅ |
| 2 | [CT segmentation + DICE](#2-ct--dicom-segmentation--dice) | 11 | 7 | `lecture06` | ✅ |
| 3 | [BLOB analysis](#3-blob-analysis) | 11 | 6 | `lecture05` | ✅ |
| 4 | [Pixel classifiers](#4-pixel-classifiers-min-distance--parametric) | 8 | 7 | `lecture06` | ✅ |
| 7 | [Change detection](#7-change-detection) | 8 | 2 | `lecture02b` | ✅ |
| 8 | [Gradient descent](#8-gradient-descent) | 7 | 10 | – | ❌ learn |
| 9 | [LDA](#9-lda) | 6 | 7 | `lecture06b` | ✅ |
| 10 | [NCC](#10-ncc-normalised-correlation-coefficient) | 5 | 10 | – | ❌ learn |
| 11 | [Landmark registration](#11-landmark-registration) | 3 | 9 | `lecture07` | ✅ |
| 12 | [2D transforms + rotation](#12-2d-transforms-matrices-rotation-sampling) | 3 | 9 | `lecture07` | ⚠️ partial |
| 13 | [3D SimpleITK](#13-3d-registration-simpleitk) | 3 | 10 | `lecture09` | ✅ |
| 14 | [Metrics](#14-evaluation-metrics) | 3 | 6 | – | ❌ formulas |
| 15 | [Theory MCQ](#15-theory-mcq) | 3 | all | – | slides |
| 1 | [Pixelwise + filters + morphology](#1-pixelwise-filters-morphology) | in most scenarios | 3, 4 | `lecture03`, `lecture04`, `lecture04b` | ✅ |
| 16 | [Frame rate / bandwidth](#16-frame-rate--bandwidth) | 0 (4 in 2022–23) | 2 | `lecture02` | ✅ |
| 17 | [DP path / Hough](#17-dynamic-programming-path--hough) | 1 | 5 | – | ❌ learn |

Trend: Haar/integral images and chain codes have dropped out of the computed questions. Gradient descent, NCC and the "pick the plot" questions came in from 2024.

## How to read a question

Every scenario is a **recipe**: the intro lists numbered steps, and each question asks for the result of one of those steps.

1. **Find the type.** The intro's key words tell you (table below). Open that cell in `exam_template.ipynb`.
2. **Copy the numbers.** Each numbered step gives a value: a threshold, a radius, α, an area limit. Put them in the parameters block in the same order.
3. **Find what they want.** Look for the noun after "What is…" / "How many…". That's the output, usually from one step in the middle. The dictionary below translates the common ones.
4. **Check the traps.** Above or below? Strict (<) or inclusive (≤)? Which order of steps? Std or max−min scaling? Row/col or x/y?

**Example (2024-2 kidneys):**
> "lower threshold of 100 and a high threshold of 250 … BLOB analysis … area and perimeter … morphological closing radius 3 … What is the DICE score?"

- Type: DICOM + threshold + BLOB + DICE → **CT segmentation** (section 2)
- Numbers: `lo, hi = 100, 250`, perimeter (400, 600), area max 5000, closing radius 3
- Want: DICE between your mask and the expert's

## Which type is it?

The words in quotes are exam wording.

| You see words like… | In plain words | Section |
|---|---|---|
| "subtract the mean", "divide by standard deviation", "covariance matrix", "explained variance" + a `.txt` of numbers | PCA on a table of measurements | 5 |
| "average image", "PCA of the N photos", "closest / furthest in PCA space" | PCA where each photo is one row | 6 |
| "DICOM", "Hounsfield units", "ROI", "expert annotation", "DICE" | Cut an organ out of a CT scan and compare with the expert's drawing | 2 |
| "BLOB", "area", "perimeter", "circularity", "center of mass" | Count and filter connected white objects | 3 |
| "minimum distance classifier", "parametric classifier", "class range" | Choose gray-value thresholds that separate two or three tissue types | 4 |
| "background image", "α", "absolute difference", "changed pixels" | Compare a new frame with a slowly updated average frame | 7 |
| "cost function", "step size", "iterations", "gradient descent" | Walk downhill on a function step by step | 8 |
| "LDA", "Fisher", "hyperplane", "posterior probability" | Linear classifier with two classes | 9 |
| "normalised correlation coefficient", "NCC", "angle" | How similar two images are (1 = identical) | 10 |
| "landmarks", "sum of squared distances", "similarity transform", "optimal translation" | Move one set of points onto another | 11 |
| "rotate … degrees around", "translation then rotation", "transformation matrix" | Move or rotate a 2D image or its points | 12 |
| ".nii", "SimpleITK", "roll / pitch / yaw", "orthogonal views" | Rotate or register a 3D brain volume | 13 |
| "sensitivity", "precision", "false positives" | Count how often the system is right or wrong | 14 |
| "which statement is not correct", "what elements do you need" | Theory: no code | 15 |
| "megabytes per second", "milliseconds to process", "frames per second" | Which is slower: the camera link or the algorithm? | 16 |
| "shortest path", "accumulator image", "Hough space" | Cheapest path from top to bottom, or line detection | 17 |

Otsu, histogram stretch, HSV, filters, erosion/dilation are **steps inside** these types, not types of their own (section 1).

## What they ask for → what you compute

| They ask… | You compute |
|---|---|
| "How many foreground pixels" | `binary.sum()` |
| "How many BLOBs" | `len(measure.regionprops(measure.label(binary)))` |
| "class range" | lower and upper gray value for that class (between the thresholds) |
| "threshold … minimum distance" | halfway between the two class means |
| "threshold … parametric" | where the two Gaussian curves cross |
| "explained by the first k components" | `cum[k-1]` (cumulative %) |
| "how many components for X%" | first k where cumulative % ≥ X |
| "projected onto the principal components" / "in PCA space" | the coordinates in `proj` |
| "sum of squared differences" (images or points) | `np.sum((a - b)**2)` |
| "closest / most similar in PCA space" | smallest Euclidean distance between `proj` rows |
| "DICE score" | overlap: 2·\|A∩B\| / (\|A\| + \|B\|) |
| "alignment error F" | sum of squared distances between landmarks |
| "absolute value of …" | the sign can flip in PCA/rotations, so they ask for the size only |
| "Which image / plot looks like…" | plot it and compare: the shape matters, ignore flips |

---

## 1. Pixelwise, filters, morphology

Building blocks used inside most scenarios:

```python
gray = rgb2gray(rgb)                                    # float [0, 1]
s = (gray - gray.min()) / (gray.max() - gray.min()) * (new_max - new_min) + new_min   # linear stretch
t = threshold_otsu(gray)
hsv = rgb2hsv(rgb); h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
red = (rgb[..., 0] > 100) & (rgb[..., 1] < 100) & (rgb[..., 2] < 100)       # on uint8
prewitt(gray), prewitt_h(gray)
img_as_ubyte(gaussian(gray, sigma=3))
median(gray, footprint=np.ones((8, 8)))
erosion / dilation / opening / closing (bin_img, footprint=disk(r))    # skimage.morphology
```

- "Above the threshold = foreground" vs "below": read carefully

## 2. CT / DICOM segmentation + DICE

**They usually ask:** ROI mean/std → threshold range · number of BLOBs before filtering · min/max area · DICE vs ground truth · median HU in mask · physical area (mm² → cm²)

```python
img = dicom.dcmread(f).pixel_array               # course data is already in HU
vals = img[io.imread(roi) > 0]
mu, sd = vals.mean(), vals.std()
seg = (img > mu - sd) & (img < mu + sd)          # or fixed limits from the text
seg = closing(seg, footprint=disk(3)); seg = opening(seg, footprint=disk(5))
lab = measure.label(seg); props = measure.regionprops(lab)
keep = [p.label for p in props if a_min < p.area < a_max and p.perimeter > p_min]
seg = np.isin(lab, keep)
dice(seg, gt)    # helper: 2 * (seg & gt).sum() / (seg.sum() + gt.sum())
area_cm2 = seg.sum() * 0.078 * 0.078                    # pixel 0.78 mm → 0.078 cm
```

- Follow the **exact order** of morphology steps; it changes the answer
- Seen in: every exam except 2025-2

## 3. BLOB analysis

**They usually ask:** number of BLOBs (before/after filtering) · area/perimeter of the largest · which letters/objects remain · per-BLOB colour stats · circularity filter · centroid distances · crops around centroids

```python
bin_img = gray < 0.6                               # direction ("below/above") matters
lab = measure.label(bin_img)                       # clear_border(bin_img) if asked
props = measure.regionprops(lab)
areas = np.array([p.area for p in props]); perims = np.array([p.perimeter for p in props])
circ = 2 * np.sqrt(np.pi * areas) / perims         # formula given in the question
r, c = props[i].centroid                           # (row, col)!
mean_rgb = rgb[lab == props[i].label].mean(axis=0)
```

- `centroid` is (row, col); landmarks/points are usually (x, y) = (col, row)
- Show the remaining BLOBs to answer "which letters"
- Seen in: 2022-2, 2023-1, 2025-1, 2025-2 (two scenarios)

## 4. Pixel classifiers (min-distance / parametric)

**They usually ask:** threshold between two classes · class range of a class · Gaussian parameters (μ, σ) · pdf values at a point · number of pixels classified as X in a mask · which ROIs produced this segmentation

```python
m1, s1 = v1.mean(), v1.std();  m2, s2 = v2.mean(), v2.std()
t_min_dist = (m1 + m2) / 2                        # minimum distance
r = np.arange(lo, hi, 0.1)
cls1 = norm.pdf(r, m1, s1) > norm.pdf(r, m2, s2)
t_param = r[np.where(np.diff(cls1))[0]]           # where the Gaussians cross
```

- Class range = [lower threshold, upper threshold] for a class (e.g. black stripes [0, 124])
- With 3 classes, the middle class's range is between the two crossings
- ROI data can come as masks, label values (`roi == 90`) or `.txt` value lists
- Seen in: 2022-2 (cows/sheep), 2023-2, 2024-1 (zebra), 2024-2 (dice), 2025-1 (car), 2025-2 (tiger)

## 5. PCA on a data table

**They usually ask:** value of row 0 after scaling · covariance element / max / mean · % variance of the first k components · how many components reach X% · projected coordinates · min/max/spread on PC1 · class means on PC1 · simple classifier "negative on PC1 → class A"

```python
x = np.loadtxt(f, comments="%")            # x: obs × features
data = x - x.mean(axis=0)
data = data / x.std(axis=0)                # OR: data / (x.max(0) - x.min(0))
c = np.cov(data.T)                         # = data.T @ data / (n-1)
vals, vecs = np.linalg.eig(c)
order = np.argsort(vals)[::-1]; vals, vecs = vals[order], vecs[:, order]
expl = vals / vals.sum()                   # np.cumsum(expl) for "first k" / "how many for 97%"
proj = data @ vecs                         # row i = obs i in PCA space
```

- Read **which scaling** they ask for: std (cars, pistachio, breast cancer) or max−min (glass, wine)
- Projections can be sign-flipped, so they often ask for `abs(...)`
- `eig` doesn't sort, so always sort
- Breast cancer data: `sklearn.datasets.load_breast_cancer()` (30 features, 569 obs)
- Seen in: 2022-2, 2023-1, 2023-2, 2024-1, 2024-2, 2025-2

## 6. PCA on images

**They usually ask:** % variance of PC1/PC1+2 · image furthest from the average (SSD) · two images furthest apart on PC1 · closest image to a new photo in PCA space · what the average/synthetic image looks like · SSD between two photos

```python
X = np.array([io.imread(f).flatten() for f in files]).astype(float)   # n_imgs × pixels
mean_img = X.mean(axis=0)
pca = PCA(n_components=k).fit(X)
pca.explained_variance_ratio_
proj = pca.transform(X)
new_proj = pca.transform(io.imread(new).flatten().astype(float)[None])
ssd_to_mean = np.sum((X - mean_img) ** 2, axis=1)
closest = np.argmin(np.linalg.norm(proj - new_proj, axis=1))
synth = mean_img + 3 * np.sqrt(pca.explained_variance_[0]) * pca.components_[0]
```

- Stay in 0–255 (`astype(float)`, not `img_as_float`). SSD answers around 5·10⁷ confirm this
- Convert to `float` **before** subtracting uint8 images, or values wrap around
- "Only on the 2nd component" means compare `proj[:, 1]` only
- Seen in: 2023-1 (pizza), 2023-2 (fish), 2024-1 (flowers), 2024-2 (screws), 2025-1 (CT slices), 2025-2 (candy crops)

## 7. Change detection

**They usually ask:** number of changed pixels · % changed · background stats (max/mean in a region) · BLOBs in the change image · threshold = mean + 2·std of the diff

```python
bg = rgb2gray(io.imread(frames[0]))
for f in frames[1:]:
    bg = alpha * bg + (1 - alpha) * rgb2gray(io.imread(f))
diff = np.abs(new - bg)
changed = diff > T
```

- Read the **order**: update the background first, then diff (2023-1)? Or diff against the old background (2025-1)?
- Can be applied to DICOM slices too (2025-2: HU values, so no rgb2gray)
- Seen in: 2022-2, 2023-1, 2023-2, 2025-1, 2025-2

## 8. Gradient descent

❌ Not in the repo. See the week 10 slides (Elastix optimizer).

**They usually ask:** x after N iterations · iterations until C < value · which path plot matches · which step size was used · distance-map descent position

```python
C = lambda x: x[0]**2 - x[0]*x[1] + 3*x[1]**2 + x[0]**3
grad = lambda x: np.array([2*x[0] - x[1] + 3*x[0]**2, -x[0] + 6*x[1]])   # derive by hand
x = np.array(start, float)
for i in range(1, 100):
    x = x - step * grad(x)
    if C(x) < target: print(i, x); break
```

Distance-map version (2025-2): the code is given. Gradient = `ndimage.prewitt(dist_map, axis=0/1)`, position `p = floor(p - step * [g_r[p], g_c[p]])`.

- A step that's too large makes it zig-zag or diverge; a step that's too small barely moves (good for "which step size" questions)
- Seen in: 2024-1, 2024-2, 2025-1, 2025-2

## 9. LDA

**They usually ask:** y(x) value + class for a given point (pen and paper) · train on data and count misclassified · posterior probability of a pixel · which scatter plot matches

Equal priors, shared covariance Σ:

```python
w = np.linalg.inv(S) @ (mu2 - mu1)
c = 0.5 * (mu1 + mu2) @ w
y = x @ w - c        # y > 0 → class 2
```

Check: μ1=(24,3), μ2=(30,7), Σ=2I, x=(23,5) → y = −12, class 1 ✓

Trained version: `W = LDA(X, T)` from `lecture06b/data/LDA.py`, then `Y = [1, x] @ W.T`, posterior = softmax(Y).

- Seen in: 2022-2, 2024-1, 2024-2 (traffic), 2025-2 (tiger posterior)

## 10. NCC (normalised correlation coefficient)

❌ Not in the repo. See the week 10 slides (Elastix eq. 2.6) and week 4.

**They usually ask:** NCC between two images/volumes · NCC as an angle in degrees · within a mask/overlap

```python
a = a.ravel().astype(float); b = b.ravel().astype(float)
a0, b0 = a - a.mean(), b - b.mean()
ncc = np.sum(a0 * b0) / np.sqrt(np.sum(a0**2) * np.sum(b0**2))
angle = np.degrees(np.arccos(ncc))
```

- Use the formula **in the question**; some variants skip the mean subtraction (2025-1 adds 50 first and asks for the angle between the raw vectors)
- "Every second pixel" means `img.ravel()[::2]` (same for both images)
- Seen in: 2024-1 (3D, masked), 2025-1, 2025-2 (overlap region)

## 11. Landmark registration

**They usually ask:** F before/after · optimal translation · scale/rotation of the similarity transform · pixel value after warping · landmarks from a label image

```python
F = np.sum((src - dst) ** 2)
t_opt = dst.mean(axis=0) - src.mean(axis=0)            # translation-only optimum
tform = SimilarityTransform.from_estimate(src, dst)    # or EuclideanTransform
tform.scale, np.degrees(tform.rotation), tform.translation
F_after = np.sum((tform(src) - dst) ** 2)
warped = img_as_ubyte(warp(img, tform.inverse))
# landmarks from label image: regionprops(label_img) → centroid (row, col) → (x, y) = (col, row)
```

- Landmark points are (x, y); pixel lookups `img[row, col]`
- Seen in: 2022-2, 2023-1, 2023-2, 2024-2, 2025-1

## 12. 2D transforms (matrices, rotation, sampling)

**They usually ask:** pixel value after rotating around a centre · element of the combined matrix · transformed point positions · bilinear-sampled mean in an ROI

```python
rot = img_as_ubyte(rotate(img, 16, center=(20, 20)))   # center = (x, y) = (col, row)
T = np.array([[1, 0, 5], [0, 1, 5], [0, 0, 1]])
R = np.array([[cos, -sin, 0], [sin, cos, 0], [0, 0, 1]])
M = R @ T                                               # T applied first (right to left)
src_pts = np.linalg.inv(M) @ dst_pts_h                  # backward mapping for sampling
vals = ndimage.map_coordinates(img, [rows, cols], order=1)   # bilinear
```

- "Clockwise" vs the sign of the angle: if no option matches, flip the sign
- Seen in: 2022-2, 2023-1, 2025-1

## 13. 3D registration (SimpleITK)

**They usually ask:** which ortho view matches · affine matrix from roll/pitch/yaw + translation · estimated Euler parameters · MSE/NCC inside a mask · stitching/blending

- Reuse `lecture09`: `imshow_orthogonal_view`, rotation matrix helpers, `ImageRegistrationMethod`
- Masks on volumes: `sitk.GetArrayFromImage` → numpy → `threshold_otsu`, `closing(mask, footprint=ball(5))`, `erosion(mask, footprint=ball(3))`
- `transform.SetTranslation([...])` takes a list, not a numpy array
- Seen in: 2023-1, 2023-2, 2024-1, 2025-2

## 14. Evaluation metrics

```
sensitivity = TP / (TP + FN)        precision = TP / (TP + FP)
specificity = TN / (TN + FP)        accuracy  = (TP + TN) / N
```

- 2024-2: TP=18, sensitivity 0.82 → FN = 18/0.82 − 18 ≈ 4
- Seen in: 2024-2, 2025-2 (false positives); older exams (precision, accuracy)

## 15. Theory MCQ

Facts that have appeared:

- **Hough** finds lines/circles (not shortest paths). **DP** finds shortest paths
- **Haar features** are fast thanks to the **integral image** (Viola-Jones, week 11)
- **Procrustes** aligns several point clouds (groupwise), from the shape models lecture (week 12)
- **Prewitt/Sobel** detect gradients/edges
- Slowly changing light needs **background estimation + difference + moving-object analysis**
- RGB [255, 255, 255] = white

Read through the slides for weeks 5, 11 and 12 once.

## 16. Frame rate / bandwidth

```
transfer_fps = bandwidth_bytes_per_s / (W * H * 3)
process_fps  = 1 / processing_time_s
system_fps   = min(transfer_fps, process_fps)
bandwidth    = fps_measured * W * H * 3
```

- 2022-2: 30 MB/s, 1024×768×3 → 12.7 fps; 54 ms → 18.5 fps → answer 12

## 17. Dynamic programming path / Hough

❌ Not in the repo. See the week 5 slides.

```python
acc = img.astype(float).copy()
for r in range(1, acc.shape[0]):
    for c in range(acc.shape[1]):
        acc[r, c] += acc[r - 1, max(c - 1, 0):c + 2].min()
acc[-1].min()        # cost of the best path
```

- Hough: `rho = x*cos(θ) + y*sin(θ)`; two points share a line where their sinograms cross
- 2025-2 variant: first and last column are set to 0 / excluded

---

## General gotchas

- `img[row, col]` vs points `(x, y)`; skimage `rotate(center=(x, y))`
- Older exams (2021) use **1-based** matrix coordinates
- `img_as_ubyte` after `warp`/`rotate`/`gaussian` when asked for a byte value
- uint8 arithmetic overflows: `astype(float)` before subtracting
- `np.std` uses ddof=0 by default; `np.cov` uses ddof=1. If no option matches, try the other
- Always plot: catches wrong thresholds and answers the "which image" questions
