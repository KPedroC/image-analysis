# 03 · CT segmentation + DICE

**In one sentence:** cut an organ out of a medical scan using its brightness, then check how well your cut matches the expert's drawing.

## The idea

- A CT scan is an X-ray slice of the body. Each pixel's value tells how dense the tissue is.
- Different tissues have different values: fat is low, liver is medium, bone is high.
- So you can find an organ by keeping only pixels in its value range (a threshold "between").
- The result is messy, so you clean it (morphology) and remove wrong blobs (by size/shape).
- Finally you compare your result with the expert's mask using the **DICE score**.

## Words you need

| Word | Meaning |
|---|---|
| DICOM (`.dcm`) | the scan file. `load_dicom(path)` gives the pixel values |
| Hounsfield units (HU) | the scale of CT values (week 1 slides): air −1000, fat −120, water 0, bone 400+. Soft tissue / organs sit a bit above 0 |
| ROI (region of interest) | a mask image: white where the expert marked a tissue |
| ground truth (GT) | the expert's "correct" segmentation |
| segmentation | your binary mask of the organ |
| DICE | overlap score from 0 (no overlap) to 1 (perfect) |

## DICE in plain words

```
DICE = 2 × (pixels in BOTH masks) / (pixels in mask A + pixels in mask B)
```

Two masks of 100 pixels each that share 80 pixels → DICE = 2·80 / 200 = 0.8.

## How the exam asks it

1. "What is the average HU in the kidney?" → `img[roi].mean()`
2. "What are the limits / class range?" → e.g. mean ± std of the ROI values
3. "How many BLOBs before filtering?" / "min and max area?"
4. "What is the DICE score?"
5. Sometimes "median HU under your mask" or "area in cm²"

## How to solve it

Template: `exam_template.ipynb` → **3. CT / DICOM segmentation**. Fill in:
1. the `.dcm` file and the GT mask
2. limits: either fixed numbers from the text (`lo, hi = 100, 250`) or from an ROI (`roi = load_mask(...)`, `k_std = 1`)
3. morphology steps in the order given
4. area / perimeter limits for the BLOB filter

The cell prints everything: limits, BLOB count, min/max area, HU stats, DICE.

## Worked example (2024-1 vertebra)

> "Pixels with HU above 200 are foreground. Closing with disk radius 3. BLOB analysis; keep BLOBs with area above 500. What are the min/max areas? What is the DICE?"

```python
img = load_dicom("1-353.dcm")
gt = load_mask("vertebra_gt.png")
seg = morph(img > 200, ("close", 3))
lab, df = blob_table(seg)                         # 30 BLOBs, areas 1 … 1467
seg, kept = keep_blobs(lab, df, area=(500, None)) # 1 BLOB left
dice(seg, gt)                                     # 0.73 → "between 0.70 and 0.75" ✓
img[seg].mean(), img[seg].std()                   # 374, 224 → "[350, 400] and [220, 230]" ✓
```

## From the course

- Slides: [week 7 pixel classification](../../Lecture-Slides/week07-pixel-classification.pdf) (CT tissue classes), [week 1](../../Lecture-Slides/week01a-intro.pdf#page=80) p80 (Hounsfield units)
- Exercise: `exercise/lecture06/lect-6.ipynb`: the spleen finder. Section 1 (explore a CT scan), 4 (object segmentation), 5 (DICE), 6 (test set). Almost the same pipeline as the exam

## Traps

- Limits from an ROI use the **ROI** pixels (`img[roi]`), not the whole image
- "Between t1 and t2" is strict: `t1 < value < t2`
- Do the morphology in the exact order of the text
- Area in cm²: pixel size 0.78 mm → one pixel = 0.078 × 0.078 cm²
- DICE needs both masks as True/False of the same shape

Practice: see [exam-index](../exam-index.md), row "CT + DICE".
