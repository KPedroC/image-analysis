"""Helpers for 02502/02503 exam questions.

Translate each step of a question 1:1 into a call. Section numbers match Notes/exam-overview.md.
Conventions: images are indexed img[row, col]; points/landmarks are (x, y) = (col, row).

A helper exists only where it saves several steps or hides a trap (sorting, x/y swaps, 1-based
coordinates). If one library call or numpy line does the job, use that call directly: the imports
below make the common ones available through `from exam_helpers import *`, e.g.
    pydicom.dcmread(p).pixel_array.astype(float)              # CT slice in HU
    io.imread(p) > 0                                          # ROI / mask file as True/False
    rescale_intensity(img.astype(float), out_range=(lo, hi))  # linear histogram stretch
    threshold_otsu(gray)                                      # Otsu threshold
    (img > lo) & (img < hi)                                   # threshold with two limits
    closing(binary, footprint=disk(3))                        # morphology: erosion / dilation / opening / closing
    np.sum((a - b) ** 2)                                      # SSD (images or landmarks)
    PCA(n_components=5).fit(X)                                # PCA on images (sklearn)
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import ndimage
from scipy.stats import norm
from skimage import io, measure, color
from skimage.util import img_as_ubyte
import pydicom
from skimage.exposure import rescale_intensity
from skimage.filters import threshold_otsu, prewitt, prewitt_h, prewitt_v, sobel, gaussian, median
from skimage.morphology import disk, ball, footprint_rectangle, erosion, dilation, opening, closing
from skimage.transform import SimilarityTransform, EuclideanTransform, AffineTransform, warp
from sklearn.decomposition import PCA


# ---------------------------------------------------------------- loading / looking

def load_gray(path):
    """Load an image as one gray channel.

    Args:
        path: image file

    Returns:
        colour file → color.rgb2gray result, float 0–1
        gray file (also gray saved as 3 equal channels) → raw values unchanged, often uint8 0–255
    """
    img = io.imread(path)
    if img.ndim == 3:
        rgb = img[..., :3]
        if np.array_equal(rgb[..., 0], rgb[..., 1]) and np.array_equal(rgb[..., 0], rgb[..., 2]):
            print(f"{path}: gray stored as RGB → returning one channel unchanged ({rgb.dtype})")
            return rgb[..., 0]
        return color.rgb2gray(rgb)
    return img


def quick_look(img, title=""):
    """Print shape, dtype, min, max, mean and show the image. Run on every new input.

    Args:
        img: any 2D/3D image array
        title: text shown above the image
    """
    print(f"{title} shape={img.shape} dtype={img.dtype} min={img.min():.4g} max={img.max():.4g} mean={img.mean():.4g}")
    show(img, titles=[title])


def show(*imgs, titles=None, cmap="gray"):
    """Show one or more images side by side.

    Args:
        *imgs: the images, e.g. show(a, b, c)
        titles: list of titles, one per image
        cmap: colour map for 2D images ("gray" by default)
    """
    fig, axes = plt.subplots(1, len(imgs), figsize=(5 * len(imgs), 5), squeeze=False)
    for i, (ax, im) in enumerate(zip(axes[0], imgs)):
        ax.imshow(im, cmap=cmap)
        ax.set_title(titles[i] if titles else "")
        ax.axis("off")
    plt.show()


# ---------------------------------------------------------------- 1. pixelwise / morphology

# ---------------------------------------------------------------- 2. CT segmentation

def dice(a, b):
    """DICE overlap of two True/False masks: 2·|A∩B| / (|A| + |B|). 1 = perfect, 0 = no overlap.

    Args:
        a, b: masks of the same shape, e.g. your segmentation and the ground truth

    Returns:
        float between 0 and 1
    """
    a, b = np.asarray(a, bool), np.asarray(b, bool)
    return 2 * (a & b).sum() / (a.sum() + b.sum())


# ---------------------------------------------------------------- 3. BLOB analysis

def blob_table(bin_img, rgb=None, intensity=None):
    """Find BLOBs (connected white regions) and measure each one.

    Circularity = 2√(πA)/P: 1 for a circle, lower for other shapes.

    Args:
        bin_img: black/white image
        rgb: optional colour image → adds mean/std of R, G, B per BLOB
        intensity: optional gray image → adds mean/std per BLOB

    Returns:
        (label_img, df)
            label_img: 0 = background, 1..N = BLOB number
            df: one row per BLOB: label, area, perimeter, row, col (centroid), circularity [, mean/std]
    """
    label_img = measure.label(bin_img)
    rows = []
    for p in measure.regionprops(label_img):
        r, c = p.centroid
        row = {"label": p.label, "area": p.area, "perimeter": p.perimeter, "row": r, "col": c}
        row["circularity"] = 2 * np.sqrt(np.pi * p.area) / p.perimeter if p.perimeter > 0 else np.nan
        pix = label_img == p.label
        if rgb is not None:
            vals = rgb[pix].astype(float)
            for i, ch in enumerate("RGB"):
                row[f"mean_{ch}"] = vals[:, i].mean()
                row[f"std_{ch}"] = vals[:, i].std()
        if intensity is not None:
            row["mean"] = intensity[pix].mean()
            row["std"] = intensity[pix].std()
        rows.append(row)
    df = pd.DataFrame(rows, columns=None if rows else ["label", "area", "perimeter", "row", "col", "circularity"])
    print(f"BLOBs: {len(df)}")
    return label_img, df


def keep_blobs(label_img, df, area=None, perimeter=None, circularity=None):
    """Keep only the BLOBs whose measures lie inside the given limits (strict lo < value < hi).

    Args:
        label_img, df: the output of blob_table
        area, perimeter, circularity: (lo, hi) per measure; None for an open side, e.g. area=(1000, None)

    Returns:
        (bool image of the kept BLOBs, df of the kept rows)
    """
    keep = np.ones(len(df), bool)
    for col, bounds in (("area", area), ("perimeter", perimeter), ("circularity", circularity)):
        if bounds is None:
            continue
        lo, hi = bounds
        if lo is not None:
            keep &= df[col].values > lo
        if hi is not None:
            keep &= df[col].values < hi
    kept = df[keep]
    print(f"BLOBs kept: {len(kept)} of {len(df)}")
    return np.isin(label_img, kept["label"].values), kept


# ---------------------------------------------------------------- 4. pixel classifiers

def gauss_thresholds(*class_values, step=0.01):
    """Parametric (Gaussian) classifier: where the most likely class changes.

    Args:
        *class_values: the pixel values of each class, in any order
        step: resolution of the search between the means

    Returns:
        thresholds (sorted), one between each pair of neighbouring classes.
    """
    params = sorted((np.mean(v), np.std(v)) for v in class_values)
    out = []
    for (m1, s1), (m2, s2) in zip(params[:-1], params[1:]):
        r = np.arange(m1, m2, step)
        flip = np.where(np.diff(norm.pdf(r, m1, s1) > norm.pdf(r, m2, s2)))[0]
        out.append(r[flip[0]] if len(flip) else np.nan)
    return np.array(out)


# ---------------------------------------------------------------- 9. LDA

def lda_fit(X, y):
    """Train LDA (same as the course's lecture06b/data/LDA.py).

    Args:
        X: training data, n rows (samples) × m columns (features)
        y: class label of each row

    Returns:
        W, k rows (one per class) × (m + 1); column 0 is the constant, the rest the weights.
        Use with lda_posterior.
    """
    n, m = X.shape
    labels = np.unique(y)
    k = len(labels)
    means = np.zeros((k, m))
    pooled = np.zeros((m, m))
    counts = np.zeros(k)
    for i, lab in enumerate(labels):
        group = np.squeeze(y == lab)
        counts[i] = group.sum()
        means[i] = X[group].mean(axis=0)
        pooled += (counts[i] - 1) / (n - k) * np.cov(X[group], rowvar=False).reshape(m, m)
    W = np.zeros((k, m + 1))
    inv = np.linalg.inv(pooled)
    for i in range(k):
        temp = means[i] @ inv
        W[i, 0] = -0.5 * temp @ means[i] + np.log(counts[i] / n)
        W[i, 1:] = temp
    return W


def lda_posterior(W, X):
    """Probability of each class for each sample.

    Args:
        W: from lda_fit
        X: samples, n × m (same features as in training)

    Returns:
        n × k array; each row sums to 1. Highest column = predicted class (in sorted label order).
    """
    Y = np.c_[np.ones(len(X)), X] @ W.T
    Y -= Y.max(axis=1, keepdims=True)
    return np.exp(Y) / np.exp(Y).sum(axis=1, keepdims=True)


def lda_two_class(mu1, mu2, cov, x):
    """Pen-and-paper LDA for 2 classes with equal priors.

    Args:
        mu1, mu2: mean vector of class 1 and class 2
        cov: the shared (pooled) covariance matrix Σ
        x: the point to classify

    Returns:
        (y, class); y = x·w − c with w = Σ⁻¹(μ2 − μ1). y > 0 → class 2, else class 1.
    """
    mu1, mu2, x = map(np.asarray, (mu1, mu2, x))
    w = np.linalg.inv(np.asarray(cov)) @ (mu2 - mu1)
    c = 0.5 * (mu1 + mu2) @ w
    y = x @ w - c
    return y, 2 if y > 0 else 1


# ---------------------------------------------------------------- 5. PCA on a data table

def pca_table(x, scale="std", ddof=0):
    """PCA on a data table: centre, scale, covariance, eigenvectors, projection.

    Args:
        x: table, rows = observations (e.g. wines), columns = measurements
        scale: "std" (divide by std), "minmax" (divide by max − min) or None (only subtract the mean)
        ddof: std with 1/n (0, numpy default) or 1/(n−1) (1, pandas default)

    Returns:
        dict
            data: the centred/scaled table
            cov: covariance matrix
            vals, vecs: eigenvalues (largest first) and eigenvectors (columns = PC1, PC2, …)
            expl, cum: explained variance per PC and cumulative, as fractions
            proj: data projected on the PCs (rows = observations, column 0 = PC1)
    """
    x = np.asarray(x, float)
    data = x - x.mean(axis=0)
    if scale == "std":
        data = data / x.std(axis=0, ddof=ddof)
    elif scale == "minmax":
        data = data / (x.max(axis=0) - x.min(axis=0))
    cov = np.cov(data.T)
    vals, vecs = np.linalg.eig(cov)
    order = np.argsort(vals)[::-1]
    vals, vecs = vals[order].real, vecs[:, order].real
    expl = vals / vals.sum()
    res = {"data": data, "cov": cov, "vals": vals, "vecs": vecs, "expl": expl, "cum": np.cumsum(expl), "proj": data @ vecs}
    print("explained %:", np.round(expl * 100, 2))
    print("cumulative %:", np.round(res["cum"] * 100, 2))
    return res


# ---------------------------------------------------------------- 6. PCA on images

def furthest_pair(points):
    """Indices (i, j) of the two rows furthest apart (Euclidean distance).

    Args:
        points: one row per item, e.g. proj[:, :2] for the first 2 PCs
    """
    from scipy.spatial.distance import pdist, squareform
    d = squareform(pdist(np.atleast_2d(points)))
    i, j = np.unravel_index(np.argmax(d), d.shape)
    return int(i), int(j)


# ---------------------------------------------------------------- 7. change detection

def update_background(frames, alpha, bg=None):
    """Running background: bg = alpha·bg + (1 − alpha)·frame, for each frame in turn.

    Args:
        frames: list of images, oldest first
        alpha: weight of the old background, e.g. 0.95
        bg: starting background; None = use frames[0] as start

    Returns:
        the final background (float).
    """
    frames = list(frames)
    if bg is None:
        bg, frames = frames[0].astype(float), frames[1:]
    for f in frames:
        bg = alpha * bg + (1 - alpha) * f
    return bg


# ---------------------------------------------------------------- 11/12. landmarks and 2D transforms

def fit_transform(src, dst, kind="similarity"):
    """Fit a transform that moves the src points onto the dst points.

    Args:
        src, dst: (x, y) points, same order in both (src = moving image, dst = fixed image)
        kind: "euclidean" (rotate + move), "similarity" (+ scale) or "affine" (+ shear)

    Returns:
        skimage transform; prints rotation, translation, scale and F before/after.
    """
    cls = {"similarity": SimilarityTransform, "euclidean": EuclideanTransform, "affine": AffineTransform}[kind]
    src, dst = np.asarray(src, float), np.asarray(dst, float)
    tform = cls.from_estimate(src, dst) if hasattr(cls, "from_estimate") else cls()
    if not hasattr(cls, "from_estimate"):
        tform.estimate(src, dst)
    print(f"F before={np.sum((src - dst) ** 2):.2f} after={np.sum((tform(src) - dst) ** 2):.2f}")
    if kind != "affine":
        print(f"rotation={np.degrees(tform.rotation):.3f} deg translation={tform.translation}"
              + (f" scale={tform.scale:.4f}" if kind == "similarity" else ""))
    return tform


def landmarks_from_label_image(label_img):
    """Landmarks from a label image: the centre of each label 1..N.

    Args:
        label_img: 0 = background, 1..N = one landmark region each

    Returns:
        N × 2 array of (x, y) = (col, row), in label order.
    """
    labels = [l for l in np.unique(label_img) if l != 0]
    com = ndimage.center_of_mass(np.ones_like(label_img), label_img, labels)
    return np.array([(c, r) for r, c in com])


def T2(tx, ty):
    """3×3 translation matrix.

    Args:
        tx: move in x (columns)
        ty: move in y (rows)
    """
    return np.array([[1, 0, tx], [0, 1, ty], [0, 0, 1]], float)


def R2(deg):
    """3×3 rotation matrix.

    Args:
        deg: angle in degrees. Positive = counter-clockwise with y up, which looks clockwise
            on an image (y points down). Flip the sign if the question's convention differs.
    """
    a = np.radians(deg)
    return np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])


def S2(sx, sy=None):
    """3×3 scaling matrix.

    Args:
        sx: scale in x
        sy: scale in y (None = same as sx)
    """
    return np.diag([sx, sx if sy is None else sy, 1.0])


def apply_h(M, pts_xy):
    """Apply a 3×3 matrix to points.

    Args:
        M: 3×3 matrix, e.g. T2(10, 0) @ R2(30) (rightmost acts first)
        pts_xy: list of (x, y) points

    Returns:
        N × 2 array of transformed (x, y).
    """
    pts = np.c_[np.asarray(pts_xy, float), np.ones(len(pts_xy))]
    return (M @ pts.T).T[:, :2]


def sample_bilinear(img, pts_xy):
    """Pixel values at non-integer positions (bilinear interpolation).

    Args:
        img: gray image
        pts_xy: list of (x, y) points, x = col, y = row
    """
    pts = np.asarray(pts_xy, float)
    return ndimage.map_coordinates(img.astype(float), [pts[:, 1], pts[:, 0]], order=1)


# ---------------------------------------------------------------- 14. metrics

def metrics(TP=None, FP=None, FN=None, TN=None):
    """Detection scores from the 4 counts. Give the counts you have; only computable scores are returned.

    Args:
        TP: true positives (found, and really there)
        FP: false positives (found, but not really there)
        FN: false negatives (missed)
        TN: true negatives (correctly not found)

    Returns:
        dict with sensitivity, precision, specificity, accuracy.
    """
    out = {}
    if TP is not None and FN is not None:
        out["sensitivity"] = TP / (TP + FN)
    if TP is not None and FP is not None:
        out["precision"] = TP / (TP + FP)
    if TN is not None and FP is not None:
        out["specificity"] = TN / (TN + FP)
    if None not in (TP, FP, FN, TN):
        out["accuracy"] = (TP + TN) / (TP + FP + FN + TN)
    print(out)
    return out


# ---------------------------------------------------------------- 10. NCC

def ncc(a, b, mask=None, subtract_mean=True, degrees=False):
    """Normalised correlation between two images: 1 = same pattern, 0 = unrelated.

    Args:
        a, b: images (or vectors) of the same size
        mask: optional bool image; only pixels where it is True are used
        subtract_mean: False = course slides (plain cosine Σab / √(Σa²Σb²)); True = Elastix eq. 2.6
        degrees: True = return the angle arccos(ncc) in degrees instead
    """
    a, b = np.asarray(a, float), np.asarray(b, float)
    if mask is not None:
        a, b = a[mask], b[mask]
    a, b = a.ravel(), b.ravel()
    if subtract_mean:
        a, b = a - a.mean(), b - b.mean()
    value = np.sum(a * b) / np.sqrt(np.sum(a * a) * np.sum(b * b))
    return np.degrees(np.arccos(np.clip(value, -1, 1))) if degrees else value


# ---------------------------------------------------------------- 8. gradient descent

def numeric_grad(f, h=1e-6):
    """Make a gradient function from a cost function (numerically, if deriving by hand is risky).

    Args:
        f: cost function taking an array, e.g. lambda x: x[0]**2 + x[0]*x[1] + 3*x[1]**2
        h: small step for the finite difference

    Returns:
        function grad(x) → array of partial derivatives.
    """
    def grad(x):
        x = np.asarray(x, float)
        return np.array([(f(x + h * e) - f(x - h * e)) / (2 * h) for e in np.eye(len(x))])
    return grad


def gradient_descent(grad, x0, step, n_iter=100, cost=None, stop_below=None):
    """Gradient descent: x_new = x − step · grad(x). Prints every iteration.

    Args:
        grad: gradient function (by hand, or numeric_grad(cost))
        x0: start point, e.g. [1, 1]
        step: step size / learning rate γ
        n_iter: maximum number of iterations
        cost: optional cost function, to print the cost and to stop early
        stop_below: stop when cost < this value (needs cost)

    Returns:
        array of positions, row 0 = start.
    """
    x = np.asarray(x0, float)
    hist = [x]
    for i in range(1, n_iter + 1):
        x = x - step * grad(x)
        hist.append(x)
        c = cost(x) if cost else None
        print(f"iter {i}: x={np.round(x, 5)}" + (f" cost={c:.5f}" if c is not None else ""))
        if stop_below is not None and c is not None and c < stop_below:
            print(f"cost below {stop_below} after {i} iterations")
            break
    return np.array(hist)


def gradient_descent_on_map(grad_row, grad_col, start, step, n_iter):
    """Gradient descent on gradient images, rounding down to whole pixels each step (2025-2 style).

    Args:
        grad_row, grad_col: gradient images in the row and column direction
        start: start position (row, col)
        step: step size
        n_iter: number of iterations

    Returns:
        (positions, D); D = distance between each pair of consecutive positions.
    """
    p = np.asarray(start, int)
    hist = [p]
    for _ in range(n_iter):
        r, c = p
        p = np.floor(p - step * np.array([grad_row[r, c], grad_col[r, c]])).astype(int)
        hist.append(p)
    hist = np.array(hist)
    return hist, np.linalg.norm(np.diff(hist, axis=0), axis=1)


# ---------------------------------------------------------------- 17. dynamic programming / Hough

def dp_accumulator(cost, zero_border_cols=False):
    """Dynamic programming, top → bottom: each pixel adds the smallest of the 3 pixels above it.

    Args:
        cost: cost image
        zero_border_cols: True = first/last column set to 0 and never used (2025-2 variant)

    Returns:
        accumulator image; acc[-1].min() = cost of the cheapest path.
    """
    acc = np.asarray(cost, float).copy()
    rows, cols = acc.shape
    c_range = range(1, cols - 1) if zero_border_cols else range(cols)
    if zero_border_cols:
        acc[:, 0] = acc[:, -1] = 0
    for r in range(1, rows):
        for c in c_range:
            lo, hi = max(c - 1, 0), min(c + 2, cols)
            if zero_border_cols:
                lo, hi = max(c - 1, 1), min(c + 2, cols - 1)
            acc[r, c] += acc[r - 1, lo:hi].min()
    return acc


def dp_path(acc, zero_border_cols=False):
    """Walk back up from the cheapest pixel in the last row to find the path.

    Args:
        acc: from dp_accumulator
        zero_border_cols: same value as given to dp_accumulator

    Returns:
        list with the path's column for each row, top to bottom.
    """
    rows, cols = acc.shape
    first, last = (1, cols - 1) if zero_border_cols else (0, cols)
    path = [first + int(np.argmin(acc[-1, first:last]))]
    for r in range(rows - 2, -1, -1):
        c = path[-1]
        lo, hi = max(c - 1, first), min(c + 2, last)
        path.append(lo + int(np.argmin(acc[r, lo:hi])))
    return path[::-1]


# ---------------------------------------------------------------- 16. frame rate

# ---------------------------------------------------------------- 13. 3D (SimpleITK)

def rotation_matrix(pitch, roll, yaw, deg=True):
    """Build the matrix that turns a 3D volume by three angles (same as lecture09 / the course scripts).

    The three angles, each a turn around one axis:
        pitch = around the x-axis  (nodding "yes")
        roll  = around the y-axis  (tilting the head to the side)
        yaw   = around the z-axis  (shaking "no")
    Use 0 for an angle the question doesn't mention.

    Order: the volume is turned by yaw first, then roll, then pitch.
    So "yaw 10° followed by pitch −30°" is rotation_matrix(pitch=-30, roll=0, yaw=10).

    Args:
        pitch: angle around x
        roll: angle around y
        yaw: angle around z
        deg: True = the angles are in degrees (as in the exam text), False = radians

    Returns:
        4×4 matrix (rotation in the top-left 3×3, the rest is for shifts and stays empty).
        SimpleITK wants only the 3×3 part: rotation_matrix(...)[:3, :3]

    Example:
        R = rotation_matrix(pitch=-30, roll=0, yaw=10)[:3, :3]
        transform = sitk.AffineTransform(3)
        transform.SetMatrix(R.T.flatten())   # transposed, as the course scripts do
    """
    # 1. degrees → radians (np.cos and np.sin want radians)
    if deg:
        pitch = np.radians(pitch)
        roll = np.radians(roll)
        yaw = np.radians(yaw)

    # 2. one matrix per axis; the axis it turns around keeps its 1 and its 0s
    turn_around_x = np.array([[1, 0, 0, 0],
                              [0, np.cos(pitch), -np.sin(pitch), 0],
                              [0, np.sin(pitch), np.cos(pitch), 0],
                              [0, 0, 0, 1]])
    turn_around_y = np.array([[np.cos(roll), 0, np.sin(roll), 0],
                              [0, 1, 0, 0],
                              [-np.sin(roll), 0, np.cos(roll), 0],
                              [0, 0, 0, 1]])
    turn_around_z = np.array([[np.cos(yaw), -np.sin(yaw), 0, 0],
                              [np.sin(yaw), np.cos(yaw), 0, 0],
                              [0, 0, 1, 0],
                              [0, 0, 0, 1]])

    # 3. combine: read right to left → z (yaw) first, then y (roll), then x (pitch)
    return turn_around_x @ turn_around_y @ turn_around_z


def imshow_orthogonal_view(sitk_image, origin=None, title=None):
    """Show a 3D volume as axial, coronal and sagittal slices (same as lecture09).

    Args:
        sitk_image: SimpleITK image (e.g. sitk.ReadImage("data/vol.nii"))
        origin: [z, y, x] index where the slices cross; None = the centre
        title: text above the figure
    """
    import SimpleITK as sitk
    data = sitk.GetArrayFromImage(sitk_image).astype(float)
    if origin is None:
        origin = np.array(data.shape) // 2
    data = img_as_ubyte(np.clip(data / data.max(), 0, 1))
    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    axes[0].imshow(data[origin[0], ::-1, ::-1], cmap="gray"); axes[0].set_title("Axial")
    axes[1].imshow(data[::-1, origin[1], ::-1], cmap="gray"); axes[1].set_title("Coronal")
    axes[2].imshow(data[::-1, ::-1, origin[2]], cmap="gray"); axes[2].set_title("Sagittal")
    [ax.set_axis_off() for ax in axes]
    if title:
        fig.suptitle(title)
    plt.show()
