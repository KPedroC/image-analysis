"""Helpers for 02502/02503 exam questions.

Translate each step of a question 1:1 into a call. Section numbers match Notes/exam-overview.md.
Conventions: images are indexed img[row, col]; points/landmarks are (x, y) = (col, row).
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import ndimage
from scipy.stats import norm
from skimage import io, measure, color
from skimage.util import img_as_ubyte
from skimage.filters import threshold_otsu
from skimage.morphology import disk, ball, closing, opening, erosion, dilation
from skimage.transform import SimilarityTransform, EuclideanTransform, AffineTransform, warp


# ---------------------------------------------------------------- loading / looking

def load_rgb(path):
    """Load a colour image as RGB (drops a 4th alpha channel if there is one).

    Args:
        path: image file, e.g. "data/candy.jpg"

    Returns:
        array (rows, cols, 3), usually uint8 0–255.
    """
    img = io.imread(path)
    return img[..., :3] if img.ndim == 3 else img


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


def load_dicom(path):
    """Load one CT slice (.dcm).

    Args:
        path: DICOM file, e.g. "data/1-001.dcm"

    Returns:
        2D float array in Hounsfield units (air −1000, water 0, bone 400+).
    """
    import pydicom
    return pydicom.dcmread(path).pixel_array.astype(float)


def load_mask(path):
    """Load a mask / ROI image as True/False.

    Args:
        path: image file (black = background, anything non-zero = inside)

    Returns:
        2D bool array.
    """
    img = io.imread(path)
    return (img.max(axis=-1) if img.ndim == 3 else img) > 0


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

def stretch(img, new_min=0.0, new_max=1.0):
    """Linear histogram stretch: darkest pixel → new_min, brightest → new_max, the rest in a straight line.

    Args:
        img: gray image (any dtype)
        new_min, new_max: the new range from the question, e.g. 0.1 and 0.6, or 0 and 255

    Returns:
        float image.

    Example:
        stretch(gray, 0.1, 0.6)
    """
    img = img.astype(float)
    return (img - img.min()) / (img.max() - img.min()) * (new_max - new_min) + new_min


def otsu(img):
    """Otsu's automatic threshold (= skimage.filters.threshold_otsu).

    Args:
        img: gray image

    Returns:
        the threshold value. Foreground is then usually img > value.
    """
    return threshold_otsu(img)


def threshold(img, lo=None, hi=None):
    """Black/white image from one or two thresholds (strict: lo < img < hi).

    Args:
        img: gray image
        lo: keep pixels above this (None = no lower limit)
        hi: keep pixels below this (None = no upper limit)

    Returns:
        bool image, True = kept.

    Example:
        threshold(ct, lo=100, hi=250)
    """
    out = np.ones(img.shape, bool)
    if lo is not None:
        out &= img > lo
    if hi is not None:
        out &= img < hi
    return out


MORPH_OPS = {
    "close": closing,    # dilate, then erode: fills small holes and gaps
    "open": opening,     # erode, then dilate: removes small specks
    "erode": erosion,    # white shrinks
    "dilate": dilation,  # white grows
}


def morph(bin_img, *steps, op=None, radius=None):
    """Morphology with a disk (2D) or ball (3D) of the given radius.

    Args:
        bin_img: black/white image
        op: "close", "open", "erode" or "dilate"
        radius: radius of the disk/ball
        *steps: several (op, radius) pairs at once, run left to right (older style, still works)

    Returns:
        bool image.

    Example:
        b = morph(bin_img=b, op="close", radius=3)   # one step per call, in the question's order
        b = morph(bin_img=b, op="erode", radius=6)
        morph(b, ("close", 3), ("erode", 6))         # same, older style
    """
    if op is not None:
        if radius is None:
            raise ValueError("morph needs radius= together with op=")
        steps = (*steps, (op, radius))
    out = bin_img.astype(bool)
    for step_op, step_radius in steps:
        if step_op not in MORPH_OPS:
            raise ValueError(f"unknown operation {step_op!r}; use one of {list(MORPH_OPS)}")
        footprint = disk(step_radius) if out.ndim == 2 else ball(step_radius)
        out = MORPH_OPS[step_op](out, footprint).astype(bool)
    return out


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


def dice(a, b):
    """DICE score = 2·|A and B| / (|A| + |B|). 1 = identical, 0 = no overlap.

    Args:
        a, b: two masks of the same size (e.g. your segmentation and the ground truth)
    """
    a, b = a.astype(bool), b.astype(bool)
    return 2 * np.sum(a & b) / (a.sum() + b.sum())


# ---------------------------------------------------------------- 4. pixel classifiers

def class_stats(**classes):
    """Mean and std of each class (np.std, ddof=0).

    Args:
        **classes: name=values, e.g. class_stats(liver=ct[liver_roi], kidney=ct[kidney_roi])

    Returns:
        {name: (mean, std)}; also prints them.
    """
    out = {name: (np.mean(v), np.std(v)) for name, v in classes.items()}
    for name, (m, s) in out.items():
        print(f"{name}: mean={m:.3f} std={s:.3f} n={len(classes[name])}")
    return out


def min_dist_thresholds(*class_values):
    """Minimum distance classifier: thresholds halfway between neighbouring class means.

    Args:
        *class_values: the pixel values of each class, in any order

    Returns:
        thresholds (sorted), one fewer than the number of classes.
    """
    means = np.sort([np.mean(v) for v in class_values])
    return (means[:-1] + means[1:]) / 2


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


def param_classify(img, *class_values):
    """Give every pixel the class with the highest Gaussian probability.

    Args:
        img: gray image
        *class_values: the training values of each class

    Returns:
        label image, 0 = first class given, 1 = second, …
    """
    pdfs = [norm.pdf(img, np.mean(v), np.std(v)) for v in class_values]
    return np.argmax(pdfs, axis=0)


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


def n_components_for(cum, fraction):
    """How many PCs are needed to explain at least `fraction` of the variance.

    Args:
        cum: cumulative explained variance (pca_table(...)["cum"])
        fraction: e.g. 0.97 for 97 %
    """
    return int(np.argmax(np.asarray(cum) >= fraction) + 1)


# ---------------------------------------------------------------- 6. PCA on images

def image_matrix(images):
    """Stack images into one data matrix for PCA (one image per row).

    Args:
        images: list of file paths or image arrays, all the same size

    Returns:
        (X, shape); X is n × (number of pixels), float in the original scale; shape = one image's shape.
    """
    arrs = [io.imread(i) if isinstance(i, str) else i for i in images]
    return np.array([a.astype(float).ravel() for a in arrs]), arrs[0].shape


def image_pca(X, n_components):
    """PCA on images with sklearn.

    Args:
        X: from image_matrix
        n_components: how many PCs to keep

    Returns:
        (pca, mean, proj)
            pca: fitted sklearn PCA (pca.components_[0] = PC1, reshape to the image shape to view it)
            mean: the average image as a flat row
            proj: each image's coordinates in PCA space (rows = images, column 0 = PC1)
    """
    from sklearn.decomposition import PCA
    pca = PCA(n_components=n_components).fit(X)
    print("explained %:", np.round(pca.explained_variance_ratio_ * 100, 2))
    return pca, X.mean(axis=0), pca.transform(X)


def ssd(a, b):
    """Sum of squared differences between two images or vectors. 0 = identical.

    Args:
        a, b: arrays of the same size
    """
    return np.sum((np.asarray(a, float) - np.asarray(b, float)) ** 2)


def nearest(points, query, components=None):
    """Index of the row in `points` closest to `query` (Euclidean distance).

    Args:
        points: one row per item, e.g. proj from image_pca
        query: one item, e.g. a new image's projection
        components: optional list of columns to compare on, e.g. [0] = only PC1
    """
    points, query = np.atleast_2d(points), np.ravel(query)
    if components is not None:
        points, query = points[:, components], query[components]
    return int(np.argmin(np.linalg.norm(points - query, axis=1)))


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

def landmark_ssd(a, b):
    """Landmark alignment error F = sum of squared distances between matching points.

    Args:
        a, b: (x, y) points, same order in both (point i matches point i)
    """
    return np.sum((np.asarray(a, float) - np.asarray(b, float)) ** 2)


def optimal_translation(src, dst):
    """Translation that best moves src onto dst: mean(dst) − mean(src).

    Args:
        src, dst: (x, y) points, same order in both

    Returns:
        (tx, ty)
    """
    return np.mean(dst, axis=0) - np.mean(src, axis=0)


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
    print(f"F before={landmark_ssd(src, dst):.2f} after={landmark_ssd(tform(src), dst):.2f}")
    if kind != "affine":
        print(f"rotation={np.degrees(tform.rotation):.3f} deg translation={tform.translation}"
              + (f" scale={tform.scale:.4f}" if kind == "similarity" else ""))
    return tform


def warp_ubyte(img, tform):
    """Warp an image with a fitted transform, as the exams do, and convert to uint8 0–255.

    Args:
        img: the moving image
        tform: from fit_transform (src = moving, dst = fixed)
    """
    return img_as_ubyte(warp(img, tform.inverse))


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


def hough_rho(x, y, theta_deg):
    """Hough line distance ρ = x·cos θ + y·sin θ.

    Args:
        x, y: point (x = col, y = row)
        theta_deg: angle θ in degrees
    """
    t = np.radians(theta_deg)
    return x * np.cos(t) + y * np.sin(t)


# ---------------------------------------------------------------- 16. frame rate

def system_fps(width, height, bytes_per_pixel=3, megabytes_per_second=None, processing_ms=None, camera_fps=None):
    """Frame rate of a camera + computer system = the slower of transfer and processing.

    Args:
        width, height: image size in pixels (order doesn't matter)
        bytes_per_pixel: 3 for RGB (1 byte per channel), 1 for gray
        megabytes_per_second: connection speed in megabytes per second (1 MB = 10⁶ bytes)
        processing_ms: time to analyse one image, in milliseconds
        camera_fps: instead of bandwidth: the camera's fps (then also prints the needed bandwidth)

    Returns:
        system fps; also prints both fps values.

    Example:
        system_fps(2400, 1200, bytes_per_pixel=3, megabytes_per_second=35, processing_ms=130)   # use keywords
    """
    frame_bytes = width * height * bytes_per_pixel
    fps = {}
    if megabytes_per_second is not None:
        fps["transfer"] = megabytes_per_second * 1e6 / frame_bytes
    if camera_fps is not None:
        fps["transfer"] = camera_fps
        print(f"bandwidth = {camera_fps * frame_bytes / 1e6:.2f} MB/s")
    if processing_ms is not None:
        fps["processing"] = 1000 / processing_ms
    print(fps, "→ system fps =", min(fps.values()))
    return min(fps.values())


# ---------------------------------------------------------------- 13. 3D (SimpleITK)

def rotation_matrix(pitch, roll, yaw, deg=True):
    """4×4 rotation matrix as in lecture09: R = Rx @ Ry @ Rz.

    Args:
        pitch: rotation about x
        roll: rotation about y
        yaw: rotation about z
        deg: True = angles in degrees, False = radians
    """
    if deg:
        pitch, roll, yaw = np.radians([pitch, roll, yaw])
    Rx = np.array([[1, 0, 0, 0], [0, np.cos(pitch), -np.sin(pitch), 0], [0, np.sin(pitch), np.cos(pitch), 0], [0, 0, 0, 1]])
    Ry = np.array([[np.cos(roll), 0, np.sin(roll), 0], [0, 1, 0, 0], [-np.sin(roll), 0, np.cos(roll), 0], [0, 0, 0, 1]])
    Rz = np.array([[np.cos(yaw), -np.sin(yaw), 0, 0], [np.sin(yaw), np.cos(yaw), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    return Rx @ Ry @ Rz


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
