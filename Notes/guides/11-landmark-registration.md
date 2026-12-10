# 11 · Landmark registration

**Practise:** every past question of this type, by exam: [exam-index → 11](../exam-index.md#11-landmark-registration). Each links to the exam's `my-solution.ipynb`.

**What is this?**
Someone marked the same spots on two pictures (like the tip of a nose). You want to move one picture so its spots land on the other's.
You measure how far apart the spots are before and after moving. That measure is F, and smaller is better.

## The idea

- An expert clicks the same spots on two images (tip of the nose, corner of the shoe): **landmarks**. Each is a point (x, y) = (col, row).
- Source points = the ones you move. Destination points = where they should end up. Landmark 1 in the source matches landmark 1 in the destination, and so on.
- **F** (alignment error, also called SSD = sum of squared differences) = sum of squared distances between matching points. Smaller = better aligned, 0 = perfect.
- A **transform** = a rule that moves every point (shift, rotate, scale, …). You find the best one, apply it to the source points and/or the source image, and F drops.
- **Registration** = this whole process of aligning one image to another.
```
before                                 after the transform
  ○ source      ● destination            ○● 
     ○                ●                   ○●
          ○                  ●             ○●
F = big (long gaps)                    F = small (gaps almost 0)

F = D1² + D2² + D3²    (Di = distance between matching pair i, ○ and ●)
```

One distance by hand: ○ = (220, 55), ● = (100, 165)
→ D² = (x difference)² + (y difference)² (Pythagoras, no square root needed)
→ D² = (220 − 100)² + (55 − 165)² = 120² + 110² = 14400 + 12100 = 26500


## Transform types (from simple to flexible)

| Type | Can do |
|---|---|
| translation | shift only |
| Euclidean (rigid) | shift + rotate |
| similarity | shift + rotate + scale (bigger/smaller) |
| affine | also shear/stretch (a square can become a slanted parallelogram) |

Each row can do everything the rows above it can. More freedom → F after is the same or smaller.

## Words you need

| Word | Meaning |
|---|---|
| landmark | a matching point, written (x, y) |
| F / SSD | Σ (distance between matching points)², Σ = add up over all pairs |
| centroid | the average point of a set: (mean of all x, mean of all y) |
| optimal translation | the best shift: centroid of destination − centroid of source |
| similarity transform | shift + rotate + scale (shape is kept, size may change) |
| scale | the size factor: 2 = twice as big, 0.5 = half |
| warp | apply the transform to an image (move all its pixels) |

## How the exam asks it

- "What is F before / after the registration?"
- "What is the optimal translation?"
- "What is the scale / rotation of the found transform?"
- "What is the pixel value at (row, col) in the warped image?"
- Landmarks hidden in a label image: "landmark #1 is the region with value 1" → `[(p.centroid[1], p.centroid[0]) for p in measure.regionprops(label_img)]` (centroid is (row, col): swap to (x, y))

## How to solve it

Template: **11 Landmark registration**.

```python
np.sum((src - dst) ** 2)                      # F before
dst.mean(axis=0) - src.mean(axis=0)           # optimal translation: best shift only
tform = SimilarityTransform.from_estimate(src, dst)   # EuclideanTransform: no scale
np.sum((tform(src) - dst) ** 2)               # F after
tform.scale, np.degrees(tform.rotation), tform.translation
warped = img_as_ubyte(warp(img, tform.inverse))   # note the inverse, like the exam
warped[row, col]
```

## Worked example (2022-2 rocket)

> "Source (220, 55), (105, 675), (315, 675). Destination (100, 165), (200, 605), (379, 525). F before? Euclidean transform: F after?"

F before by hand: (220−100)² + (55−165)² + (105−200)² + (675−605)² + (315−379)² + (675−525)²
= 14400 + 12100 + 9025 + 4900 + 4096 + 22500 = **67 021** ✓

```python
tform = EuclideanTransform.from_estimate(src, dst)
np.sum((tform(src) - dst) ** 2)                 # F after = 21 120 ✓
```

## From the course

- Slides: [week 9](../../Lecture-Slides/week09-geometric-transforms-registration.pdf#page=56) p56–88: landmarks, objective function F (p66–69), quiz computing F (p73)
- Exercise: `Exercises/lecture07/lect-7.ipynb`: section 6 (landmark-based registration: F before/after, `SimilarityTransform`, warp)

## Traps

- Points are (x, y) = (col, row). Pixel lookups are `img[row, col]`
- The exam says to warp with `tform.inverse`: `warp(img, tform.inverse)`. (Warping fills each output pixel by looking up where it came from, so it needs the backwards transform)
- `tform.rotation` is in radians (π radians = 180°). `np.degrees(tform.rotation)` gives degrees
- Source → destination direction matters: swap them and you get the inverse transform

Practice: [exam-index](../exam-index.md), row "Landmarks".
