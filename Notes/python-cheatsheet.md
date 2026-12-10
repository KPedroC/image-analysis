# Python cheat sheet for the exam

The Python and numpy patterns that show up in exam code but aren't obvious.
They're grouped by what you're trying to do, each with a tiny example. For image-analysis words, see the [glossary](glossary.md).

**Jump to:** [Images as arrays](#images-as-arrays) · [True/False masks](#truefalse-masks) · [Picking pixels](#picking-pixels) · [Lists of things](#lists-of-things-blobs-files-points) · [Biggest / smallest](#biggest--smallest) · [Numbers and types](#numbers-and-types) · [Small syntax things](#small-syntax-things) · [Course imports worth knowing](#course-imports-worth-knowing)

---

## Images as arrays

### `img[row, col]`: row first, then column

```python
img[10, 20]      # the pixel in row 10 (down), column 20 (across)
```

Points in the exam are often given as `(x, y)` = `(col, row)`, which is the **other way round**. The point (x=20, y=10) is `img[10, 20]`.

### `.shape`: size of the array

```python
gray.shape       # (480, 640)     → 480 rows, 640 columns
rgb.shape        # (480, 640, 3)  → plus 3 colour channels
data.shape       # (569, 30)      → 569 observations (rows), 30 features (columns)
n_observations, n_features = data.shape   # unpack both at once
```

### `[..., 0]`: one colour channel

`...` means "all the other dimensions". `rgb[..., 0]` is "every pixel, channel 0".

```python
R = rgb[..., 0]      # red   (same as rgb[:, :, 0])
G = rgb[..., 1]      # green
B = rgb[..., 2]      # blue
rgb[..., :3]         # channels 0, 1, 2 → drops a 4th transparency channel
```

### Slicing `a:b`: from a up to, but NOT including, b

```python
x = [10, 11, 12, 13, 14]
x[1:3]       # [11, 12]        → positions 1 and 2, not 3
x[:2]        # [10, 11]        → from the start
x[-1]        # 14              → the last one
img[0:50, 100:200]             # a crop: rows 0–49, columns 100–199
```

### `[:, 0]` / `[0, :]`: one column / one row of a table

`:` alone means "all of them". The part before the comma picks rows, the part after picks columns.

```python
data = np.array([[1, 2, 3],
                 [4, 5, 6]])
data[:, 0]       # [1, 4]     → all rows, column 0
data[0, :]       # [1, 2, 3]  → row 0, all columns (same as data[0])
data[:, 0:2]     # columns 0 and 1 → [[1, 2], [4, 5]]
```

Typical uses: `projected[:, 0]` = every sample's PC1 value; `points[:, 0]` = all x's.

### `.ravel()`: flatten an image to one long row

```python
img = np.array([[1, 2, 3],
                [4, 5, 6]])
img.ravel()                    # [1, 2, 3, 4, 5, 6] → row 0, then row 1, …
```

A 512 × 512 image becomes 262144 values. Image PCA needs this: one flattened image per row of the data matrix.
`.flatten()` does the same.

### `.reshape(...)`: same values, new shape

The values stay in the same order; only the rows/columns change. `-1` means "work this number out yourself".

```python
flat = np.array([1, 2, 3, 4, 5, 6])     # shape (6,)  → a plain list, no rows
flat.reshape(1, -1)                      # [[1, 2, 3, 4, 5, 6]]  shape (1, 6) → 1 row
flat.reshape(2, 3)                       # [[1, 2, 3], [4, 5, 6]] shape (2, 3)
row.reshape(image_shape)                 # flat row → back to 200 × 200 × 3
```

sklearn's `fit`/`transform` always want a table (rows = samples). One image → `.reshape(1, -1)` makes it a table with 1 row.

---

## True/False masks

### A comparison gives a True/False image

```python
binary = gray > 0.5          # same shape as gray, every pixel True or False
binary.dtype                 # bool
```

### `&` = and, `|` = or, `~` = not, and the brackets are required

```python
(gray > 0.2) & (gray < 0.8)      # between
(R > 100) | (B > 100)            # either one
~binary                          # flip: True ↔ False
```

Without brackets, `gray > 0.2 & gray < 0.8` is read in the wrong order and gives an error.
Use `&` / `|` / `~` on arrays. `and` / `or` / `not` work only on single True/False values.

### True counts as 1, False as 0

```python
binary.sum()     # number of True pixels = foreground pixel count
binary.mean()    # fraction that is True (0.1 = 10 % of the image)
```

### `> 0` on a mask file

```python
roi = io.imread("LiverROI.png") > 0    # file stores 0 / 255 → True / False
```

The PNG holds numbers. `> 0` turns them into True/False so that `ct[roi]` picks pixels (see below).

---

## Picking pixels

### `img[mask]`: only the pixels where the mask is True, as a flat list

```python
vals = ct[roi]       # 1D list of the HU values inside the ROI
vals.mean(), vals.std(), np.median(vals)
```

The result has lost its 2D shape. That's fine for statistics, but not for morphology or BLOBs (those need to know who is next to whom).

### `np.isin(lab, keep)`: "is this pixel's number in my list?"

```python
lab = [[1, 1, 0],          keep = [1]          np.isin(lab, keep) = [[T, T, F],
       [0, 2, 2]]                                                    [F, F, F]]
```

Use it to turn a list of BLOB labels back into a mask.

### `img[lab == p.label]`: the pixels of one BLOB in another image

```python
rgb[lab == 3].mean(axis=0)     # average R, G, B of BLOB number 3
```

---

## Lists of things (BLOBs, files, points)

### List comprehension: build a list in one line

```python
areas = [p.area for p in props]                    # "p.area, for every p in props"
keep  = [p.label for p in props if p.area > 100]   # same, but only if the test passes
```

It reads like a sentence: **[what you want] for [each item] in [the list] if [condition]**. The same as a loop:

```python
keep = []
for p in props:
    if p.area > 100:
        keep.append(p.label)
```

### `not (...)`: copy a "remove" rule straight from the text

```python
# text: "remove BLOBs with area < 100 or circularity < 0.7"
keep = [p.label for p in props if not (p.area < 100 or circ(p) < 0.7)]
```

### `len(...)`: how many

```python
len(props)       # number of BLOBs
len(keep)        # number kept
```

### `names.index("Alcohol")`: find a column by its name

Write the column names down in the order the exam lists them, then let Python count:

```python
names = ["Alcohol", "Malic acid", "Ash"]
col = names.index("Alcohol")     # 0 → position in the list, counting from 0
x[0, col]                        # first row, that column
```

Same for files: `screw_names.index("screws_007.jpg")` gives that photo's row in the data matrix.

### `for i, x in enumerate(...)`: loop with a counter

```python
for i, f in enumerate(files):
    print(i, f)      # 0 a.png, 1 b.png, …
```

### `sorted(glob.glob(...))`: files in a fixed order

```python
files = sorted(glob.glob(D + "Fish/*.jpg"))    # glob alone gives a random order
```

---

## Biggest / smallest

### The number vs. the thing that has it

```python
max(p.area for p in props)                 # → 27828.0      the biggest AREA (a number)
max(props, key=lambda p: p.area)           # → the BLOB with the biggest area (ask it .perimeter …)
```

`key=lambda p: p.area` means "compare by area". `lambda p: p.area` is a tiny unnamed function: "given p, return p.area". `min` works the same way.

A plain loop that does the same thing:

```python
largest = props[0]
for p in props:
    if p.area > largest.area:
        largest = p
```

### `np.argmax` / `np.argmin`: the position of the biggest / smallest

```python
d = np.array([5.2, 1.3, 8.7])
d.max()          # 8.7
np.argmax(d)     # 2       → position (index) of 8.7, counting from 0
```

Use it for "which photo is closest", "which component explains most" and similar.

### `axis=`: along which direction

```python
x = np.array([[1, 2],
              [3, 4]])
x.mean()           # 2.5         everything
x.mean(axis=0)     # [2, 3]      down the columns → one value per column
x.mean(axis=1)     # [1.5, 3.5]  along the rows   → one value per row
```

For a data table (rows = observations, columns = measurements), `axis=0` gives one value per measurement.
Rule: **the axis you name disappears.** `axis=0` squashes the rows away, so one value per column is left.
This `axis` is a direction in the array, not a plot axis (x/y) and not a PCA axis (PC1/PC2).

### `values[order]`, `vectors[:, order]`: sort eigenvalues biggest first

```python
values, vectors = np.linalg.eig(cov)
order = np.argsort(values)[::-1]   # argsort = positions small→big; [::-1] reverses → big→small
values = values[order]             # 1D: reorder the list
vectors = vectors[:, order]        # 2D: reorder the COLUMNS (each column is one PC), keep all rows
```

`np.argsort([0.3, 5.0, 1.2])` → `[0, 2, 1]`; reversed → `[1, 2, 0]` = "biggest is at position 1, then 2, then 0".

---

## Numbers and types

### uint8 vs float

| type | range | you get it from |
|---|---|---|
| `uint8` | 0–255 whole numbers | `io.imread` on a normal photo |
| `float` | usually 0–1 | `color.rgb2gray`, `gaussian`, most filters |

A threshold of 0.6 only makes sense on a float image, and 150 only on uint8. Check with `img.dtype, img.max()`.

### uint8 wraps around: do maths in float

```python
a = np.array([200], np.uint8)
a + 100                    # [44]   ← 300 doesn't fit, wraps around to 300 − 256
a.astype(float) + 100      # [300.]
```

For differences or averages of images, convert first: `img.astype(float)`.

### `img_as_ubyte`: float 0–1 → uint8 0–255

```python
img_as_ubyte(result)[10, 20]     # "what is the pixel value as a byte?"
```

### `.astype(float)`: change the type

```python
ct = pydicom.dcmread(p).pixel_array.astype(float)   # stored as whole numbers → float for maths
```

---

## Small syntax things

### Unpacking: two results into two names

```python
mu, sd = vals.mean(), vals.std()      # mu gets the first, sd the second
lab, n = ndimage.label(binary)        # functions that return two things
```

### Keyword arguments: `name=value`

```python
closing(binary, footprint=disk(3))           # clear what the 3 is for
rescale_intensity(gray, out_range=(0.2, 0.8))
```

Positional arguments must come before keyword arguments: `f(img, footprint=disk(3))` works, `f(footprint=disk(3), img)` doesn't.

### `@` = matrix multiplication (many dot products at once)

```python
np.array([1, 2, 3]) @ np.array([4, 5, 6])   # 1·4 + 2·5 + 3·6 = 32 (dot product)
projected = data @ vectors                  # (BLOBs × features) @ (features × PCs) → (BLOBs × PCs)
```

`*` is different: it multiplies element by element. For `@` the inner sizes must match: `(36 × 9) @ (9 × 9)` works.

### Points as columns: transform many points with one `@`

```python
rows, cols = np.where(roi == 1)
points = np.vstack([cols, rows, np.ones_like(cols)])   # 3 × N: each column is one point (x, y, 1)
moved = matrix @ points                               # (3 × 3) @ (3 × N) → 3 × N, all points at once
moved[:2].T                                           # back to one (x, y) per row
```

Top row = x, middle = y, bottom = the homogeneous 1 (not z). `np.where` gives rows (y) first, so `cols` goes on top.

### Only the last line of a cell is shown

```python
np.quantile(mean_B, 0.75)        # in the middle of a cell: computed, but NOT shown
print("Q4:", np.quantile(mean_B, 0.75))   # always shown
```

### Don't name a variable like a function

```python
closing = closing(binary, footprint=disk(3))   # ✗ closing is now an image, not the function
closed = closing(binary, footprint=disk(3))    # ✓
```

After the ✗ line, the next `closing(...)` gives `'numpy.ndarray' object is not callable`. Fix the name, then restart the kernel.

### `**` = power, `np.sqrt` = square root

```python
3 ** 2           # 9
np.sqrt(9)       # 3.0
```

### `print(...)` with several values

```python
print("DICE:", d)            # DICE: 0.73
print("limits:", lo, hi)     # limits: 51.2 100.4
```

### Restart the kernel after changing an imported `.py` file

Jupyter keeps the old version of an imported module (e.g. `course_functions.py`) in memory. After any change, restart the kernel, or your notebook still uses the old function.

---

## Course imports worth knowing

The course's `imports_and_functions` pages (`Exercises/lectureNN/course-imports.md`) list many imports. These are the ones past exams use, ranked, each with the trap that costs points.

### Must know: used in almost every exam

| Import | What it does | Trap |
|---|---|---|
| `io.imread` | Load an image | Gray saved as 3 channels → `[..., 0]`; colour PNG with alpha → `[..., :3]` ([one colour channel](#-0-one-colour-channel)) |
| `color.rgb2gray` | Colour → gray | Gives **float 0–1**: a threshold of 0.6 is on that scale, not 0–255 |
| `img_as_float`, `img_as_ubyte` | float 0–1 ↔ uint8 0–255 | They **rescale**; `.astype(float)` does not ([uint8 vs float](#uint8-vs-float)) |
| `threshold_otsu` | Automatic threshold | Returns the value only: still write `img > t` (or `<` for dark objects) |
| `disk`, `erosion`, `dilation`, `opening`, `closing` | Morphology | Opening = erosion then dilation; closing = the reverse. Pass `footprint=disk(r)` |
| `measure.label`, `measure.regionprops` | BLOB area, perimeter, centroid | `p.centroid` is **(row, col)**, not (x, y) |
| `sklearn.decomposition.PCA` | PCA in two lines | Scale first if the question says so; `explained_variance_ratio_` = "% explained" |
| `scipy.stats.norm` | `norm.pdf(x, mean, std)` for the parametric classifier | Class 1 wins where its pdf is higher; the threshold is where the two pdfs cross |
| `pydicom` | `dcmread(f).pixel_array` for CT | `.astype(float)` before subtracting, or uint wraps around ([uint8 wraps around](#uint8-wraps-around-do-maths-in-float)) |

### Important: one exam topic each, often several questions

| Import | Topic | Trap |
|---|---|---|
| `EuclideanTransform`, `SimilarityTransform` (`.from_estimate(src, dst)`) | Landmark registration | Points are (x, y). Moving the image needs `warp(img, tform.inverse)`: the **inverse** |
| `warp`, `rotate` | 2D transforms | `rotate`: degrees, counter-clockwise, defaults `mode="constant"`, `resize=False` |
| `median`, `gaussian`, `prewitt` (`prewitt_h`, `prewitt_v`) | Filters and edges | skimage and `scipy.ndimage` use different default border modes: check which the question means |
| `LDA` (from `course_functions.py`) | LDA with pixel data | Returns `W`; probabilities need `Y = [1, x] @ W.T`, then softmax |
| `SimpleITK` + `imshow_orthogonal_view` | 3D registration | Arrays from `sitk.GetArrayFromImage` are **[z, y, x]**. A matrix goes into `AffineTransform` flattened; `Resample` maps output points back to input points, so check the direction (2025-2 passes `T.T.flatten()`) |
| `scipy.spatial.distance` | `dice`, distances | `distance.dice` returns **1 − DICE** (how different), not DICE |

### Good to know, rarely examined

- `segmentation.clear_border`: remove BLOBs touching the image edge ("BLOBs not touching the border").
- `label2rgb`: colour the BLOBs to look at them; no numbers come out.
- `rescale` / `resize`: `rescale` takes a factor, `resize` a target shape.
- `glob`: many files at once ([sorted(glob.glob(...))](#sortedglobglob-files-in-a-fixed-order)).

### Skip for the exam

`profile_line`, `swirl`, `warp_polar`, `shortest_path`, `cv2`, `scipy.io.loadmat`, `show_comparison` / `plot_comparison` and the cat helpers belong to the weekly exercises. Exam dynamic programming uses the explicit loop in the template, not `shortest_path`.

The three traps that cost the most: `img_as_float` vs `.astype`, centroids in (row, col), and `warp` needing `tform.inverse`.
