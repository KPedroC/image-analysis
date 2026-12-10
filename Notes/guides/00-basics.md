# 00 · Basics: what an image is

**What is this?**
A picture on a computer is a grid of tiny squares (pixels). Each square holds a number: how bright it is.
Image analysis = doing math with those numbers. For example: "count all squares brighter than 100".

## The idea

- A gray image is a grid. Each cell is a **pixel**. Each pixel has one number: how bright it is.
- Small number = dark, big number = bright.
- A colour image has **three** grids on top of each other: Red, Green, Blue (RGB). Each pixel has 3 numbers.
- Everything in the exam is: load the grid → change the numbers → count or measure something.

A gray image is one grid of numbers:

```
gray image (5 × 5)          what you see
 10  10  10  10  10         dark  dark  dark  dark  dark
 10 200 200 200  10         dark  BRIGHT BRIGHT BRIGHT dark
 10 200 255 200  10   →     dark  BRIGHT WHITE BRIGHT dark
 10 200 200 200  10         ...
 10  10  10  10  10
```

A colour image = 3 grids stacked. Each grid is called a **channel**. Every pixel has 3 numbers (0–255): how much red, green and blue light it has.
Example: a 1 × 3 image with a red, a yellow and a blue pixel:

```
            col 0   col 1   col 2
rgb[...,0]   200     230     20      ← red grid:   how much red each pixel has
rgb[...,1]    30     220     40      ← green grid: how much green each pixel has
rgb[...,2]    20      20    150      ← blue grid:  how much blue each pixel has
             red    yellow   blue    ← what you see (red + green light = yellow)

rgb[0, 1] = [230, 220, 20]   → all 3 numbers of the yellow pixel
```

- `rgb[..., 0]` **reads** the red number of every pixel. It changes nothing; you get a gray image of "how red" each pixel is.
  - `...` = all rows and all columns (same as `rgb[:, :, 0]`)
  - the last number picks **which** of the 3 numbers: 0 = red, 1 = green, 2 = blue. It is not a value: each pixel keeps its own amount (here 200, 230, 20)
- `rgb[0, 1]`: row 0, column 1 → you get all 3 numbers of that one pixel.
- Then e.g. `rgb[..., 0] > 100` asks: "which pixels have a lot of red?"

### Picking parts of an image (slicing)

The brackets are always `[rows, cols, channel]`. `:` = everything along that axis, `a:b` = from a up to (not including) b.

```python
rgb[:, :, 0]          # all rows, all cols, red        (= rgb[..., 0])
rgb[5, :, :]          # row 5 only: one line of pixels, all 3 colours
rgb[:, 7]             # column 7 only (channel left out = all 3)
rgb[10:50, 20:80]     # crop: rows 10–49, cols 20–79
rgb[10:50, 20:80, 1]  # same crop, green only
rgb[::2, ::2]         # every 2nd row and col → half-size image
rgb[..., ::-1]        # channels reversed: RGB ↔ BGR (OpenCV webcam scripts load BGR)
gray[mask]            # only the pixels where mask is True (CT, classifiers)
```

- Trap: `10:50` stops **before** 50 → rows 10–49 = 40 rows.

## Words you need

| Word | Meaning |
|---|---|
| pixel | one cell in the grid |
| shape | size of the grid: `(rows, cols)` for gray, `(rows, cols, 3)` for colour |
| dtype | the number type stored in the grid (`uint8`, `float`, …). `img.dtype` shows it |
| uint8 | whole numbers 0–255, no negatives (how photos are saved) |
| float | numbers with decimals, usually 0.0–1.0 after `rgb2gray` (the colour → gray conversion) |
| gray scale | one number per pixel (no colour) |
| RGB | three numbers per pixel: red, green, blue |
| channel | one of the stacked grids of a colour image (R, G or B) |
| HSV | another way to write colour: Hue (which colour), Saturation (how strong), Value (how bright) |
| binary image / mask | an image with only two values: True/False (1/0). White = foreground, black = background. Same shape as the image it belongs to |
| foreground / background | foreground = the pixels you care about (True). Background = the rest (False) |
| `img[mask]` | picks only the pixels where the mask is True → a flat list of their values. `img[mask].mean()` = average value inside the mask |
| threshold | a cut-off number: above it → foreground, below → background |
| histogram | a bar chart: for each pixel value, how many pixels have it |
| DICOM (`.dcm`) | medical scan file. Pixel values are Hounsfield units, a density scale (see 02) |

## Rows and columns vs x and y (important!)

```
              x →
              col 0   col 1   col 2   col 3   col 4
  y   row 0     0       0       0       0       0
  ↓   row 1     0       0       0      99       0      ← the 99
      row 2     0       0       0       0       0
      row 3     0       0       0       0       0

  In code:       img[1, 3] = 99         img[row, col]
  As a point:    (x=3, y=1)             (x, y) = (col, row)  → swapped!
  img.shape:     (4, 5)                 (rows, cols) = (height, width)
```

- Row 0 is at the **top**. y grows **downwards** (unlike school graphs).
- `img[row, col]`: row first. Points `(x, y)`: column first.
- So the point (x=10, y=20) is `img[20, 10]`. Swapping these is the most common mistake.

## The 5 lines you'll use all the time
What a threshold does to the grid (`#` = True/white, `.` = False/black):

```
gray (0–1)                gray > 0.5              binary.sum()
0.1  0.2  0.9  0.8        .  .  #  #
0.1  0.7  0.6  0.2   →    .  #  #  .         →    4 white pixels
0.0  0.1  0.3  0.1        .  .  .  .
```


The first cell of `exam_template.ipynb` imports the libraries (skimage, numpy, scipy, sklearn, pydicom, SimpleITK) and the course's own functions:

```python
rgb = io.imread("photo.png")     # the file as stored: colour → (rows, cols, 3), gray → (rows, cols), 0–255
print(rgb.shape, rgb.dtype, rgb.min(), rgb.max())   # look before you compute
gray = color.rgb2gray(rgb[..., :3])   # colour photo → gray, float 0–1 ([..., :3] drops a 4th transparency channel)
binary = gray > 0.5              # threshold → True/False image
binary.sum()                     # how many True (foreground) pixels (True counts as 1)
```

TRAP: some gray images are saved as 3 equal channels (shape `(rows, cols, 3)`, e.g. 2024-1 `Zebra.png`).
Check `(rgb[..., 0] == rgb[..., 1]).all()`: if True and the question works in 0–255, take `rgb[..., 0]` instead of `rgb2gray`.

### Plain code, plus the course's functions

**Rule:** write plain library/numpy code. The only ready-made functions are the ones the course itself hands out
(its `imports_and_functions` pages), collected in `course_functions.py`; nothing there is our own.

| Step | Real call (use this) |
|---|---|
| load a photo | `io.imread(p)` (add `[..., :3]` if it has a 4th transparency channel) |
| load a CT slice | `pydicom.dcmread(p).pixel_array.astype(float)` (Hounsfield units) |
| load an ROI / mask file | `io.imread(p) > 0` (label images with several values: `io.imread(p) == 90`) |
| linear stretch | `rescale_intensity(img.astype(float), out_range=(a, b))` |
| Otsu | `threshold_otsu(img)` |
| threshold between two values | `(img > a) & (img < b)` |
| morphology | `erosion`, `dilation`, `opening`, `closing` with `footprint=disk(r)` |
| DICE | `2 * (a & b).sum() / (a.sum() + b.sum())` |
| BLOBs | `lab = measure.label(b)`, `props = measure.regionprops(lab)`, filter with a list, `np.isin(lab, keep)` (see 03) |

| Course function (`course_functions.py`) | From | What it does |
|---|---|---|
| `LDA(X, y)` | lecture 6b | trains LDA → weights `W` (one row per class, column 0 = constant), see 09 |
| `imshow_orthogonal_view(vol)` | lecture 9 | axial / coronal / sagittal slices of a 3D volume, see 13 |
| `show_comparison(a, b, title)` / `plot_comparison` | lecture 5, 7 / 4b | two images side by side |
| `overlay_slices`, `composite2affine` | lecture 9 | 3D overlay, combine SimpleITK transforms |
| `read_landmark_file`, `align_and_crop_one_cat_to_destination_cat`, `create_u_byte_image_from_vector` | lecture 8 | cats: landmarks, alignment, vector → image |

## Check first, every time

Print `img.shape, img.dtype, img.min(), img.max()` and look at **max**:
- max ≤ 1 → float image (0–1). Thresholds in the question look like 0.6.
- max up to 255 → uint8 image. Thresholds look like 100 or 200.
- If the question's threshold doesn't fit the range you see, you loaded it wrong.

## From the course

- Slides: [week 1 intro](../../Lecture-Slides/week01a-intro.pdf): images and pixels, 16-bit images and Hounsfield units (p80)
- Exercise: `Exercises/lecture01/lect-1.ipynb`: sections 1–8 (loading, colour maps, histograms, pixel coordinates, colour channels)

## Traps

- `rgb2gray` turns 0–255 into 0–1. If the question says "the image is gray, don't convert", use the raw values (gray saved as 3 channels: take `[..., 0]`)
- uint8 has no negatives, so subtracting wraps around: 10 − 20 = 246, not −10. Convert first: `img.astype(float)`
- "Above" means `>`, "below" means `<`. Read which side is foreground
