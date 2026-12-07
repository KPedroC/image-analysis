# 12 · 2D transforms: rotate, move, scale

**Practise:** [`Theme-Solutions/12-2d-transforms.ipynb`](../../Theme-Solutions/12-2d-transforms.ipynb): past 2021–2023 questions of this type, data already loaded.

**What is this?**
Move, turn or resize a whole picture, or just some points in it.
Each move can be written as a small table of numbers (a matrix). Doing two moves after each other = multiplying their tables.

## The idea

- A transform says where each point goes: shift it (**translate**), turn it around a centre (**rotate**), make it bigger or smaller (**scale**).
- Each one can be written as a 3×3 matrix. Combining transforms = multiplying the matrices.
  - Why 3×3 for 2D points? A shift can't be written as a 2×2 matrix. Adding a third number 1 to the point fixes that (**homogeneous coordinates**, see below).
- **Order matters:** "first translate, then rotate" is `M = R @ T`.
  - Why: `M @ p = R @ (T @ p)`, so T touches the point first. The rightmost matrix acts first.

```
translate (tx, ty)      rotate by angle a           scale s
[1 0 tx]                [cos a  −sin a  0]           [s 0 0]
[0 1 ty]                [sin a   cos a  0]           [0 s 0]
[0 0  1]                [  0       0    1]           [0 0 1]

tx, ty = shift in x and y     a = angle (positive = counter-clockwise with y up)     s = size factor (2 = twice as big)
```

To apply a matrix to a point (x, y), write it as (x, y, 1) and multiply. The first two numbers of the result are the new (x, y).
- Example: translate (1, 0) by (tx, ty) = (1, 0) → (1·1 + 0·0 + 1·1, 0 + 1·0 + 0·1, 1) = (2, 0, 1) → point (2, 0).

## Example by hand

Rotate the point (1, 0) by 90° around the origin (0, 0). cos 90° = 0, sin 90° = 1.
- New x = cos a · x − sin a · y = 0·1 − 1·0 = 0
- New y = sin a · x + cos a · y = 1·1 + 0·0 = 1
- → **(0, 1)**. The point moved a quarter turn.

The same numbers look different depending on which way y points:

```
math axes (y up)                  image axes (y down)
 y                                 ┌──●────────── x
 │                                 │ (1,0)
 ●(0,1)                            │    ↘ the same +90° now LOOKS clockwise
 │  ↖ 90° counter-clockwise        ●(0,1)
 └──●─────── x                     │
   (1,0)                           y
```

Order matters ("translate, then rotate" vs "rotate, then translate"):

```
point (1, 0):  translate +1 in x → (2, 0) → rotate 90° → (0, 2)
point (1, 0):  rotate 90° → (0, 1) → translate +1 in x → (1, 1)     different!
```

## Words you need

| Word | Meaning |
|---|---|
| matrix | a table of numbers; multiplying a point by it moves the point |
| homogeneous coordinates | write (x, y) as (x, y, 1). The extra 1 lets one 3×3 matrix do shift + rotate + scale together |
| translate / rotate / scale | shift / turn / resize |
| rigid (Euclidean) | only rotate + translate: shape and size stay the same |
| similarity | rigid + scale (same shape, other size) |
| affine | also shear/stretch: straight lines stay straight, but squares can become slanted |
| rotation centre | the point that stays still while rotating. Rotating around (cx, cy) = translate by (−cx, −cy), rotate, translate back |
| forward transform | moves points from the original to the new image |
| backward / inverse | for each new pixel, where it came from in the original (used to build images, so no pixel is left empty) |
| interpolation | guessing a value at a position between pixels (moved points rarely land exactly on a pixel) |
| bilinear interpolation | that guess = weighted average of the 4 nearest pixels; the closer a pixel, the bigger its weight |
| resampling | building the new image by looking up (interpolating) a value for every new pixel |

## How the exam asks it

- "Rotate the image 16° around (20, 20). Pixel value at (200, 200)?"
- "Translation then rotation: value of matrix element (0, 0)?" (element (0, 0) = top-left number of the 3×3 matrix)
- "Where do these points end up?"
- "Sample the values with bilinear interpolation: what is their mean?"

## How to solve it

Template: **9. 2D transforms**.

```python
from skimage.transform import rotate
out = img_as_ubyte(rotate(img, 16, center=(20, 20)))   # center = (x, y)
out[200, 200]

M = R2(-10) @ T2(5, 5)              # translate first, then rotate by −10° (clockwise with y up)
apply_h(M, points_xy)               # move points
sample_bilinear(img, apply_h(np.linalg.inv(M), pts))   # values via the inverse
```

- `R2(deg)`, `T2(tx, ty)` build the matrices above. `apply_h` adds the 1, multiplies, and drops it again.
- Last line: for each new position, the inverse matrix says where it came from in the original; bilinear reads the value there.

## From the course

- Slides: [week 9](../../Lecture-Slides/week09-geometric-transforms-registration.pdf#page=15) (transform types p7–15, bilinear interpolation p41–45), [week 10](../../Lecture-Slides/week10-advanced-registration.pdf#page=25) p25–32 (homogeneous coordinates and matrices)
- Exercise: `Exercises/lecture07/lect-7.ipynb`: sections 1–5 (rotation, Euclidean, inverse, similarity, swirl)

## Traps

- "Clockwise" depends on the axis direction: images have y pointing **down**. If no option matches, flip the angle's sign
- skimage `rotate` takes `center=(x, y)`, not (row, col)
- Pixel lookup is `img[row, col]` = `img[y, x]`; points are `(x, y)`. Don't swap them
- Convert to bytes (`img_as_ubyte`, values 0–255) when they ask for a byte value
- I haven't checked these recipes against an exam answer yet. Verify on 2025-1 if you have its data

Practice: [exam-index](../exam-index.md), row "2D transforms / rotation".
