# 06 · PCA on images

**Practise:** every past question of this type, by exam: [exam-index → 06](../exam-index.md#06-pca-on-images). Each links to the exam's `my-solution.ipynb`.

**What is this?**
The same PCA as in [05 · PCA on a table](05-pca-table.md), but each row of the table is a whole photo.
Reminder: PCA finds the few directions in which the rows differ the most, and gives each row a coordinate along them.
Photos that look alike end up close together. The exam asks which photo is most similar, most different, or what the "average photo" looks like.

## The idea

- Take N photos of the same size. Flatten each into one long row (all pixel values one after another).
- Now you have a table: N rows, and as many columns as pixels. Do PCA on it (read [05](05-pca-table.md) first).
- **Average image** = the mean of all rows, reshaped back into a picture.
- PCA gives new axes, the **principal components** (PC1, PC2, …). Each PC is itself an image-sized list of numbers: a "pattern" of how photos differ from the average.
- PC1 is the biggest visual difference in the set (e.g. "flower size"), PC2 the next biggest, and so on.
- **Projecting** a photo = asking "how much of PC1, PC2, … does it contain?". The answers are its coordinates in PCA space.
- Photos close together in PCA space look alike.
- To compare two photos directly (no PCA), use **SSD**: subtract pixel by pixel, square, add up. 0 = identical, bigger = more different.
```
photo 1 (2 × 3)       flattened row
 1  2  3         →    [ 1  2  3  4  5  6 ]
 4  5  6
photo 2               
 7  8  9         →    [ 7  8  9  1  2  3 ]
 1  2  3
                      ─────────────────────
average image    =    [ 4  5  6  2.5 3.5 4.5 ]   (mean of each column)
                 →     4    5    6
                      2.5  3.5  4.5               (reshaped back)

SSD(photo 1, photo 2) = (1−7)² + (2−8)² + (3−9)² + (4−1)² + (5−2)² + (6−3)² = 108 + 27 = 135
```

In PCA space every photo is a point. Close points = similar photos:

```
PC2
 │    ● flower03
 │                  ● flower07
 │        ★ new photo
 │      ● flower13  ← closest to ★ → answer
 └──────────────────────── PC1
```


## Words you need

| Word | Meaning |
|---|---|
| flatten | turn a 2D/3D image (e.g. 2 × 3 pixels) into one long list of numbers (6 values) |
| principal component (PC) | one new axis found by PCA; PC1 = direction of most variation |
| % explained | how much of all the variation between photos one PC captures |
| average image | pixel-wise mean of all photos |
| SSD (sum of squared differences) | how different two images are: square each pixel difference and add them up |
| projected / PCA coordinates | where a photo lands in PCA space: one number per PC |
| PCA space | a plot with PC1, PC2, … as axes; each photo is one point |
| synthesize | make a fake image: average image + (some number) × a PC image |

## How the exam asks it

- "% explained by PC1 / first two"
- "Which photo is furthest from the average?" → largest SSD to the average image
- "Which two are furthest apart on PC1?" → smallest and largest PC1 coordinate
- "Which photo is closest to this new photo in PCA space?" → project the new photo, find the nearest point (straight-line distance)
- 🖼 "What does the average / synthesized image look like?"

## How to solve it

Template: **06 PCA on images**. Give it the list of files and (optionally) the new photo. It prints all the usual answers with file names.

```python
imgs = [io.imread(f) for f in files]
X = np.array([im.astype(float).ravel() for im in imgs])   # one flattened photo per row, values 0–255
mean_img = X.mean(axis=0)                    # average image (reshape with imgs[0].shape to look at it)
pca = PCA(n_components=5).fit(X)
pca.explained_variance_ratio_                # share of the TOTAL variation per PC (0–1)
pca.explained_variance_ratio_[:2].sum() * 100   # "% of the total variation explained by the first two"
proj = pca.transform(X)                      # PCA coordinates, one row per photo
q = pca.transform(io.imread(new).astype(float).ravel()[None])[0]   # project the new photo ([None] = make it a 1-row table)
files[np.argmin(np.linalg.norm(proj - q, axis=1))]          # closest photo
files[np.argmin(np.abs(proj[:, 1] - q[1]))]                 # closest using only PC2
```

## Worked example (2024-1 flowers)

> "Compute 5 PCs of 15 flower photos. How much does PC1 explain? Which two flowers are furthest apart on PC1?"

```python
X = np.array([io.imread(f).astype(float).ravel() for f in sorted(glob.glob("flowers/flower*.jpg"))])
pca = PCA(n_components=5).fit(X); proj = pca.transform(X)   # PC1: 48.8 %
# PC1 min/max → flower12 and flower10 ✓
```

## From the course

- Slides: [PCA on images](../../Lecture-Slides/week03b-pca-images.pdf) (faces: PC1 explains 40%, p11), [PCA tutorial](../../Lecture-Slides/week01b-pca-tutorial.pdf)
- Exercise: `Exercises/lecture08/lect-8.ipynb`: the cats. Section 3 (mean cat), 4 (find a similar cat with SSD), 5–7 (PCA, cats in PCA space, identification)

## Traps

- Keep values 0–255 (`astype(float)`, not `img_as_float`). SSD answers in the tens of millions confirm this
- Convert to float **before** subtracting images (uint8 wraps around)
- "Only using the 2nd component" → compare PC2 coordinates only
- The sign of a PC is arbitrary (PCA may return −PC1 instead of PC1). So "average + 3·PC1" in your code may match "average − 3·PC1" in the answer. Check both

Practice: [exam-index](../exam-index.md), row "PCA on images".
