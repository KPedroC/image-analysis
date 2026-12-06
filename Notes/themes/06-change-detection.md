# 06 · Change detection

**In one sentence:** keep a running "background" image, compare each new frame with it, and pixels that differ a lot have changed.

## The idea

- A camera films a mostly still scene. You want to know what moved.
- Keep a **background image**: what the scene normally looks like.
- Update it slowly so it follows slow changes (like light):
  `background = α · background + (1 − α) · new_frame`
- α close to 1 (the slides use 0.95) = the background changes slowly.
- Changed pixels = where `|new_frame − background|` is bigger than a threshold.

## Words you need

| Word | Meaning |
|---|---|
| frame | one image from the video |
| α (alpha) | how much of the old background you keep (0–1) |
| absolute difference | `np.abs(a − b)`: how much each pixel differs, ignoring the sign |
| changed pixels | pixels whose difference is above the threshold |

## How the exam asks it

- "How many pixels are changed?" / "What percentage?"
- "What is the max / mean of the background image (in a region)?"
- "What is the threshold?" (sometimes mean + 2·std of the difference image)
- "How many BLOBs / largest BLOB in the change image?" → see [04](04-blob-analysis.md)

## How to solve it

Template: **7. Change detection**. Fill in the frames, the new frame, α, the threshold, and whether to update before differencing.

```python
bg = update_background(frames, alpha=0.85)   # starts with frames[0], then updates with the rest
diff = np.abs(new - bg)
changed = diff > 400
changed.sum()
```

## Worked example (2025-2, on CT slices)

> "Background starts as 1-020.dcm, update with 1-021 … 1-030, α = 0.85. Max of the background? Compare 1-040 with it, threshold 400: how many changed pixels?"

```python
frames = [load_dicom(f"1-0{i}.dcm") for i in range(20, 31)]
bg = update_background(frames, 0.85)
bg.max()                                   # 1475 → "between 1400 and 1600" ✓
(np.abs(load_dicom("1-040.dcm") - bg) > 400).sum()   # 8438 → "between 8000 and 9000" ✓
```

## From the course

- Slides: [week 2](../../Lecture-Slides/week02-acquisition-change-detection.pdf#page=66) p66–92: frame rates p68, background update formula p81, change detection program p82
- Exercise: `exercise/lecture02b/lect-2b.ipynb`: image differencing and background subtraction

## Traps

- **Order:** some questions update the background with the new frame **before** comparing, others compare first. Read it (`update_before_diff` in the template)
- Photos: convert both to gray first (`load_gray`)
- α is the weight of the **old** background

Practice: [exam-index](../exam-index.md), row "Change detection".
