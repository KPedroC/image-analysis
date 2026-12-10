# Glossary

A lookup book for every word you meet in the course and the exam. Use **Ctrl+F** to find a word.
Each entry starts with a one-line **In short**, then explains it in plain words. Where it helps, there's
a tiny example and the line of code. The link at the end (→ guide NN) goes to the guide that teaches the topic.
For Python/numpy lines that confuse (masks, `max(key=…)`, uint8 wrap-around …) see the [Python cheat sheet](python-cheatsheet.md).

[0–9 & symbols](#09--symbols) · [A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v) · [W](#w) · [X](#x)

---

## 0–9 & symbols

### 1-based coordinates
**In short:** counting rows and columns from 1 instead of 0.
Older exams (2021, 2022-1) were made for Matlab, which counts from 1. Python counts from 0. So "row 20, column 20 (1-based)" is `img[19, 19]` in Python. Always check whether the question says "1-based" or "matrix coordinates".
→ [guide 00](guides/00-basics.md)

### α (alpha)
**In short:** how much of the old background you keep when you update it, a number between 0 and 1.
In change detection the background is updated slowly: `new_bg = α · old_bg + (1 − α) · new_frame`. With α = 0.95 the background keeps 95% of itself and takes only 5% from the new frame, so it changes slowly. A small α means the background follows the video quickly.
→ [guide 07](guides/07-change-detection.md)

### Σ (sigma, covariance matrix) and Σ⁻¹
**In short:** Σ describes how spread out the data is; Σ⁻¹ is its inverse, used in LDA.
See [covariance matrix](#covariance-matrix). Σ⁻¹ ("Sigma inverse") is the matrix that undoes Σ. If Σ only has numbers on the diagonal, the inverse is easy: replace each diagonal number by 1 divided by it. Example: Σ = diag(2, 4) → Σ⁻¹ = diag(0.5, 0.25). In code: `np.linalg.inv(S)`.
→ [guide 09](guides/09-lda.md)

### μ (mu)
**In short:** the mean (average). See [mean](#mean-μ).

### σ (sigma)
**In short:** the standard deviation. See [standard deviation](#standard-deviation-std-σ).

---

## A

### absolute difference
**In short:** how much two pixels differ, ignoring whether it went up or down.
`np.abs(a - b)`: a pixel that went from 100 to 130 and one that went from 130 to 100 both get 30. Used in change detection to find "anything that changed". Convert to float first, otherwise uint8 wraps around (10 − 20 becomes 246).
→ [guide 07](guides/07-change-detection.md)

### accumulator image
**In short:** in dynamic programming, the running total cost to reach each pixel.
Start with the cost image. Going down row by row, each pixel adds the cheapest of the (up to) 3 pixels just above it. When you reach the bottom, every pixel in the last row holds the cost of the cheapest path ending there, and the smallest of those is the cost of the best path overall. (In Hough, "accumulator" means the vote image, see [Hough space](#hough-space-θ-ρ).)
→ [guide 17](guides/17-dp-hough.md)

### accuracy
**In short:** how often the system was right overall.
`accuracy = (TP + TN) / (TP + FP + FN + TN)`. If it classified 90 of 100 samples correctly, accuracy = 0.9. It can look good even when the system misses everything rare, which is why sensitivity and precision exist too.
→ [guide 14](guides/14-metrics.md)

### affine transform
**In short:** a transform that can shift, rotate, scale **and shear**; straight lines stay straight, but squares can turn into slanted shapes.
It's the most flexible of the 2D transforms in the course: rigid ⊂ similarity ⊂ affine. In skimage: `AffineTransform`. In 3D (SimpleITK) an affine matrix holds rotation and translation together.
→ [guide 12](guides/12-2d-transforms.md), [guide 13](guides/13-3d-registration.md)

### area (of a BLOB)
**In short:** how many pixels a BLOB has.
A BLOB made of 3 × 4 white pixels has area 12. In code: `p.area` for each `p` in `measure.regionprops(lab)`. Exams often say "keep BLOBs with area between 1000 and 5000".
→ [guide 03](guides/03-blob-analysis.md)

### average image
**In short:** the "mean photo": for every pixel position, the average of that pixel over all photos.
If you have 10 face photos of the same size, the average image is a blurry "typical face". In image PCA it's the starting point: every photo is described as "average image + something". In code: `X.mean(axis=0).reshape(shape)`.
→ [guide 06](guides/06-pca-images.md)

### axis
**In short:** two different meanings: a direction in a plot, or a direction in an array.
In a plot: one axis per feature (x = height, y = weight). PCA swaps these for new axes, the principal components. In numpy: `axis=0` = down the rows, `axis=1` = across the columns. The axis you name disappears: `x.mean(axis=0)` on a table gives one value per column (per feature). For an image `img[row, col]`, axis 0 is up/down and axis 1 is left/right.
→ [guide 05](guides/05-pca-table.md), [cheat sheet](python-cheatsheet.md)

---

## B

### background
**In short:** the pixels you don't care about (False / black in a mask).
The opposite of foreground. In change detection, "the background" also means the background **model**: an image of what the scene normally looks like, built by averaging earlier frames, so that anything new (a person walking in) shows up as a difference.
→ [guide 00](guides/00-basics.md), [guide 07](guides/07-change-detection.md)

### backward mapping (inverse mapping)
**In short:** to build a moved image, go through every pixel of the **new** image and ask "where did you come from in the old one?"
If you did it the other way (push every old pixel to its new place), some new pixels would get nothing and stay as holes. That's why `warp(img, tform.inverse)` takes the **inverse** transform.
→ [guide 12](guides/12-2d-transforms.md)

### ball
**In short:** the 3D version of `disk`: a filled sphere used as footprint for morphology on volumes.
`ball(5)` = a sphere of radius 5 (11 × 11 × 11 box). Use it when the image is 3D (CT/MRI volume), `disk` when it's 2D. In code: `closing(volume_mask, footprint=ball(5))`.
→ [footprint](#footprint--structuring-element), [guide 13](guides/13-3d-registration.md)

### bandwidth
**In short:** how many bytes per second a cable or network can send.
Example: 30 MB/s. An RGB image of 1000 × 1000 pixels is 3 000 000 bytes (3 MB), so this connection can send 10 images per second.
→ [guide 16](guides/16-frame-rate-camera.md)

### bilinear interpolation
**In short:** guessing a pixel value at an in-between position from the 4 nearest pixels, giving closer pixels more weight.
After rotating or moving an image, points rarely land exactly on a pixel. If a point lands exactly halfway between a pixel of value 10 and one of value 20, bilinear gives 15. In code: `ndimage.map_coordinates(img, [rows, cols], order=1)` (`order=1` = bilinear).
→ [guide 12](guides/12-2d-transforms.md)

### binary image
**In short:** an image with only two values, True/False (1/0), shown as white/black. Also called a **mask**.
You get one from a threshold: `binary = gray > 0.5`. White (True) is the foreground. `binary.sum()` counts the white pixels, because True counts as 1.
→ [guide 00](guides/00-basics.md), [guide 01](guides/01-pixelwise-filters-morphology.md)

### BLOB
**In short:** one separate connected white spot in a binary image.
"Binary Large OBject". If a binary image shows 5 white coins that don't touch, it has 5 BLOBs. BLOB analysis = find every BLOB, number it, and measure it (area, perimeter, position…). In code: `measure.label(binary)` numbers them, `measure.regionprops(...)` measures them.
→ [guide 03](guides/03-blob-analysis.md)

### border (BLOBs touching the border)
**In short:** BLOBs cut off by the image edge; questions sometimes say to remove them.
An object only half inside the photo gives wrong measurements, so it's often removed first: `segmentation.clear_border(binary)`.
→ [guide 03](guides/03-blob-analysis.md)

### byte
**In short:** one number from 0 to 255. A gray pixel uses 1 byte, an RGB pixel 3 (red, green, blue).
That's why a 1000 × 1000 RGB image is 3 000 000 bytes = 3 MB.
→ [guide 16](guides/16-frame-rate-camera.md)

---

## C

### centre of mass / centroid
**In short:** the average position of a set of pixels or points: the "balance point".
For a BLOB it's the mean row and mean column of its pixels: `regionprops(...)[i].centroid` gives **(row, col)**. For landmarks it's (mean of all x, mean of all y). Careful: points are usually written (x, y) = (col, row), so the order is swapped.
→ [guide 03](guides/03-blob-analysis.md), [guide 11](guides/11-landmark-registration.md)

### change detection
**In short:** finding the pixels in a video frame that differ from the normal scene.
Recipe: build a background image from earlier frames → take the absolute difference between the new frame and the background → pixels with a difference above a threshold are "changed".
→ [guide 07](guides/07-change-detection.md)

### changed pixels
**In short:** the pixels whose difference from the background is above the threshold.
`changed = np.abs(new - bg) > T`, then `changed.sum()` counts them. "% changed" = `changed.mean() * 100`.
→ [guide 07](guides/07-change-detection.md)

### channel
**In short:** one of the stacked grids of a colour image: red, green or blue.
An RGB image has shape `(rows, cols, 3)`. `rgb[..., 0]` is the red channel: a gray image of "how much red" each pixel has. `[..., 1]` = green, `[..., 2]` = blue. A 4th channel, if there is one, is transparency (alpha).
→ [guide 00](guides/00-basics.md)

### circularity
**In short:** a number for how round a BLOB is.
The exam formula is usually `2·√(π·area) / perimeter`: 1 = a perfect circle, smaller = less round (a long thin shape gets close to 0). The slides sometimes use the upside-down version (≥ 1). **Always use the formula written in the question.**
→ [guide 03](guides/03-blob-analysis.md)

### class
**In short:** one group you sort pixels or samples into.
Examples: "black stripe" vs "white fur", "blood" vs "muscle", "rain" vs "no rain". A classifier decides which class each pixel or sample belongs to.
→ [guide 04](guides/04-pixel-classifiers.md), [guide 09](guides/09-lda.md)

### class range
**In short:** the span of values that gets sorted into one class, from one threshold to the next.
With thresholds at 124 and 200 on a 0–255 image, the classes are [0, 124], [124, 200] and [200, 255]. The slides write brackets like `]60, 100]`: a backwards bracket means that end is **not** included.
→ [guide 04](guides/04-pixel-classifiers.md)

### closing
**In short:** dilation followed by erosion. It fills small black holes and gaps while keeping objects about the same size.
The dilation grows white over small gaps; the erosion then shrinks the outer edge back, but the filled gaps stay filled. So the white pixel count goes up or stays the same. In code: `closing(binary, footprint=disk(3))`.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### connectivity
**In short:** whether pixels that only touch at a corner count as connected.
8-connectivity (the default in skimage for 2D): diagonal neighbours count, so a diagonal line is one BLOB. 4-connectivity: only up/down/left/right count, so the same diagonal line falls apart into single pixels. It can change the BLOB count.
→ [guide 03](guides/03-blob-analysis.md)

### cost function C
**In short:** the formula you're trying to make as small as possible.
In gradient descent you start somewhere, then keep stepping in the direction where C goes down. Example: `C(x1, x2) = x1² + x2²` is smallest at (0, 0).
→ [guide 08](guides/08-gradient-descent.md)

### cost image
**In short:** in dynamic programming, an image where each pixel's value is the "price" of walking over it.
The cheapest path from top to bottom avoids expensive (bright) pixels. In a fundus (eye) image, the vessels are dark, so the cheapest path follows a vessel.
→ [guide 17](guides/17-dp-hough.md)

### covariance
**In short:** how much two measurements go up and down together.
Positive: when one is high, the other tends to be high too (height and weight). Negative: when one goes up, the other goes down. Close to 0: no relationship. Not the same as variance: variance is the spread of **one** feature, covariance is about a **pair**. By hand: subtract each feature's mean, multiply the two deviations row by row, add up, divide by n − 1. Heights 170, 180, 190 and weights 60, 70, 80 → (100 + 0 + 100) / 2 = 100.
→ [guide 05](guides/05-pca-table.md)

### covariance matrix
**In short:** a table with the covariance of every pair of features. The diagonal holds each feature's own variance.
With 4 features it's a 4 × 4 table. It describes the shape of the data cloud (how wide, how tilted). PCA finds its eigenvectors. LDA assumes both classes share the same covariance matrix Σ. In code: `np.cov(data.T)` (rows must be features, hence the `.T`).
→ [guide 05](guides/05-pca-table.md), [guide 09](guides/09-lda.md)

### cumulative explained variance
**In short:** the explained variance added up: "PC1 + PC2 + … + PCk together explain X%".
If PC1 explains 60% and PC2 25%, then the first two together explain 85%. In code: `np.cumsum(expl)`; with sklearn: `pca.explained_variance_ratio_[:2].sum() * 100` (first 2 PCs, in %). "How many components for 90%?" = the first k where the cumulative value reaches 90%.
→ [guide 05](guides/05-pca-table.md)

---

## D

### DICE score
**In short:** how well two masks overlap, from 0 (not at all) to 1 (identical).
`DICE = 2 · (pixels in both) / (pixels in A + pixels in B)`. Example: your mask has 100 pixels, the expert's has 100, and 80 of them are shared → DICE = 2 · 80 / 200 = 0.8. In code: `2 * (seg & gt).sum() / (seg.sum() + gt.sum())` (both boolean masks); `scipy.spatial.distance.dice` gives 1 − DICE.
→ [guide 02](guides/02-ct-segmentation.md)

### DICOM (`.dcm`)
**In short:** the file format of medical scans; one `.dcm` file is usually one CT slice.
The pixel values are Hounsfield units. In code: `pydicom.dcmread(path).pixel_array.astype(float)`. Don't convert to gray or 0–1: the HU values themselves are what the question uses.
→ [guide 02](guides/02-ct-segmentation.md)

### dilation
**In short:** makes white areas grow.
A pixel becomes white if the structuring element (e.g. a disk) placed on it touches **any** white pixel. With `disk(8)`, every white area grows about 8 pixels in every direction. Gaps smaller than that fill in. The white pixel count goes up. In code: `dilation(binary, footprint=disk(8))`.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### distance map
**In short:** an image where each pixel holds its distance to the nearest object (or edge).
`ndimage.distance_transform_edt(obj)`. Used in a gradient-descent variant: walking "downhill" on the distance map moves you towards the middle of an object.
→ [guide 08](guides/08-gradient-descent.md)

### dot product (a · b)
**In short:** multiply two lists number by number, then add everything up.
(6, 4) · (3, 2) = 6·3 + 4·2 = 26. In code: `a @ b` or `np.dot(a, b)`. LDA uses it to compute `y = w · x − c`.
→ [guide 09](guides/09-lda.md)

### dtype
**In short:** the kind of number stored in an image.
`uint8` = whole numbers 0–255 (photos as saved). `float` = decimals (often 0–1 after `rgb2gray`). Check with `img.dtype`. It matters: thresholds like 0.6 only make sense on 0–1, and uint8 can't go negative.
→ [guide 00](guides/00-basics.md)

### dynamic programming (DP)
**In short:** a smart way to find the cheapest path from top to bottom through a cost image.
Instead of trying every path, go row by row and keep, for each pixel, only the cheapest way to get there (that's the accumulator image). The minimum of the last row is the cost of the best path; tracing back from it gives the path itself.
→ [guide 17](guides/17-dp-hough.md)

---

## E

### edge / edge filter
**In short:** an edge is where brightness changes quickly; an edge filter makes those places light up.
Prewitt and Sobel are edge filters. The result can be negative (bright → dark) or positive (dark → bright), which is why questions often ask for the **absolute** value.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### eigenvalue
**In short:** a number that says how much variation the data has along one principal component.
Big eigenvalue = an important direction. `explained variance = eigenvalue / sum of all eigenvalues`. `np.linalg.eig` returns them **unsorted**, so sort from big to small: `order = np.argsort(values)[::-1]`, then `values[order]` and `vectors[:, order]`. The course scripts skip this and get away with it, because the big ones happened to come first in every past exam. `np.linalg.eigh` returns them smallest first.
→ [guide 05](guides/05-pca-table.md)

### eigenvector
**In short:** a direction in the data; in PCA, each eigenvector of the covariance matrix is one principal component.
It's a column of numbers, one per feature, saying how much each feature contributes to that PC. Its sign can flip between programs, which is why exams often ask for absolute values.
→ [guide 05](guides/05-pca-table.md)

### erosion
**In short:** makes white areas shrink.
A pixel stays white only if the structuring element placed on it fits **completely** inside white. With `disk(3)`, about 3 pixels are peeled off every edge; thin lines and small specks disappear completely. The white pixel count goes down. In code: `erosion(binary, footprint=disk(3))`.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### Euclidean distance
**In short:** the straight-line distance between two points.
For (1, 2) and (4, 6): √(3² + 4²) = 5. Works the same in more dimensions (e.g. distance between two photos in PCA space). In code: `np.linalg.norm(a - b)`.
→ [guide 06](guides/06-pca-images.md), [guide 11](guides/11-landmark-registration.md)

### Euclidean transform
**In short:** another name for a rigid transform: only rotation and shift. See [rigid transform](#rigid-transform-euclidean).

### explained variance
**In short:** how much of all the variation in the data one principal component captures, usually in %.
`eigenvalue / sum of eigenvalues`. "PC1 explains 60%" means that one direction holds 60% of all the spread in the data. In sklearn: `pca.explained_variance_ratio_`.
→ [guide 05](guides/05-pca-table.md), [guide 06](guides/06-pca-images.md)

---

## F

### F (alignment error) / SSD of landmarks
**In short:** how badly two sets of landmarks line up: the squared distances between matching points, added up.
For points a1↔b1, a2↔b2, …: F = (distance a1 to b1)² + (distance a2 to b2)² + … 0 = perfect fit. In code: `np.sum((a - b) ** 2)`.
→ [guide 11](guides/11-landmark-registration.md)

### feature
**In short:** one measured number per sample: one column of a data table.
For cars: weight, length, horsepower. For a BLOB: area, perimeter, mean red. PCA and LDA work on features.
In code: `n_observations, n_features = data.shape` (rows first, then columns).
→ [guide 05](guides/05-pca-table.md), [guide 09](guides/09-lda.md)

### filter
**In short:** replaces every pixel by a value computed from its neighbourhood.
A mean (average) filter blurs, a median filter removes salt-and-pepper noise, a Gaussian filter blurs smoothly, Prewitt/Sobel find edges.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### flatten
**In short:** turn an image into one long list of numbers.
A 2 × 3 image becomes a list of 6 values: `img.ravel()`. Image PCA does this to every photo, so each photo becomes one row of a big table.
→ [guide 06](guides/06-pca-images.md)

### float
**In short:** a number with decimals. After `rgb2gray` a float image runs from 0.0 to 1.0.
Convert with `img.astype(float)` before subtracting images, so values can go negative instead of wrapping around.
→ [guide 00](guides/00-basics.md)

### focal length (f)
**In short:** a fixed property of a lens, in mm: how strongly it bends light onto the sensor.
Used in camera questions with the lens equation `1/f = 1/g + 1/b` (g = object distance, b = image distance).
→ [guide 16](guides/16-frame-rate-camera.md)

### footprint / structuring element
**In short:** the small shape (stencil) that morphology and some filters slide over the image.
It's a little True/False array. `disk(3)` = a filled circle of radius 3 (7 × 7 box), `np.ones((8, 8))` = an 8 × 8 square. `disk(1)` is a plus sign. The question always tells you which one.
2D image → `disk(r)` (circle); 3D volume → `ball(r)` (sphere, same idea one dimension up). A disk on a volume gives an error.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### foreground
**In short:** the pixels you care about: True / white in a mask.
Which pixels are foreground is decided by the question: "pixels below 0.6 are foreground" → `gray < 0.6`. So foreground doesn't have to be the bright part of the photo. How to pick the side and check it: [guide 01](guides/01-pixelwise-filters-morphology.md#which-side--or-).
→ [guide 00](guides/00-basics.md)

### forward mapping
**In short:** moving points from the original to the new position.
Fine for landmarks (a handful of points). For whole images, use backward mapping instead, or you get holes. See [backward mapping](#backward-mapping-inverse-mapping).
→ [guide 12](guides/12-2d-transforms.md)

### fps (frames per second)
**In short:** how many images per second a system handles.
The whole system is only as fast as its slowest part: `system fps = min(transfer fps, processing fps)`. If the cable allows 12 fps and the algorithm 18 fps, the answer is 12.
→ [guide 16](guides/16-frame-rate-camera.md)

### frame
**In short:** one image from a video.
→ [guide 07](guides/07-change-detection.md), [guide 16](guides/16-frame-rate-camera.md)

---

## G

### gamma mapping
**In short:** a non-linear brightness change: `new = old^γ` on values scaled to 0–1.
γ < 1 brightens the dark parts, γ > 1 darkens them. Remember to scale to 0–1 first and back after, if the question works in 0–255.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### Gaussian (normal) distribution
**In short:** the bell curve, described by its mean μ (where the peak is) and std σ (how wide it is).
In a parametric classifier, each class gets its own bell curve fitted to its training values. A pixel goes to the class whose curve is highest at its value. In code: `norm.pdf(x, mu, sigma)`.
→ [guide 04](guides/04-pixel-classifiers.md)

### Gaussian filter
**In short:** a smooth blur: each pixel becomes a weighted average of its neighbours, with close neighbours weighted most.
`sigma` sets how strong the blur is. In code: `gaussian(img, sigma=3)`. Add `img_as_ubyte(...)` if the question asks for a 0–255 value.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### gradient
**In short:** the list of slopes of a function, one per variable; it points in the direction where the function goes **up** fastest.
For C(x1, x2) the gradient is (∂C/∂x1, ∂C/∂x2). Gradient descent walks the opposite way, downhill: `x = x − step · gradient`. At a minimum the gradient is (0, 0).
→ [guide 08](guides/08-gradient-descent.md)

### gradient descent
**In short:** finding the lowest point of a function by repeatedly taking a small step downhill.
Like walking down a hill in fog: feel which way is down (the gradient), take a step, repeat. Too big a step and you overshoot and zig-zag; too small and you barely move.
→ [guide 08](guides/08-gradient-descent.md)

### gray scale
**In short:** one brightness number per pixel, no colour.
Convert a colour photo with `color.rgb2gray(rgb)` (gives 0–1). If the file is already gray (like `sky_gray.png`), don't convert: just use the values.
→ [guide 00](guides/00-basics.md)

### ground truth (GT)
**In short:** the "correct answer" mask, drawn by an expert.
You compare your segmentation against it, usually with the DICE score.
→ [guide 02](guides/02-ct-segmentation.md)

---

## H

### Haar feature
**In short:** a simple pattern detector: sum of the pixels in the white rectangles minus the sum in the black rectangles.
Used in face detection (Viola-Jones). Computing it is very fast with an integral image.
→ [guide 15](guides/15-theory.md)

### histogram
**In short:** a bar chart of how many pixels have each value.
A dark photo has its bars piled up on the left, a bright one on the right. Otsu's method picks a threshold from the histogram. In code: `plt.hist(img.ravel(), bins=256)`.
→ [guide 00](guides/00-basics.md), [guide 01](guides/01-pixelwise-filters-morphology.md)

### histogram stretch (linear)
**In short:** rescale the values so the darkest pixel becomes a chosen minimum and the brightest a chosen maximum, everything else in between on a straight line.
"Stretch to [0.2, 0.8]": darkest → 0.2, brightest → 0.8. Formula: `(img − min) / (max − min) · (new_max − new_min) + new_min`. In code: `rescale_intensity(img.astype(float), out_range=(0.2, 0.8))`.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### homogeneous coordinates
**In short:** writing a point (x, y) as (x, y, 1) so that shift, rotation and scaling can all be done with one 3 × 3 matrix.
Without the extra 1, a shift can't be written as a matrix multiplication. With it, you can chain transforms by multiplying matrices: `M = R @ T` means "first T, then R" (read right to left).
Many points at once: stack them as columns, `np.vstack([x, y, np.ones_like(x)])` (3 × N, each column is one point), then `M @ points` moves them all. The bottom 1 is not z; 3D uses (x, y, z, 1) and 4 × 4 matrices.
→ [guide 12](guides/12-2d-transforms.md)

### Hough space (θ, ρ)
**In short:** the "vote image" of the Hough transform; each point in it stands for one possible line.
A line is written `ρ = x·cos(θ) + y·sin(θ)`: θ is its angle, ρ its distance from the origin. Every edge point draws a curve (a sinusoid) of all lines through it. Where many curves cross, many points lie on the same line.
→ [guide 17](guides/17-dp-hough.md)

### Hough transform
**In short:** a method for finding straight lines (or circles) in an image by letting every edge point vote.
Each edge point votes for all lines that could pass through it. Lines with many votes (bright peaks in Hough space) are real lines in the image. It finds lines, **not** shortest paths (that's DP).
→ [guide 17](guides/17-dp-hough.md)

### Hounsfield units (HU)
**In short:** the scale of CT values: how dense the tissue at each pixel is.
Air ≈ −1000, fat ≈ −100, water = 0, soft tissue and organs a bit above 0 (≈ 20–80), blood with contrast ≈ 200+, bone 400 and up. Different tissues have different HU, so a threshold on HU separates them.
→ [guide 02](guides/02-ct-segmentation.md)

### HSV
**In short:** another way to describe colour: **H**ue (which colour), **S**aturation (how strong), **V**alue (how bright).
Handy when you want "all green pixels, however bright": threshold on H alone. In skimage all three run from 0 to 1. In code: `hsv = color.rgb2hsv(rgb)`, then `h = hsv[..., 0]`.
→ [guide 00](guides/00-basics.md)

### hyperplane
**In short:** the dividing line (in 2D) or plane (in 3D) that a linear classifier like LDA draws between two classes.
Points on one side get class 1, points on the other side class 2.
→ [guide 09](guides/09-lda.md)

---

## I

### image distance (b)
**In short:** in the lens equation, the distance from the lens to the sensor (where the sharp image forms).
→ [guide 16](guides/16-frame-rate-camera.md)

### `img[mask]`
**In short:** picks out only the pixels where the mask is True, as a flat list.
`ct[blood_roi]` gives the HU values of just the blood pixels, so `ct[blood_roi].mean()` is the average inside the ROI. The mask must have the same shape as the image.
→ [guide 00](guides/00-basics.md)

### integral image
**In short:** an image where each pixel holds the sum of all pixels above and to the left of it.
With it, the sum of any rectangle takes just 4 look-ups, however big the rectangle. That's what makes Haar features fast (Viola-Jones face detection).
→ [guide 15](guides/15-theory.md)

### interpolation
**In short:** guessing a value at a position that falls between pixels.
Nearest neighbour = take the closest pixel's value. Bilinear = weighted average of the 4 closest. Needed whenever an image is rotated, moved or resized.
→ [guide 12](guides/12-2d-transforms.md)

### iteration
**In short:** one round of a repeated step, e.g. one step of gradient descent.
"x after 5 iterations" = start at x0 and take 5 steps.
→ [guide 08](guides/08-gradient-descent.md)

---

## L

### label / label image
**In short:** the number given to each BLOB (1, 2, 3, …); 0 is the background.
`measure.label(binary)` returns a label image: same size as the binary image, but each BLOB's pixels hold its own number. `lab == 3` gives a mask of just BLOB 3.
→ [guide 03](guides/03-blob-analysis.md)

### landmark
**In short:** a point you can find in both images (e.g. the tip of the nose), written as (x, y).
Landmark registration moves one image so its landmarks land on the matching landmarks of the other.
→ [guide 11](guides/11-landmark-registration.md)

### LDA (linear discriminant analysis)
**In short:** a classifier that separates two classes with a straight line (or plane), assuming both classes have the same spread.
It computes `y(x) = w · x − c`: positive → one class, negative → the other. With a trained LDA you can also get the posterior probability of each class.
→ [guide 09](guides/09-lda.md)

### lens equation
**In short:** `1/f = 1/g + 1/b`, linking focal length f, object distance g and image distance b.
Used to work out how big an object appears on the sensor.
→ [guide 16](guides/16-frame-rate-camera.md)

---

## M

### mask
**In short:** a True/False image of the same size as your image; True (white) marks the pixels of interest. Same thing as a [binary image](#binary-image).
Masks come from thresholds (`gray > 0.5`), from files (ROI or ground truth), or from BLOB filtering.
→ [guide 00](guides/00-basics.md), [guide 02](guides/02-ct-segmentation.md)

### matrix (transformation matrix)
**In short:** a table of numbers; multiplying a point by it moves the point.
In 2D with homogeneous coordinates it's 3 × 3 and can rotate, scale and shift at once.
→ [guide 12](guides/12-2d-transforms.md)

### mean (μ)
**In short:** the average: add everything up and divide by how many there are.
In code: `values.mean()`. In classifiers, μ of a class = the average value of its training pixels.
→ [guide 04](guides/04-pixel-classifiers.md)

### mean vector (μ)
**In short:** the centre of a class: the average of each feature separately.
For a class with features (length, weight), μ = (average length, average weight). LDA uses μ1 and μ2, one per class.
→ [guide 09](guides/09-lda.md)

### median filter
**In short:** replaces every pixel by the **middle** value of its neighbourhood (sorted).
Great against salt-and-pepper noise: a single white pixel among dark neighbours just disappears. In code: `median(img, footprint=np.ones((3, 3)))` for a 3 × 3 median.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### minimum (of a function)
**In short:** the lowest point of a function, where the gradient is (0, 0).
Gradient descent tries to get there.
→ [guide 08](guides/08-gradient-descent.md)

### minimum-distance classifier
**In short:** the simplest pixel classifier: each pixel goes to the class whose **mean** is closest to its value.
With two classes, the threshold is halfway between the two means: `(μ1 + μ2) / 2`. It ignores how spread out the classes are (the parametric classifier doesn't).
→ [guide 04](guides/04-pixel-classifiers.md)

### morphology
**In short:** operations that change the **shape** of white areas in a binary image: erosion, dilation, opening, closing.
Used to clean up masks: remove specks, fill holes, separate or join objects. The order of the steps changes the result, so follow the question exactly.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### MSE (mean squared error; MSD on the slides)
**In short:** the average of the squared differences between two images (or volumes).
`np.mean((a - b) ** 2)`. 0 = identical, bigger = more different. Like SSD but divided by the number of pixels.
→ [guide 13](guides/13-3d-registration.md)

---

## N

### NCC (normalised correlation coefficient)
**In short:** how similar two images are, from −1 to 1; 1 means identical up to brightness and contrast.
Subtract each image's mean, multiply them pixel by pixel and add up, then divide by the two "lengths". Because of the normalising, a darker copy of the same image still gets NCC = 1. Some questions skip the mean subtraction or ask for an **angle** instead: `degrees(arccos(ncc))`, where 0° = identical. Use the exact formula in the question.
→ [guide 10](guides/10-ncc.md), [guide 13](guides/13-3d-registration.md)

### neighbourhood
**In short:** the small square of pixels around a pixel, e.g. the 3 × 3 around it.
Filters compute each new pixel from its neighbourhood.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### `.nii` / `.nii.gz`
**In short:** the file format for 3D medical volumes (`.gz` = compressed).
In code: `sitk.ReadImage(path)`; to get a numpy array: `sitk.GetArrayFromImage(img)`.
→ [guide 13](guides/13-3d-registration.md)

### noise
**In short:** random wrong pixel values.
"Salt-and-pepper" noise = single random white or black pixels; a median filter removes it well.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### normalise / standardise
**In short:** rescale each column so they're comparable. See [scale](#scale--standardise--normalise-a-data-column).

---

## O

### object distance (g)
**In short:** in the lens equation, the distance from the lens to the object.
→ [guide 16](guides/16-frame-rate-camera.md)

### observation / sample
**In short:** one row of a data table: one car, one flower, one patient.
In code: `n_observations, n_features = data.shape` (rows first, then columns).
→ [guide 05](guides/05-pca-table.md)

### opening
**In short:** erosion followed by dilation. It removes small white specks while keeping big objects about the same size.
The erosion wipes out anything smaller than the disk; the dilation grows the survivors back. The white pixel count goes down or stays the same. In code: `opening(binary, footprint=disk(5))`.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### optimal translation
**In short:** the best pure shift to line up two sets of landmarks: the difference between their centroids.
`t = dst.mean(axis=0) − src.mean(axis=0)`. Shift every source point by t.
→ [guide 11](guides/11-landmark-registration.md)

### ortho view (orthogonal view)
**In short:** three slices through the middle of a 3D volume, one in each direction: axial (top view), coronal (front view) and sagittal (side view).
→ [guide 13](guides/13-3d-registration.md)

### Otsu's method
**In short:** picks a threshold automatically, so that the two groups (dark and bright) are each as tight as possible.
It looks at the histogram and finds the cut that best splits it in two. In code: `t = threshold_otsu(gray)`, then usually `binary = gray > t`.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

---

## P

### parametric classifier
**In short:** a pixel classifier that fits a bell curve (Gaussian) to each class and gives each pixel to the class whose curve is highest at its value.
Unlike minimum distance, it takes the spread (σ) into account. The thresholds are where the curves cross.
→ [guide 04](guides/04-pixel-classifiers.md)

### partial derivative (∂C/∂x1)
**In short:** the slope of a function when only one variable changes and the others stay fixed.
For C = x1² + 3·x1·x2: ∂C/∂x1 = 2·x1 + 3·x2 (treat x2 as a plain number).
→ [guide 08](guides/08-gradient-descent.md), [partial-derivatives sheet](partial-derivatives.md)

### PCA (principal component analysis)
**In short:** finds the directions in which data varies the most, so you can describe it with fewer numbers.
Steps on a table: subtract the mean of each column → (often) scale → covariance matrix → eigenvectors sorted by eigenvalue → project the data onto them. On images, each flattened photo is one row.
→ [guide 05](guides/05-pca-table.md), [guide 06](guides/06-pca-images.md)

### PCA space / projected coordinates
**In short:** the data described in the new PCA axes; each sample becomes a point with one number per PC.
"Where does photo 3 land in PCA space?" = its row of `proj`. "Closest in PCA space" = smallest Euclidean distance between those points.
→ [guide 05](guides/05-pca-table.md), [guide 06](guides/06-pca-images.md)

### perimeter
**In short:** the length of a BLOB's outline, in pixels.
It's an estimate, since the outline is made of pixel edges. In code: `regionprops(...)[i].perimeter`.
→ [guide 03](guides/03-blob-analysis.md)

### pitch / roll / yaw
**In short:** rotations around the three axes of a 3D volume.
In the course: pitch = around x, roll = around y, yaw = around z. Check the question's convention.
→ [guide 13](guides/13-3d-registration.md)

### pixel
**In short:** one cell in the image grid, holding a number (gray) or three numbers (RGB).
Accessed as `img[row, col]`.
→ [guide 00](guides/00-basics.md)

### posterior probability
**In short:** the probability that a sample belongs to a class, **after** looking at its features.
"The pixel is 82% likely to be stripe" is a posterior. LDA gives it via softmax of its scores.
→ [guide 09](guides/09-lda.md)

### precision
**In short:** of everything the system found, how much was real.
`precision = TP / (TP + FP)`. It found 10 cells, 8 were real → precision 0.8.
→ [guide 14](guides/14-metrics.md)

### Prewitt filter
**In short:** an edge filter. `prewitt_h` finds horizontal edges, `prewitt_v` vertical ones, `prewitt` both combined.
The result has positive and negative values, so "maximum absolute value" means `np.abs(result).max()`.
→ [guide 01](guides/01-pixelwise-filters-morphology.md)

### principal component (PC)
**In short:** one new axis found by PCA. PC1 is the direction of the most variation, PC2 the next most (at a right angle to PC1), and so on.
"Principal" = main. Each PC is a recipe for mixing the features, e.g. PC1 = 0.7·height + 0.7·weight ("overall size"); those numbers are its eigenvector.
→ [guide 05](guides/05-pca-table.md), [guide 06](guides/06-pca-images.md)

### prior
**In short:** how common each class is before you look at the sample.
Usually 50/50 in the exam ("equal priors").
→ [guide 09](guides/09-lda.md)

### processing time
**In short:** how long the algorithm needs for one image. 50 ms per image → at most 20 images per second.
→ [guide 16](guides/16-frame-rate-camera.md)

### Procrustes analysis
**In short:** lines up several sets of points onto each other (shift, rotate, scale) to compare shapes. From the shape-models lecture.
→ [guide 15](guides/15-theory.md)

---

## R

### registration
**In short:** moving one image so it lines up with another.
With landmarks (2D): find a transform that maps matching points onto each other. With volumes (3D, SimpleITK): an optimiser searches for the transform that makes the images most similar (e.g. lowest MSE).
→ [guide 11](guides/11-landmark-registration.md), [guide 13](guides/13-3d-registration.md)

### resample / resampling
**In short:** building the moved image: for every new pixel (or voxel), look up a value in the old image with interpolation.
→ [guide 12](guides/12-2d-transforms.md), [guide 13](guides/13-3d-registration.md)

### RGB
**In short:** colour as three numbers per pixel: how much **R**ed, **G**reen and **B**lue light, each 0–255.
(255, 0, 0) = red, (255, 255, 0) = yellow, (255, 255, 255) = white, (0, 0, 0) = black.
→ [guide 00](guides/00-basics.md)

### rigid transform (Euclidean)
**In short:** only rotate and shift; shape and size stay exactly the same.
In 2D: `EuclideanTransform`. In 3D (Euler3D): 3 rotation angles + 3 shifts = 6 numbers.
→ [guide 12](guides/12-2d-transforms.md), [guide 13](guides/13-3d-registration.md)

### ROI (region of interest)
**In short:** a mask marking a small sample area, e.g. "this is blood", usually drawn by an expert.
Used to learn what a tissue looks like: `ct[blood_roi].mean()` and `.std()` give its typical HU and spread.
→ [guide 02](guides/02-ct-segmentation.md)

### rotation centre
**In short:** the point that stays still while the image turns.
Rotating around (cx, cy) = shift so (cx, cy) is at the origin, rotate, shift back. In skimage: `rotate(img, angle, center=(x, y))`; note it's (x, y), not (row, col).
→ [guide 12](guides/12-2d-transforms.md)

### row / column vs x / y
**In short:** images are indexed `img[row, col]`, but points are written `(x, y) = (col, row)`: the order is swapped.
The point (x=10, y=20) is `img[20, 10]`. Row 0 is at the **top**, so y grows downwards. Mixing these up is the most common mistake.
→ [guide 00](guides/00-basics.md)

---

## S

### scale (transform)
**In short:** the size factor of a transform: 2 = twice as big, 0.5 = half the size.
→ [guide 11](guides/11-landmark-registration.md), [guide 12](guides/12-2d-transforms.md)

### scale / standardise / normalise (a data column)
**In short:** divide each column by a measure of its spread, so big-number columns don't dominate.
"Standardise" usually = subtract the mean, then divide by the std (gives mean 0, std 1). Some questions divide by (max − min) instead. Read which one the question asks for.
→ [guide 05](guides/05-pca-table.md)

### segmentation
**In short:** your mask of the object you're looking for (e.g. an organ), made by threshold + clean-up.
Compare it with the ground truth using DICE.
→ [guide 02](guides/02-ct-segmentation.md)

### sensitivity (recall)
**In short:** of all the real ones, how many the system found.
`sensitivity = TP / (TP + FN)`. There were 20 tumours and it found 18 → sensitivity 0.9.
→ [guide 14](guides/14-metrics.md)

### sensor
**In short:** the chip behind the lens that records the image, split into pixels.
→ [guide 16](guides/16-frame-rate-camera.md)

### shape
**In short:** the size of an image array: `(rows, cols)` for gray, `(rows, cols, 3)` for RGB.
`img.shape` shows it. A 3D volume has 3 numbers too, so check which you have.
→ [guide 00](guides/00-basics.md)

### similarity transform
**In short:** shift + rotate + **scale**: the shape stays the same, but the size may change.
In skimage: `SimilarityTransform`. More flexible than rigid, less than affine.
→ [guide 11](guides/11-landmark-registration.md), [guide 12](guides/12-2d-transforms.md)

### softmax
**In short:** turns a list of scores into probabilities that add up to 1; bigger score → bigger probability.
LDA uses it to turn its class scores into posterior probabilities.
→ [guide 09](guides/09-lda.md)

### specificity
**In short:** of all the "no" cases, how many the system correctly said "no" to.
`specificity = TN / (TN + FP)`.
→ [guide 14](guides/14-metrics.md)

### SSD (sum of squared differences)
**In short:** how different two images (or point sets) are: square every difference and add them all up.
`np.sum((a - b) ** 2)`. 0 = identical. Convert to float first. On 0–255 photos the numbers get huge (millions), and that's normal.
→ [guide 06](guides/06-pca-images.md), [guide 11](guides/11-landmark-registration.md)

### standard deviation (std, σ)
**In short:** how spread out the values are around the mean.
Small σ = values close together; big σ = widely spread. Most values lie within μ ± 2σ. In code: `values.std()`. `np.std` divides by n, `np.cov` by n−1; if no answer matches, try the other.
→ [guide 02](guides/02-ct-segmentation.md), [guide 04](guides/04-pixel-classifiers.md)

### step size (γ, learning rate)
**In short:** how far gradient descent moves in each step: `x = x − γ · gradient`.
Too big → overshoots and zig-zags or blows up; too small → crawls.
→ [guide 08](guides/08-gradient-descent.md)

### structuring element
**In short:** the footprint (stencil) used in morphology. See [footprint](#footprint--structuring-element).

### subtract the mean (centre the data)
**In short:** make every column average 0 by subtracting its mean. Always the first step of PCA.
→ [guide 05](guides/05-pca-table.md)

### synthesize (an image)
**In short:** make a new, fake image from PCA: average image + (some amount) × a principal component.
"Average + 3·√(eigenvalue)·PC1" shows what an extreme version along PC1 looks like.
→ [guide 06](guides/06-pca-images.md)

---

## T

### threshold
**In short:** a cut-off value; pixels on one side become foreground, the rest background.
`gray > 0.6` (above), `gray < 0.6` (below), or between two values: `(img > 100) & (img < 250)`. Read carefully whether it's above or below, and whether the limits are included (`<` vs `<=`).
→ [guide 00](guides/00-basics.md), [guide 01](guides/01-pixelwise-filters-morphology.md)

### TP / FP / FN / TN
**In short:** the four ways a yes/no prediction can turn out.
TP (true positive) = said yes, was yes: a correct find. FP (false positive) = said yes, was no: a false alarm. FN (false negative) = said no, was yes: a miss. TN (true negative) = said no, was no: correctly ignored.
→ [guide 14](guides/14-metrics.md)

### total variation
**In short:** all the spread in the data together: the sum of the variances of every feature (= the sum of all eigenvalues).
"How much of the total variation do the first two components explain?" = [cumulative explained variance](#cumulative-explained-variance) at PC2: `pca.explained_variance_ratio_[:2].sum() * 100`. sklearn divides by the total of *all* the data, even with `n_components=6`, so the shares of the kept PCs can add up to less than 100%. Don't divide by their sum again.
→ [guide 05](guides/05-pca-table.md), [guide 06](guides/06-pca-images.md)

### training values
**In short:** example pixel values of a class, used to learn what that class looks like.
Picked with a mask: `img[mask]`. Their mean and std define the class in a classifier.
→ [guide 04](guides/04-pixel-classifiers.md)

### translation
**In short:** a shift: moving everything by the same amount in x and y.
→ [guide 11](guides/11-landmark-registration.md), [guide 12](guides/12-2d-transforms.md)

---

## U

### uint8
**In short:** whole numbers from 0 to 255, with no negatives: how photos are normally stored.
Subtracting can wrap around: 10 − 20 gives 246, not −10. Use `img.astype(float)` before arithmetic. `img_as_ubyte(...)` turns a 0–1 float image back into 0–255.
→ [guide 00](guides/00-basics.md)

---

## V

### variance
**In short:** how spread out **one** feature is: the average squared distance to its mean; std² (std squared).
A measure of spread, like std but in squared units. The diagonal of a covariance matrix holds the variances.
→ [guide 05](guides/05-pca-table.md)

### volume
**In short:** one 3D scan: a 3D array of voxels, e.g. shape `(slices, rows, cols)`.
→ [guide 13](guides/13-3d-registration.md)

### voxel
**In short:** a 3D pixel: one small cube of a volume.
→ [guide 13](guides/13-3d-registration.md)

---

## W

### warp
**In short:** apply a transform to a whole image, moving all its pixels.
`warp(img, tform.inverse)`. Note the inverse, because of backward mapping. Add `img_as_ubyte(...)` if the question wants 0–255 values.
→ [guide 11](guides/11-landmark-registration.md), [guide 12](guides/12-2d-transforms.md)

---

## X

### x / y
**In short:** point coordinates: x = column (left → right), y = row (top → bottom). See [row / column vs x / y](#row--column-vs-x--y).
