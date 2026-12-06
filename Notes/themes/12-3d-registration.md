# 12 · 3D registration (SimpleITK)

**In one sentence:** the same idea as 2D (move one image onto another), but with 3D brain/organ volumes, using the SimpleITK library.

## The idea

- A 3D scan is a stack of 2D slices: a block of voxels (3D pixels).
- You can't show 3D on paper, so you show three cuts through the middle (**ortho view**):
  - axial = from above, coronal = from the front, sagittal = from the side
- Rotations in 3D are around three axes. The course (week 10 slide 32, exercise 9) names them:
  - **pitch** = around x, **roll** = around y, **yaw** = around z
  - counter-clockwise = positive (right-hand rule)
  - Slides 19–20 show other naming for planes/heads. The exam follows slide 32 and exercise 9
- Registration = find the rotation/translation that lines up two volumes.

## Words you need

| Word | Meaning |
|---|---|
| voxel | a 3D pixel |
| `.nii` / `.nii.gz` | 3D medical volume file |
| ortho view | the three middle slices: axial, coronal, sagittal |
| rigid / Euler3D | rotate + translate in 3D (6 numbers) |
| affine | rigid + scale + shear (12 numbers) |
| resample | build the moved volume |
| MSE | mean squared error: average of (a − b)² |

## How the exam asks it

- 🖼 "Which ortho view shows the transformed volume?"
- "What is the affine matrix after roll 30°, translate 10, yaw 10°?"
- "Estimated rigid parameters (Tx, Ty, Tz, Rx, Ry, Rz)?"
- "MSE / NCC between the volumes inside a mask?"

## How to solve it

Template: **14. 3D registration**, plus the full exercise in `exercise/lecture09`.

```python
import SimpleITK as sitk
vol = sitk.ReadImage("brain.nii.gz")
imshow_orthogonal_view(vol)
R = rotation_matrix(pitch=-30, roll=0, yaw=10)       # 4×4, lecture09 convention
arr = sitk.GetArrayFromImage(vol)                    # to numpy for masks / MSE / NCC
mask = morph(arr > otsu(arr), ("close", 5), ("erode", 3))   # 3D → uses ball()
np.mean((a[mask] - b[mask]) ** 2)                    # MSE in mask
```

## From the course

- Slides: [week 10](../../Lecture-Slides/week10-advanced-registration.pdf#page=16) p16–32 (3D rotations, homogeneous matrices), p37–38 (MSD and NCC)
- Exercise: `exercise/lecture09/lect-9.ipynb`: all sections (ortho view, affine transform, registration, combining matrices)

## Traps

- `transform.SetTranslation([...])` needs a list, not a numpy array
- Rotation centre: "middle of the image" vs the default (origin). Read which one
- `GetArrayFromImage` gives (z, y, x) order
- Combining rotations: the order of multiplication matters, like in 2D

Practice: [exam-index](../exam-index.md), row "3D SimpleITK".
