# 02 · CT segmentation + DICE

**Practise:** every past question of this type, by exam: [exam-index → 02](../exam-index.md#02-ct-segmentation--dice). Each links to the exam's `my-solution.ipynb`.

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

## How to solve it: the pipeline in 6 moves

The text usually gives a numbered list of steps. Match each one to a move:

```
load → ROI statistics → limits → threshold "between" → morphology → BLOBs → DICE
```

**1. Load: which file is which?**
The text names the files. An "expert annotation" or "ROI" is a mask file: load it with `> 0` to get True/False.

```python
ct = pydicom.dcmread(D + "slice.dcm").pixel_array.astype(float)   # 2D grid of HU values
liver_roi = io.imread(D + "LiverROI.png") > 0                      # True = the expert's liver pixels
```

Decide which mask does which job:
- **Sample ROI** → only for computing μ and σ (step 2)
- **Ground truth** → only for DICE (step 6). The DICE step in the text names it.
- Sometimes it's the **same file for both jobs** (2023-1 abdominal: `LiverROI.png`), sometimes two files (2023-2 heart: `BloodROI.png` and `BloodGT.png`)

**2. ROI statistics: values inside the mask only**

```python
vals = ct[liver_roi]          # flat list: one HU value per liver pixel
mu, sd = vals.mean(), vals.std()
```

`ct[mask]` keeps only the pixels where the mask is True. Taking the mean of the whole `ct` instead would mix in air and bone.

**3. Limits: which k?**
"Average minus/plus the standard deviation" → k = 1. "μ ± 3σ" → k = 3. Fixed numbers in the text → use them directly.

```
          lo        μ        hi
  ─────────┼────────┼────────┼─────────→ HU
           |<─ k·σ ─>|<─ k·σ ─>|
                kept as organ
```

```python
lo, hi = mu - 1 * sd, mu + 1 * sd
```

**4. Threshold "between": a new True/False image, same size as `ct`**

```python
seg = (ct > lo) & (ct < hi)   # brackets required; strict "between"
```

Nothing is removed from `ct`: every pixel just gets a yes/no. The 2D shape is kept, because morphology and BLOBs need to know which pixels are neighbours.

**5. Morphology: copy the text's steps one by one, in order**

```python
seg = dilation(seg, footprint=disk(3))
seg = erosion(seg, footprint=disk(10))
seg = dilation(seg, footprint=disk(10))
```

**6. BLOBs, then DICE**
Same code as guide 03: label → measure → keep. "Remove area < 1500 or area > 7000" means keep the opposite.

```python
lab = measure.label(seg)
props = measure.regionprops(lab)
print("BLOBs before filtering:", len(props))
keep = [p.label for p in props if 1500 <= p.area <= 7000 and p.perimeter >= 300]
seg = np.isin(lab, keep)

print("DICE:", 2 * (seg & liver_roi).sum() / (seg.sum() + liver_roi.sum()))   # 2·|both| / (|seg| + |gt|)
```

Extra answers: `[p.area for p in props]` gives every area (use `min`/`max`), `ct[seg].mean()` / `np.median(ct[seg])` give HU under your final mask.

Full examples: the Heart CT section in [`Exams/2023-2-fall/my-solution.ipynb`](../../Exams/2023-2-fall/my-solution.ipynb) and the Abdominal CT section in [`Exams/2023-1-spring/my-solution.ipynb`](../../Exams/2023-1-spring/my-solution.ipynb).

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
2 * (seg & gt).sum() / (seg.sum() + gt.sum())    # DICE 0.73 → "between 0.70 and 0.75" ✓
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
