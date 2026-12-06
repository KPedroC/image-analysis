# 10 · Landmark registration

**In one sentence:** you have matching points on two images, and you find the move (shift, rotate, scale) that puts one set of points on top of the other.

## The idea

- An expert clicks the same spots on two images (tip of the nose, corner of the shoe): **landmarks**.
- Source points = the ones you move. Destination points = where they should end up.
- **F** (alignment error) = sum of squared distances between matching points. Smaller = better aligned.
- You find a transform, apply it to the source points and/or the source image, and F drops.

## Transform types (from simple to flexible)

| Type | Can do |
|---|---|
| translation | shift only |
| Euclidean (rigid) | shift + rotate |
| similarity | shift + rotate + scale (bigger/smaller) |
| affine | also shear/stretch |

## Words you need

| Word | Meaning |
|---|---|
| landmark | a matching point, written (x, y) |
| F / SSD | Σ (distance between matching points)² |
| optimal translation | the best shift: mean of destination − mean of source |
| warp | apply the transform to an image |

## How the exam asks it

- "What is F before / after the registration?"
- "What is the optimal translation?"
- "What is the scale / rotation of the found transform?"
- "What is the pixel value at (row, col) in the warped image?"
- Landmarks hidden in a label image: "landmark #1 is the region with value 1" → `landmarks_from_label_image`

## How to solve it

Template: **8. Landmark registration**.

```python
landmark_ssd(src, dst)                        # F before
optimal_translation(src, dst)                 # best shift only
tform = fit_transform(src, dst, "similarity") # prints F after, scale, rotation, translation
warped = warp_ubyte(img, tform)               # uses tform.inverse, like the exam
warped[row, col]
```

## Worked example (2022-2 rocket)

> "Source (220, 55), (105, 675), (315, 675). Destination (100, 165), (200, 605), (379, 525). F before? Euclidean transform: F after?"

F before by hand: (220−100)² + (55−165)² + (105−200)² + (675−605)² + (315−379)² + (675−525)²
= 14400 + 12100 + 9025 + 4900 + 4096 + 22500 = **67 021** ✓

```python
tform = fit_transform(src, dst, "euclidean")   # F after = 21 120 ✓
```

## From the course

- Slides: [week 9](../../Lecture-Slides/week09-geometric-transforms-registration.pdf#page=56) p56–88: landmarks, objective function F (p66–69), quiz computing F (p73)
- Exercise: `exercise/lecture07/lect-7.ipynb`: section 6 (landmark-based registration: F before/after, `SimilarityTransform`, warp)

## Traps

- Points are (x, y) = (col, row). Pixel lookups are `img[row, col]`
- The exam says to warp with `tform.inverse`: `warp_ubyte` does that
- `tform.rotation` is in radians. `fit_transform` prints degrees
- Source → destination direction matters: swap them and you get the inverse transform

Practice: [exam-index](../exam-index.md), row "Landmarks".
