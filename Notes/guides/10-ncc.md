# 10 · NCC (normalised correlation coefficient)

**Practise:** every past question of this type, by exam: [exam-index → 10](../exam-index.md#10-ncc). Each links to the exam's `my-solution.ipynb`.

**What is this?**
NCC is one number that says how alike two images are.
1 means the same pattern, 0 means nothing in common. Multiplying all pixels by the same number (e.g. a copy at half brightness) doesn't change it.

## The idea

- Flatten both images into long lists of numbers (**vectors**). Think of each list as an arrow in a space with one axis per pixel.
- NCC is the **cosine of the angle** θ (theta) between the two arrows.
  - Same direction (angle 0°) → NCC = 1 → images match
  - At right angles (90°) → NCC = 0 → unrelated
- "Normalised" = divided by the arrow lengths, so only the direction counts. Scaling all pixels by one factor keeps the direction: a darker copy still gives NCC = 1.
- Adding a constant to all pixels *does* change the course's NCC (no mean subtraction). Only the mean-subtracted version ignores that.
```
            b
           ↗
          /
         /  θ
        /─────────→ a

NCC = cos θ
  θ = 0°    → NCC = 1    same pattern
  θ = 90°   → NCC = 0    unrelated
  θ = 180°  → NCC = −1   opposite (only with mean subtraction: pixels are never negative)
```

Tiny examples (no mean subtraction):

```
a = [1, 2, 3]   b = [2, 4, 6]   → b = 2 × a (brighter)  → NCC = 1,  angle 0°
a = [1, 0]      b = [0, 1]      → nothing in common      → NCC = 0,  angle 90°
```


## The formula

```
NCC = Σ(a·b) / √( Σ(a·a) · Σ(b·b) )
angle in degrees = arccos(NCC)
```
- a, b = the pixel values of the two images, same position in both
- Σ = sum over all pixels (here Σ means "add up", not a covariance)
- top: multiply matching pixels and add up (how much they agree)
- bottom: the two arrow lengths multiplied, so the result is between −1 and 1
- arccos = inverse cosine: turns the NCC back into the angle θ

Two versions appear:
- **Without mean subtraction**: the course's definition (week 4 and week 10 slides): NCC = cos θ of the raw vectors. Used in 2025-1 and 2025-2
- **With mean subtraction**: Elastix manual equation 2.6 (2024-1 refers to it). Subtract each image's mean (average pixel value) from its pixels first, then use the same formula

Use the formula **printed or referred to in the question**. The template prints both.

## How the exam asks it

- "What is the NCC between the two images?"
- "Express the NCC as an angle in degrees"
- "…only inside the mask / overlap region" (mask = True/False image saying which pixels to use)
- "…using every second pixel" → `a.ravel()[::2]`

## How to solve it

Template: **10 NCC**: with mean subtraction, as value and angle; for the slides' version leave out the `- mean()`.

```python
a_vals, b_vals = a[overlap], b[overlap]      # only pixels in the mask (no mask: a.ravel(), b.ravel())
a0, b0 = a_vals - a_vals.mean(), b_vals - b_vals.mean()   # with mean subtraction; raw formula: skip this line
ncc = np.sum(a0 * b0) / np.sqrt(np.sum(a0 ** 2) * np.sum(b0 ** 2))
angle = np.degrees(np.arccos(ncc))           # as an angle in degrees
```

## Worked example (2025-2, 3D volumes)

Volume = a 3D image (a stack of slices); voxel = a 3D pixel.

> "Overlap = voxels non-zero in both volumes. NCC (formula shown, no mean subtraction) in degrees?"

```python
overlap = (A != 0) & (B != 0)
a_vals, b_vals = A[overlap], B[overlap]      # formula shown: NO mean subtraction
ncc = np.sum(a_vals * b_vals) / np.sqrt(np.sum(a_vals ** 2) * np.sum(b_vals ** 2))
np.degrees(np.arccos(ncc))                   # 33.6° → "between 21 and 40" ✓
```

With mean subtraction it would be 74°, a different option. That's why you check the formula.

## From the course

- Slides: [week 4](../../Lecture-Slides/week04-filtering-morphology.pdf#page=65) p65–69 (NCC for template matching = cos θ; template matching = sliding a small image, the template, over a big one to find where it fits best), [week 10](../../Lecture-Slides/week10-advanced-registration.pdf#page=38) p38 (NCC as a registration measure)
- Elastix manual chapter 2 (week 10 reading) for equation 2.6
- Exercise: none in the repo

## Traps

- Convert to float first
- Same pixels for both images (same mask, same `[::2]`)
- 2025-1 normalises each image (mean 0, std 1, then +50) **before** computing. Follow those steps first

Practice: [exam-index](../exam-index.md), row "NCC".
