# 03 · BLOB analysis

**Practise:** [`Theme-Solutions/03-blob-analysis.ipynb`](../../Theme-Solutions/03-blob-analysis.ipynb): past 2021–2023 questions of this type, data already loaded.

**What is this?**
After you make a black-and-white image, you have white spots. Each separate white spot is a BLOB.
The computer can count the spots and measure each one (size, outline, roundness). Then you keep only the spots you want, like "only the round ones".

## The idea

- After thresholding (keeping pixels above/below a cut-off, see 01) you have white islands on a black background.
- Each island (connected group of white pixels) is a **BLOB** (Binary Large OBject).
- The computer gives each BLOB a number, its **label** (1, 2, 3, …). The result is a **labelled image**: every pixel holds the label of its BLOB, 0 = background.
- Then it measures each BLOB: area, perimeter, centre.
- Then you keep only the BLOBs that look right, e.g. "area between 1000 and 4000" removes tiny noise and huge background areas.
Filtering by area, step by step (`.` = black background · numbers = BLOB labels):

```
labelled image              BLOB table                     keep area > 2
1 1 . . 3                   label  area                     1 1 . . .
1 1 . . .         →           1     4     ✓ keep     →      1 1 . . .
. . . 2 2                     2     3     ✓ keep            . . . 2 2
. . . 2 .                     3     1     ✗ too small       . . . 2 .
```

Circularity: same area, different outline length. A circle has the shortest possible outline for its area, so the formula is built to give 1 for a circle:

```
round:   ● perimeter short → circularity ≈ 1
long:    ━━━━━━ perimeter long → circularity small (e.g. 0.4)
```

Labelling (`0` = black background · `1` = white in the binary image · in the labelled image each number is a BLOB label):

```
binary image            labelled
0 1 1 0 0 0             0 1 1 0 0 0
0 1 1 0 1 1      →      0 1 1 0 2 2      2 BLOBs: #1 area 4, #2 area 3
0 0 0 0 1 0             0 0 0 0 2 0
```

## Words you need

| Word | Meaning |
|---|---|
| label | the number given to one BLOB (1, 2, 3, …). 0 = background |
| area | number of pixels in the BLOB |
| perimeter | length of its outline, in pixels (an estimate, since the outline is made of pixel edges) |
| circularity | how round it is. Exam formula: `2·√(π·area) / perimeter` → 1 = circle, smaller = less round. The slides use the inverse (`perimeter / (2·√(π·area))`, ≥ 1). Use the formula in the question. Why it works: a circle with radius r has area πr², so √(π·area) = πr and 2·πr = its perimeter |
| centre of mass / centroid | the average position of its pixels, `(row, col)` |
| connectivity | whether diagonal pixels count as touching. 8-connectivity = yes (default here), 4-connectivity = only up/down/left/right |
| touching the border | BLOBs cut off by the image edge, sometimes removed (`clear_border`) |

## How the exam asks it

- "How many BLOBs are found?" (before or after filtering)
- "What is the area / perimeter of the largest BLOB?"
- "Which letters are left after filtering?" → show the image and read it
- "Average colour inside each BLOB", "distance of each centre to the image centre"

## How to solve it

Template: **4. BLOB analysis on a photo**. Fill in: the image, how to make it binary, morphology steps, filter limits.

```python
lab, df = blob_table(clean, rgb=rgb)       # lab = labelled image; df = table, one row per BLOB: area, perimeter, circularity, row, col, mean_R …
kept_img, kept = keep_blobs(lab, df, area=(100, None), circularity=(0.7, None))   # kept_img = mask of kept BLOBs, kept = their rows
len(df), len(kept)                         # counts before / after
df["area"].max()                           # largest area
```

- `clean` = your binary image after morphology. `rgb=rgb` adds each BLOB's average colour (`mean_R`, `mean_G`, `mean_B`).
- `(100, None)` means "larger than 100, no upper limit". `(lo, hi)` keeps `lo < value < hi`.

## Worked example (2025-2 candy on conveyor belt)

> "Gray, threshold 0.65 (below = foreground). Closing radius 3, then erosion radius 1. How many BLOBs? Keep circularity > 0.7 and area > 100: how many candy candidates?"

```python
gray = load_gray("mm.jpg")
clean = closing(gray < 0.65, footprint=disk(3))   # threshold, then morphology in order (see 01)
clean = erosion(clean, footprint=disk(1))
lab, df = blob_table(clean)                 # 147 BLOBs → "between 140 and 150" ✓
_, kept = keep_blobs(lab, df, area=(100, None), circularity=(0.7, None))   # 42 → "between 40 and 45" ✓
```

## From the course

- Slides: [week 6 BLOB analysis](../../Lecture-Slides/week06-blob-analysis.pdf): connectivity p5–12, features (area, compactness, perimeter) p19–25, circularity p26–31
- Exercise: `Exercises/lecture05/lect-5.ipynb`: LEGO classification and cell counting (threshold → morphology → label → filter by area/circularity)

## Traps

- Centroid is `(row, col)`, not `(x, y)`. For distances to the image centre use `np.array(img.shape) / 2`, which is also `(row, col)`
- "Larger than" is strict (`>`): `keep_blobs` uses strict limits
- Always look at the kept BLOBs (`show(kept_img)`): it catches a wrong threshold direction
- The BLOB count depends a lot on morphology. Follow the text exactly

Practice: [exam-index](../exam-index.md), row "BLOB analysis".
