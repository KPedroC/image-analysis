# 09 · NCC (normalised correlation coefficient)

**In one sentence:** one number that says how similar two images are: 1 = same pattern, 0 = unrelated, −1 = opposite.

## The idea

- Flatten both images into long lists of numbers (vectors).
- NCC is the **cosine of the angle** between the two vectors.
  - Same direction (angle 0°) → NCC = 1 → images match
  - At right angles (90°) → NCC = 0 → unrelated
- Because it's "normalised", brightness scaling doesn't matter: a darker copy still gives NCC = 1.

## The formula

```
NCC = Σ(a·b) / √( Σ(a·a) · Σ(b·b) )
angle in degrees = arccos(NCC)
```

Two versions appear:
- **Without mean subtraction**: the course's definition (week 4 and week 10 slides): NCC = cos θ of the raw vectors. Used in 2025-1 and 2025-2
- **With mean subtraction**: Elastix manual equation 2.6 (2024-1 refers to it). Subtract each image's mean first

Use the formula **printed or referred to in the question**. The template prints both.

## How the exam asks it

- "What is the NCC between the two images?"
- "Express the NCC as an angle in degrees"
- "…only inside the mask / overlap region"
- "…using every second pixel" → `a.ravel()[::2]`

## How to solve it

Template: **10. NCC**. It prints both versions (with and without mean subtraction), as value and angle.

```python
ncc(a, b)                                    # with mean subtraction
ncc(a, b, subtract_mean=False)               # raw formula
ncc(a, b, mask=overlap, degrees=True)        # only in mask, as an angle
```

## Worked example (2025-2, 3D volumes)

> "Overlap = voxels non-zero in both volumes. NCC (formula shown, no mean subtraction) in degrees?"

```python
overlap = (A != 0) & (B != 0)
ncc(A, B, mask=overlap, subtract_mean=False, degrees=True)   # 33.6° → "between 21 and 40" ✓
```

With mean subtraction it would be 74°, a different option. That's why you check the formula.

## From the course

- Slides: [week 4](../../Lecture-Slides/week04-filtering-morphology.pdf#page=65) p65–69 (NCC for template matching = cos θ), [week 10](../../Lecture-Slides/week10-advanced-registration.pdf#page=38) p38 (NCC as a registration measure)
- Elastix manual chapter 2 (week 10 reading) for equation 2.6
- Exercise: none in the repo

## Traps

- Convert to float first
- Same pixels for both images (same mask, same `[::2]`)
- 2025-1 normalises each image (mean 0, std 1, then +50) **before** computing. Follow those steps first

Practice: [exam-index](../exam-index.md), row "NCC".
