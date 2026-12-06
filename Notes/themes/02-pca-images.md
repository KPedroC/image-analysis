# 02 · PCA on images

**In one sentence:** the same PCA as on a table, but every photo is flattened into one long row of pixel values.

## The idea

- Take N photos of the same size. Flatten each into one long row (all pixel values one after another).
- Now you have a table: N rows, and as many columns as pixels. Do PCA on it (read [01](01-pca-table.md) first).
- **Average image** = the mean of all rows, reshaped back into a picture.
- Each photo gets coordinates in PCA space. Photos close together there look alike.
- PC1 shows the biggest visual difference in the set (e.g. "flower size").

## Words you need

| Word | Meaning |
|---|---|
| flatten | turn a 2D/3D image into one long list of numbers |
| average image | pixel-wise mean of all photos |
| SSD (sum of squared differences) | how different two images are: square each pixel difference and add them up |
| projected / PCA coordinates | where a photo lands in PCA space |
| synthesize | make a fake image: average + some amount of a PC |

## How the exam asks it

- "% explained by PC1 / first two"
- "Which photo is furthest from the average?" → largest SSD to the average
- "Which two are furthest apart on PC1?" → smallest and largest PC1 coordinate
- "Which photo is closest to this new photo in PCA space?" → project the new photo, find the nearest
- 🖼 "What does the average / synthesized image look like?"

## How to solve it

Template: **2. PCA on images**. Give it the list of files and (optionally) the new photo. It prints all the usual answers with file names.

```python
X, shape = image_matrix(files)               # rows = photos, values 0–255
pca, mean_img, proj = image_pca(X, n_components=5)
q = pca.transform(io.imread(new).astype(float).ravel()[None])[0]
files[nearest(proj, q)]                      # closest photo
files[nearest(proj, q, [1])]                 # closest using only PC2
```

## Worked example (2024-1 flowers)

> "Compute 5 PCs of 15 flower photos. How much does PC1 explain? Which two flowers are furthest apart on PC1?"

```python
X, shape = image_matrix(sorted(glob.glob("flowers/flower*.jpg")))
pca, mean_img, proj = image_pca(X, 5)       # PC1: 48.8 %
# PC1 min/max → flower12 and flower10 ✓
```

## From the course

- Slides: [PCA on images](../../Lecture-Slides/week03b-pca-images.pdf) (faces: PC1 explains 40%, p11), [PCA tutorial](../../Lecture-Slides/week01b-pca-tutorial.pdf)
- Exercise: `exercise/lecture08/lect-8.ipynb`: the cats. Section 3 (mean cat), 4 (find a similar cat with SSD), 5–7 (PCA, cats in PCA space, identification)

## Traps

- Keep values 0–255 (`astype(float)`, not `img_as_float`). SSD answers in the tens of millions confirm this
- Convert to float **before** subtracting images (uint8 wraps around)
- "Only using the 2nd component" → compare PC2 coordinates only
- Visual answers can be flipped (PC sign). Compare shapes, not orientation

Practice: [exam-index](../exam-index.md), row "PCA on images".
