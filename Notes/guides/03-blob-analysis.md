# 03 · BLOB analysis

**Practise:** every past question of this type, by exam: [exam-index → 03](../exam-index.md#03-blob-analysis). Each links to the exam's `my-solution.ipynb`.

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

## How to solve it: the pipeline in 6 moves

Every BLOB question is some version of this chain. Find each step in the text, in order:

```
photo → gray → threshold → (morphology) → (clear border) → label → measure → filter / count
```

**1. Gray + threshold: which side is foreground?**
The text tells you: "below the threshold = foreground" → `gray < t`. Then sanity-check it against the picture: dark objects on a white background must become True. Pick the wrong side and the *background* becomes your BLOB. Full explanation + how to check: [guide 01, "Which side"](01-pixelwise-filters-morphology.md#which-side--or-).

```python
gray = color.rgb2gray(rgb)              # float 0–1
binary = gray < t                       # or > t, or an RGB rule: (r < 60) & (g < 200) & (b < 100)
```

**2. Otsu = just a number.** `t = threshold_otsu(gray)` picks the threshold for you. You still choose `<` or `>` yourself.

**3. Morphology**, if the text asks for it, in the text's order (see 01): `binary = closing(binary, footprint=disk(3))`.

**4. clear_border: remove anything touching the image edge** (only when the text says so):

```
before            after clear_border
1 1 0 0 0         0 0 0 0 0        ← touches the edge: gone
1 0 0 1 1         0 0 0 1 1
0 0 0 1 1         0 0 0 1 1        ← fully inside: stays
0 0 0 0 0         0 0 0 0 0
```

```python
from skimage.segmentation import clear_border
binary = clear_border(binary)
```

**5. label + measure: connectivity decides what "touching" means**
- 8-connectivity (default, `connectivity=2`): diagonal neighbours touch
- 4-connectivity (`connectivity=1`): only up, down, left and right

```python
lab = measure.label(binary, connectivity=2)   # 0 = background, 1..N = BLOB number
props = measure.regionprops(lab)              # list, one entry per BLOB
print("BLOBs:", len(props))                   # count before filtering
largest = max(props, key=lambda p: p.area)    # the BLOB itself → largest.perimeter, largest.centroid …
```

**6. Filter: "remove X" means keep the opposite**
"Remove area < 100 or circularity < 0.7" → keep `area >= 100 and circ >= 0.7`. Every `<` becomes `>=`, and every `or` becomes `and`.

```python
def circ(p):                            # exam formula: 1 = circle, smaller = long / ragged
    return 2 * np.sqrt(np.pi * p.area) / p.perimeter

keep = [p.label for p in props if p.area > 100 and circ(p) > 0.7]   # limits from the text
print("BLOBs kept:", len(keep))
kept_img = np.isin(lab, keep)           # mask of only the kept BLOBs → plt.imshow(kept_img)
```

Full example: the Mini figures section in [`Exams/2022-2-fall/my-solution.ipynb`](../../Exams/2022-2-fall/my-solution.ipynb).

Each `p` in `props` has what you need:

| You want | Code |
|---|---|
| area / perimeter | `p.area`, `p.perimeter` |
| centre | `p.centroid` → `(row, col)` |
| its label number | `p.label` |
| its pixels in another image | `img[lab == p.label]` → e.g. `.mean()` for average colour/gray |
| largest area (just the number) | `max(p.area for p in props)` |
| the largest BLOB itself | `max(props, key=lambda p: p.area)` → then `.perimeter`, `.centroid` … |

## Worked example (2025-2 candy on conveyor belt)

> "Gray, threshold 0.65 (below = foreground). Closing radius 3, then erosion radius 1. How many BLOBs? Keep circularity > 0.7 and area > 100: how many candy candidates?"

```python
gray = color.rgb2gray(io.imread("mm.jpg")[..., :3])   # colour photo → gray 0–1
clean = closing(gray < 0.65, footprint=disk(3))   # threshold, then morphology in order (see 01)
clean = erosion(clean, footprint=disk(1))
lab = measure.label(clean)
props = measure.regionprops(lab)            # len(props) = 147 BLOBs → "between 140 and 150" ✓
keep = [p.label for p in props
        if p.area > 100 and 2 * np.sqrt(np.pi * p.area) / p.perimeter > 0.7]
len(keep)                                   # 42 → "between 40 and 45" ✓
```

## From the course

- Slides: [week 6 BLOB analysis](../../Lecture-Slides/week06-blob-analysis.pdf): connectivity p5–12, features (area, compactness, perimeter) p19–25, circularity p26–31
- Exercise: `Exercises/lecture05/lect-5.ipynb`: LEGO classification and cell counting (threshold → morphology → label → filter by area/circularity)

## Traps

- Centroid is `(row, col)`, not `(x, y)`. For distances to the image centre use `np.array(img.shape) / 2`, which is also `(row, col)`
- "Larger than" is strict (`>`), "between" is `lo < value < hi`
- A 1-pixel BLOB can have perimeter 0 → circularity divides by zero. Filter on area first (`p.area > 100 and …`), and Python never computes the second part
- Always look at the kept BLOBs (`plt.imshow(kept_img)`): it catches a wrong threshold direction
- The BLOB count depends a lot on morphology. Follow the text exactly

Practice: [exam-index](../exam-index.md), row "BLOB analysis".
