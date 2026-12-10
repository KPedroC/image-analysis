# 12 · 2D transforms: rotate, move, scale

**Practise:** every past question of this type, by exam: [exam-index → 12](../exam-index.md#12-2d-transforms). Each links to the exam's `my-solution.ipynb`.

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

Template: **12 2D transforms**.

```python
from skimage.transform import rotate
out = img_as_ubyte(rotate(img, 16, center=(20, 20)))   # center = (x, y)
out[200, 200]

a = np.radians(-10)                 # rotate −10° (clockwise with y up)
rotation = np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])
translation = np.array([[1, 0, 5], [0, 1, 5], [0, 0, 1]])   # move (5, 5)
M = rotation @ translation          # translate first, then rotate (rightmost acts first)
pts_h = np.c_[pts, np.ones(len(pts))]          # (x, y) → (x, y, 1)
moved = (M @ pts_h.T).T[:, :2]                 # move points, drop the 1 again
came_from = (np.linalg.inv(M) @ pts_h.T).T[:, :2]   # backward: where each new point came from
ndimage.map_coordinates(img.astype(float), [came_from[:, 1], came_from[:, 0]], order=1)   # bilinear values; rows (y) first!
```

- Same matrices with skimage: `AffineTransform(matrix=M)(pts)` moves points, `.inverse(pts)` goes back.
- Last line: for each new position, the inverse matrix says where it came from in the original; bilinear reads the value there.

### What fills the corners after `rotate`

Exercise: `lecture07` section 1. After a rotation, the corners of the output have no source pixel. `rotate` fills them:

| Option | Default | Effect |
|---|---|---|
| `mode=` | `"constant"` | `"constant"`: fill with `cval` · `"reflect"` / `"wrap"`: fill with a copy of the image |
| `cval=` | `0` | fill value for `mode="constant"`: 0 = black corners, so they count as **background** |
| `resize=` | `False` | `True` makes the output bigger so nothing is cut off. Changes the shape, so every count and % changes too |
| `center=` | image centre | `(x, y)` = (col, row) |

```python
rotated = rotate(img, 45)                                     # black corners, same size as img
rotated_reflect = rotate(img, 45, mode="reflect")              # corners filled with a mirrored image
rotated_full = rotate(img, 45, resize=True)                    # bigger output, whole image kept
```

"% foreground after rotation" (2023-1 *Concert lights* p36): the black corners are background pixels in the denominator.
Use the options the question names, and the defaults when it names none.

## From the course

- Slides: [week 9](../../Lecture-Slides/week09-geometric-transforms-registration.pdf#page=15) (transform types p7–15, bilinear interpolation p41–45), [week 10](../../Lecture-Slides/week10-advanced-registration.pdf#page=25) p25–32 (homogeneous coordinates and matrices)
- Exercise: `Exercises/lecture07/lect-7.ipynb`: sections 1–5 (rotation, Euclidean, inverse, similarity, swirl)

## Traps

- "Clockwise" depends on the axis direction: images have y pointing **down**. If no option matches, flip the angle's sign
- skimage `rotate` takes `center=(x, y)`, not (row, col)
- `rotate` fills the corners with black (`mode="constant"`, `cval=0`) and keeps the size (`resize=False`). Counts and % depend on both
- Pixel lookup is `img[row, col]` = `img[y, x]`; points are `(x, y)`. Don't swap them
- Convert to bytes (`img_as_ubyte`, values 0–255) when they ask for a byte value
- I haven't checked these recipes against an exam answer yet. Verify on 2025-1 if you have its data

Practice: [exam-index](../exam-index.md), row "2D transforms / rotation".
