# 04 · BLOB analysis

**In one sentence:** find each separate white object in a black/white image, then count, measure and filter them.

## The idea

- After thresholding you have white islands on a black background.
- Each island (connected group of white pixels) is a **BLOB** (Binary Large OBject).
- The computer gives each BLOB a number (label 1, 2, 3, …) and measures it: area, perimeter, centre.
- Then you keep only the BLOBs that look right, e.g. "area between 1000 and 4000" removes tiny noise and huge background areas.

```
binary image            labelled
0 1 1 0 0 0             0 1 1 0 0 0
0 1 1 0 1 1      →      0 1 1 0 2 2      2 BLOBs: #1 area 4, #2 area 3
0 0 0 0 1 0             0 0 0 0 2 0
```

## Words you need

| Word | Meaning |
|---|---|
| area | number of pixels in the BLOB |
| perimeter | length of its outline |
| circularity | how round it is. Exam formula: `2·√(π·area) / perimeter` → 1 = circle, smaller = less round. The slides use the inverse (`perimeter / 2·√(π·area)`, ≥ 1). Use the formula in the question |
| centre of mass / centroid | the average position of its pixels, `(row, col)` |
| connectivity | whether diagonal pixels count as touching (default: yes) |
| touching the border | BLOBs cut off by the image edge, sometimes removed (`clear_border`) |

## How the exam asks it

- "How many BLOBs are found?" (before or after filtering)
- "What is the area / perimeter of the largest BLOB?"
- "Which letters are left after filtering?" → show the image and read it
- "Average colour inside each BLOB", "distance of each centre to the image centre"

## How to solve it

Template: **4. BLOB analysis on a photo**. Fill in: the image, how to make it binary, morphology steps, filter limits.

```python
lab, df = blob_table(clean, rgb=rgb)       # df = one row per BLOB: area, perimeter, circularity, row, col, mean_R …
kept_img, kept = keep_blobs(lab, df, area=(100, None), circularity=(0.7, None))
len(df), len(kept)                         # counts before / after
df["area"].max()                           # largest area
```

`(100, None)` means "larger than 100, no upper limit".

## Worked example (2025-2 candy on conveyor belt)

> "Gray, threshold 0.65 (below = foreground). Closing radius 3, then erosion radius 1. How many BLOBs? Keep circularity > 0.7 and area > 100: how many candy candidates?"

```python
gray = load_gray("mm.jpg")
clean = morph(gray < 0.65, ("close", 3), ("erode", 1))
lab, df = blob_table(clean)                 # 147 BLOBs → "between 140 and 150" ✓
_, kept = keep_blobs(lab, df, area=(100, None), circularity=(0.7, None))   # 42 → "between 40 and 45" ✓
```

## From the course

- Slides: [week 6 BLOB analysis](../../Lecture-Slides/week06-blob-analysis.pdf): connectivity p5–12, features (area, compactness, perimeter) p19–25, circularity p26–31
- Exercise: `exercise/lecture05/lect-5.ipynb`: LEGO classification and cell counting (threshold → morphology → label → filter by area/circularity)

## Traps

- Centroid is `(row, col)`. For distances to the image centre use `np.array(img.shape) / 2`
- "Larger than" is strict (`>`): `keep_blobs` uses strict limits
- Always look at the kept BLOBs (`show(kept_img)`): it catches a wrong threshold direction
- The BLOB count depends a lot on morphology. Follow the text exactly

Practice: [exam-index](../exam-index.md), row "BLOB analysis".
