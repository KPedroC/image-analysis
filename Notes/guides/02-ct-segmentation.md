# 02 · CT segmentation + DICE

**Practise:** [`Theme-Solutions/02-ct-segmentation.ipynb`](../../Theme-Solutions/02-ct-segmentation.ipynb): past 2021–2023 questions of this type, data already loaded.

**What is this?**
A CT scan is a 3D X-ray of the body, viewed as 2D slices (images). In a CT scan, each organ has its own brightness. So you can cut out an organ by keeping only the pixels in its brightness range.
Then you clean up the result and check it against an expert's drawing. The check gives a score from 0 (no match) to 1 (perfect): the DICE score.

## The idea

- Each pixel's value tells how dense the tissue is, in Hounsfield units (HU).
- Different tissues have different values: fat is low, liver is medium, bone is high.
- So you can find an organ by keeping only pixels in its value range (a threshold "between": `lo < value < hi`).
- The result is a mask (True/False image) and it is messy. You clean it with morphology (erosion/closing etc., see 01) and remove wrong BLOBs (separate white spots, see 03) by size/shape.
- Finally you compare your result with the expert's mask using the **DICE score**.

```
Hounsfield scale (week 1 slides)
 −1000         −120      0       ~50          400+
───┼─────────────┼───────┼────────┼─────────────┼───────→
  air           fat    water    organs        bone

The pipeline:
CT slice → threshold "between" → clean (morphology) → BLOBs → keep right size → compare (DICE)
```


## Words you need

| Word | Meaning |
|---|---|
| DICOM (`.dcm`) | the scan file. `pydicom.dcmread(path).pixel_array.astype(float)` gives the pixel values |
| Hounsfield units (HU) | the scale of CT values = how dense the tissue is (week 1 slides): air −1000, fat ≈ −120, water 0, bone 400+. Soft tissue / organs sit a bit above 0 |
| mask | True/False image, same size as the scan. True (white) = the pixels of interest (see 00) |
| ROI (region of interest) | a mask image: white where the expert marked a tissue. `img[roi]` = the HU values of just those pixels |
| ground truth (GT) | the expert's "correct" segmentation |
| segmentation | your binary mask of the organ |
| mean / std | average value / standard deviation = how spread out the values are around the mean |
| BLOB | one separate white spot in a mask (see 03) |
| DICE | overlap score from 0 (no overlap) to 1 (perfect) |

## DICE in plain words

```
DICE = 2 × (pixels in BOTH masks) / (pixels in mask A + pixels in mask B)
```

- Top: the overlap. The `2 ×` makes a perfect match give exactly 1 (overlap counted once per mask).

`.` = black (False) · `#` = white (True):

```
your mask (A)        expert (B)          both (A and B)
. # # # . .          . . # # # .         . . # # . .
. # # # . .          . . # # # .         . . # # . .
A = 6 pixels         B = 6 pixels        both = 4 pixels

DICE = 2 · 4 / (6 + 6) = 8 / 12 = 0.67
```

Perfect overlap → 1. No overlap → 0.

## How the exam asks it

1. "What is the average HU in the kidney?" → `img[roi].mean()`
2. "What are the limits / class range?" → e.g. mean ± std of the ROI values: `lo = mean − k·std`, `hi = mean + k·std` (k from the text, often 1). This range holds most of the organ's values
3. "How many BLOBs before filtering?" / "min and max area?"
4. "What is the DICE score?"
5. Sometimes "median HU under your mask" or "area in cm²"

## How to solve it

Plain code, top to bottom. Change the file names, numbers and morphology order to match the text:

```python
ct = pydicom.dcmread(D + "slice.dcm").pixel_array.astype(float)   # HU values as a float image
roi = io.imread(D + "roi.png") > 0      # expert's ROI → True/False
gt = io.imread(D + "gt.png") > 0        # ground truth, for DICE

vals = ct[roi]                          # HU values of just the ROI pixels (flat list)
mu, sd = vals.mean(), vals.std()
lo, hi = mu - 3 * sd, mu + 3 * sd       # "mean ± 3 std": the k comes from the text
# or fixed limits from the text:  lo, hi = 100, 250

seg = (ct > lo) & (ct < hi)             # threshold "between" (strict)
seg = closing(seg, footprint=disk(3))   # morphology in the order given
seg = opening(seg, footprint=disk(5))

lab = measure.label(seg)                # number the BLOBs 1, 2, 3, …
props = measure.regionprops(lab)        # one entry per BLOB: .area, .perimeter, .centroid …
print("BLOBs before filtering:", len(props))
keep = [p.label for p in props if 2000 < p.area < 5000]   # strict limits from the text
seg = np.isin(lab, keep)                # mask of only the kept BLOBs

print("DICE:", dice(seg, gt))           # helper = 2 * (seg & gt).sum() / (seg.sum() + gt.sum())
```

Extra answers: `[p.area for p in props]` gives every area (use `min`/`max`), `ct[seg].mean()` / `np.median(ct[seg])` give HU under your final mask.

## Worked example (2024-1 vertebra)

> "Pixels with HU above 200 are foreground. Closing with disk radius 3. BLOB analysis; keep BLOBs with area above 500. What are the min/max areas? What is the DICE?"

```python
img = pydicom.dcmread("1-353.dcm").pixel_array.astype(float)
gt = io.imread("vertebra_gt.png") > 0
seg = closing(img > 200, footprint=disk(3))         # threshold, then closing with disk(3)
lab = measure.label(seg)                          # number the BLOBs
props = measure.regionprops(lab)                  # 30 BLOBs
areas = [p.area for p in props]                   # min(areas), max(areas) → 1 … 1467
keep = [p.label for p in props if p.area > 500]   # 1 BLOB left
seg = np.isin(lab, keep)
dice(seg, gt)                                    # 0.73 → "between 0.70 and 0.75" ✓
img[seg].mean(), img[seg].std()                   # HU under the final mask: 374, 224 → "[350, 400] and [220, 230]" ✓
```

## From the course

- Slides: [week 7 pixel classification](../../Lecture-Slides/week07-pixel-classification.pdf) (CT tissue classes), [week 1](../../Lecture-Slides/week01a-intro.pdf#page=80) p80 (Hounsfield units)
- Exercise: `Exercises/lecture06/lect-6.ipynb`: the spleen finder. Section 1 (explore a CT scan), 4 (object segmentation), 5 (DICE), 6 (test set). Almost the same pipeline as the exam

## Traps

- Limits from an ROI use the **ROI** pixels (`img[roi]`), not the whole image
- "Between t1 and t2" is strict: `t1 < value < t2` (`(img > t1) & (img < t2)`)
- Do the morphology in the exact order of the text
- Area in cm²: number of pixels × area of one pixel. The question gives the pixel size, e.g. 0.78 mm = 0.078 cm → one pixel = 0.078 × 0.078 cm²
- DICE needs both masks as True/False of the same shape

Practice: see [exam-index](../exam-index.md), row "CT + DICE".
