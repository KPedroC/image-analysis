# 07 · Change detection

**Practise:** every past question of this type, by exam: [exam-index → 07](../exam-index.md#07-change-detection). Each links to the exam's `my-solution.ipynb`.

**What is this?**
A camera looks at a scene that mostly stays the same. You keep a picture of what it normally looks like (the background).
Each new picture is compared with the background. Pixels that are very different have changed: something moved there.

## The idea

- A camera films a mostly still scene. You want to know what moved.
- Keep a **background image** (also called the background model): what the scene normally looks like.
- Update it slowly so it follows slow changes (like daylight fading), but not quick ones (a person walking by):
  `background = α · background + (1 − α) · new_frame`
  - α (alpha) = a number between 0 and 1: how much of the old background you keep
  - (1 − α) = how much of the new frame you mix in
  - This is a weighted average, done pixel by pixel
- α close to 1 (the slides use 0.95) = the background changes slowly (95 % old, 5 % new).
- Changed pixels = where `|new_frame − background|` (the absolute difference, see below) is bigger than a **threshold** (a cut-off value you are given).

One pixel over time (α = 0.9, threshold 50). Each frame is compared with the background **before** it is updated:

```
step      frame value    background after update             changed? (frame vs previous background)
start        100         100 (= first frame)
frame 1      102         0.9·100 + 0.1·102 = 100.2           |102 − 100| = 2      no
frame 2      200         0.9·100.2 + 0.1·200 = 110.2         |200 − 100.2| = 99.8 YES (a person walked in)
```

On a whole image (`●` = bright object · `.` = black / unchanged · `#` = white / changed):

```
background          new frame           |difference| > threshold
. . . . .           . . . . .           . . . . .
. . . . .     vs    . . ● ● .     →     . . # # .    ← changed pixels
. . . . .           . . ● ● .           . . # # .
```


## Words you need

| Word | Meaning |
|---|---|
| frame | one image from the video |
| background (model) | an image of what the scene normally looks like, built from earlier frames |
| α (alpha) | how much of the old background you keep (0–1) |
| threshold | the cut-off: differences above it count as "changed" |
| absolute difference | `np.abs(a − b)`: how much each pixel differs, ignoring the sign |
| changed pixels | pixels whose difference is above the threshold |

## How the exam asks it

- "How many pixels are changed?" / "What percentage?"
- "What is the max / mean of the background image (in a region)?"
- "What is the threshold?" (sometimes mean + 2·std of the difference image: average difference plus 2 standard deviations, i.e. "clearly bigger than usual")
- "How many BLOBs / largest BLOB in the change image?" → see [03](03-blob-analysis.md)

## How to solve it

Template: **7. Change detection**. Fill in the frames, the new frame, α, the threshold, and whether to update before differencing (differencing = computing the difference image).

```python
# 0.85 and 400 are example values from the question
alpha = 0.85
bg = frames[0].copy()                        # start: the first frame is the background
for frame in frames[1:]:                     # then update with each later frame, oldest first
    bg = alpha * bg + (1 - alpha) * frame    # alpha = weight of the OLD background
diff = np.abs(new - bg)
changed = diff > 400                         # True/False image
changed.sum()                                # number of True pixels
```

## Worked example (2025-2, on CT slices)

The "frames" here are CT slices (`.dcm` = DICOM medical image files, see [02 · CT](02-ct-segmentation.md)). Same method.

> "Background starts as 1-020.dcm, update with 1-021 … 1-030, α = 0.85. Max of the background? Compare 1-040 with it, threshold 400: how many changed pixels?"

```python
frames = [pydicom.dcmread(f"1-0{i}.dcm").pixel_array.astype(float) for i in range(20, 31)]
bg = frames[0].copy()
for frame in frames[1:]:
    bg = 0.85 * bg + 0.15 * frame
bg.max()                                   # 1475 → "between 1400 and 1600" ✓
(np.abs(pydicom.dcmread("1-040.dcm").pixel_array.astype(float) - bg) > 400).sum()   # 8438 → "between 8000 and 9000" ✓
```

## From the course

- Slides: [week 2](../../Lecture-Slides/week02-acquisition-change-detection.pdf#page=66) p66–92: frame rates p68, background update formula p81, change detection program p82
- Exercise: `Exercises/lecture02b/lect-2b.ipynb`: image differencing and background subtraction

## Traps

- **Order:** some questions update the background with the new frame **before** comparing, others compare first. Read it (`update_before_diff` in the template)
- Photos: convert both to gray first (`color.rgb2gray`)
- α is the weight of the **old** background, (1 − α) the weight of the new frame. Don't swap them

Practice: [exam-index](../exam-index.md), row "Change detection".
