# 13 · 3D registration (SimpleITK)

**Practise:** every past question of this type, by exam: [exam-index → 13](../exam-index.md#13-3d-registration). Each links to the exam's `my-solution.ipynb`.

**What is this?**
The same as moving 2D pictures, but now with 3D scans (a stack of slices, like a loaf of bread).
You turn and shift one scan until it lines up with another. You check the result by looking at three cuts through the middle.
SimpleITK (`sitk`) is the Python library the course uses to read, move and compare 3D scans.

## The idea

- A 3D scan (e.g. an MRI of a head) is a stack of 2D slices: a block of **voxels** (3D pixels, small cubes with one gray value each).
- You can't show 3D on paper, so you show three cuts through the middle (**ortho view**):
  - axial = seen from above, coronal = seen from the front, sagittal = seen from the side
- Rotations in 3D are around three axes. The course (week 10 slide 32, exercise 9) names them:
  - **pitch** = around x, **roll** = around y, **yaw** = around z
  - positive angle = counter-clockwise when the axis points at you (**right-hand rule**: thumb along the axis, fingers curl in the positive direction)
  - Slides 19–20 use other names for planes/heads. The exam follows slide 32 and exercise 9
- **Registration** = find the rotation/translation that lines up two volumes (a volume = one 3D scan).
  - "Lined up" is measured with a number like MSE or NCC (see Words you need). The computer tries small changes until that number is best.
- All moves are 4×4 matrices: the 3D version of the 3×3 matrices in 12 · 2D transforms. A point (x, y, z) is written (x, y, z, 1) (**homogeneous coordinates**), so one matrix can rotate and shift at once.
```
            z (up)
            │
            │  yaw: turn around z (shake head "no")
            │
            └──────── y      roll: around y
           ╱
          ╱  pitch: around x (nod "yes")
         x

ortho view = 3 cuts through the middle of the block:
 ┌───────┐   ┌───────┐   ┌───────┐
 │ axial │   │coronal│   │sagitt.│
 │ (top) │   │(front)│   │(side) │
 └───────┘   └───────┘   └───────┘
```


## Words you need

| Word | Meaning |
|---|---|
| voxel | a 3D pixel |
| volume | one 3D scan (a 3D array of voxels) |
| `.nii` / `.nii.gz` | 3D medical volume file (`.gz` = compressed) |
| ortho view | the three middle slices: axial, coronal, sagittal |
| pitch / roll / yaw | rotation around x / y / z |
| rigid / Euler3D | rotate + translate in 3D (6 numbers: 3 angles Rx, Ry, Rz + 3 shifts Tx, Ty, Tz). Shape and size stay the same |
| affine | rigid + scale + shear (12 numbers: the top 3 rows of the 4×4 matrix) |
| resample | build the moved volume: for each new voxel, look up (interpolate) its value in the old volume |
| mask | a True/False array that marks which voxels to use (e.g. only the brain) |
| MSE (MSD on the slides) | mean squared error/difference: average of (a − b)² over matching voxels. 0 = identical, smaller = better |
| NCC | normalised cross correlation: how similar two images are, from −1 to 1. 1 = perfect match (see 10 · NCC) |

## How the exam asks it

- 🖼 "Which ortho view shows the transformed volume?"
- "What is the affine matrix after roll 30°, translate 10, yaw 10°?" (multiply the matrices in the given order)
- "Estimated rigid parameters (Tx, Ty, Tz, Rx, Ry, Rz)?"
- "MSE / NCC between the volumes inside a mask?"

## How to solve it

Template: **14. 3D registration**, plus the full exercise in `Exercises/lecture09`.

```python
import SimpleITK as sitk
vol = sitk.ReadImage("brain.nii.gz")
imshow_orthogonal_view(vol)
R = rotation_matrix(pitch=-30, roll=0, yaw=10)       # example angles: use the ones in the question. Defined in template cell 14
arr = sitk.GetArrayFromImage(vol)                    # to numpy for masks / MSE / NCC
mask = closing(arr > threshold_otsu(arr), footprint=ball(5))   # 3D → ball instead of disk
mask = erosion(mask, footprint=ball(3))
np.mean((a[mask] - b[mask]) ** 2)                    # MSE in mask
```

- `imshow_orthogonal_view` is the course's function (`course_functions.py`, lecture 9).
- `rotation_matrix` = Rx @ Ry @ Rz (pitch, roll, yaw), same as exercise 9 and the course scripts. Not a course function: copy its 6 lines from template cell 14.
- Mask line: Otsu threshold (automatic brightness cut, see 01) → closing fills small holes, erosion shrinks the edge a bit. In 3D the shape used is a ball (sphere) instead of a disk.
- Last line: `a`, `b` = the two volumes as numpy arrays; only voxels inside the mask count.

## From the course

- Slides: [week 10](../../Lecture-Slides/week10-advanced-registration.pdf#page=16) p16–32 (3D rotations, homogeneous matrices), p37–38 (MSD and NCC)
- Exercise: `Exercises/lecture09/lect-9.ipynb`: all sections (ortho view, affine transform, registration, combining matrices)

## Traps

- `transform.SetTranslation([...])` needs a list, not a numpy array
- Rotation centre: "middle of the image" vs the default (origin = corner/point (0, 0, 0)). Read which one
- `GetArrayFromImage` gives (z, y, x) order: `arr[slice, row, col]`. SimpleITK itself uses (x, y, z)
- Combining rotations: the order of multiplication matters, like in 2D (the rightmost matrix acts first)

Practice: [exam-index](../exam-index.md), row "3D SimpleITK".
