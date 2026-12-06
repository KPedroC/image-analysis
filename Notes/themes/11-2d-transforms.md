# 11 · 2D transforms: rotate, move, scale

**In one sentence:** move every pixel of an image with a formula, usually written as a 3×3 matrix.

## The idea

- A transform says where each point goes: shift it, rotate it around a centre, make it bigger.
- Each one can be written as a 3×3 matrix. Combining transforms = multiplying the matrices.
- **Order matters:** "first translate, then rotate" is `M = R @ T` (the rightmost matrix acts first).

```
translate (tx, ty)      rotate by angle a           scale s
[1 0 tx]                [cos a  −sin a  0]           [s 0 0]
[0 1 ty]                [sin a   cos a  0]           [0 s 0]
[0 0  1]                [  0       0    1]           [0 0 1]
```

To apply a matrix to a point (x, y), write it as (x, y, 1) and multiply.

## Example by hand

Rotate the point (1, 0) by 90°: cos 90° = 0, sin 90° = 1
→ (0·1 − 1·0, 1·1 + 0·0) = **(0, 1)**. The point moved a quarter turn.

## Words you need

| Word | Meaning |
|---|---|
| rotation centre | the point that stays still while rotating |
| forward transform | moves points from the original to the new image |
| backward / inverse | for each new pixel, where it came from in the original (used to build images) |
| bilinear interpolation | a value between pixels = weighted average of the 4 nearest pixels |

## How the exam asks it

- "Rotate the image 16° around (20, 20). Pixel value at (200, 200)?"
- "Translation then rotation: value of matrix element (0, 0)?"
- "Where do these points end up?"
- "Sample the values with bilinear interpolation: what is their mean?"

## How to solve it

Template: **9. 2D transforms**.

```python
from skimage.transform import rotate
out = img_as_ubyte(rotate(img, 16, center=(20, 20)))   # center = (x, y)
out[200, 200]

M = R2(-10) @ T2(5, 5)              # translate first, then rotate 10° clockwise
apply_h(M, points_xy)               # move points
sample_bilinear(img, apply_h(np.linalg.inv(M), pts))   # values via the inverse
```

## From the course

- Slides: [week 9](../../Lecture-Slides/week09-geometric-transforms-registration.pdf#page=15) (transform types p7–15, bilinear interpolation p41–45), [week 10](../../Lecture-Slides/week10-advanced-registration.pdf#page=25) p25–32 (homogeneous coordinates and matrices)
- Exercise: `exercise/lecture07/lect-7.ipynb`: sections 1–5 (rotation, Euclidean, inverse, similarity, swirl)

## Traps

- "Clockwise" depends on the axis direction: images have y pointing **down**. If no option matches, flip the angle's sign
- skimage `rotate` takes `center=(x, y)`, not (row, col)
- Convert to bytes (`img_as_ubyte`) when they ask for a byte value
- I haven't checked these recipes against an exam answer yet. Verify on 2025-1 if you have its data

Practice: [exam-index](../exam-index.md), row "2D transforms / rotation".
