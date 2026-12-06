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
    img = io.imread(path)
    return img[..., :3] if img.ndim == 3 else img


def load_gray(path):
    """RGB → rgb2gray (float 0–1). Already-gray images are returned unchanged (often uint8 0–255),
    also when stored as 3 identical channels."""
    img = io.imread(path)
    if img.ndim == 3:
        rgb = img[..., :3]
        if np.array_equal(rgb[..., 0], rgb[..., 1]) and np.array_equal(rgb[..., 0], rgb[..., 2]):
            print(f"{path}: gray stored as RGB → returning one channel unchanged ({rgb.dtype})")
            return rgb[..., 0]
        return color.rgb2gray(rgb)
    return img


def load_dicom(path):
    """Pixel values as float (course data is already in Hounsfield units)."""
    import pydicom
    return pydicom.dcmread(path).pixel_array.astype(float)


def load_mask(path):
    img = io.imread(path)
    return (img.max(axis=-1) if img.ndim == 3 else img) > 0


def quick_look(img, title=""):
    """Print the basics and show the image. Run this first on every new input."""
    print(f"{title} shape={img.shape} dtype={img.dtype} min={img.min():.4g} max={img.max():.4g} mean={img.mean():.4g}")
    show(img, titles=[title])


def show(*imgs, titles=None, cmap="gray"):
    fig, axes = plt.subplots(1, len(imgs), figsize=(5 * len(imgs), 5), squeeze=False)
    for i, (ax, im) in enumerate(zip(axes[0], imgs)):
        ax.imshow(im, cmap=cmap)
        ax.set_title(titles[i] if titles else "")
        ax.axis("off")
    plt.show()


# ---------------------------------------------------------------- 1. pixelwise / morphology

def stretch(img, vmin=0.0, vmax=1.0):
    """Linear gray-scale stretch so the image min → vmin and max → vmax."""
    img = img.astype(float)
    return (img - img.min()) / (img.max() - img.min()) * (vmax - vmin) + vmin


def otsu(img):
    return threshold_otsu(img)


def threshold(img, lo=None, hi=None):
    """Foreground where lo < img < hi (strict). Give only one side for a single threshold."""
    out = np.ones(img.shape, bool)
    if lo is not None:
        out &= img > lo
    if hi is not None:
        out &= img < hi
    return out


def morph(bin_img, *steps):
    """morph(b, ("close", 3), ("erode", 6)). Uses disk in 2D, ball in 3D."""
    ops = {"close": closing, "open": opening, "erode": erosion, "dilate": dilation}
    out = bin_img.astype(bool)
    for op, radius in steps:
        footprint = disk(radius) if out.ndim == 2 else ball(radius)
        out = ops[op](out, footprint).astype(bool)
    return out


# ---------------------------------------------------------------- 3. BLOB analysis

def blob_table(bin_img, rgb=None, intensity=None):
    """Label BLOBs and return (label_img, DataFrame) with area, perimeter, circularity, centroid (row, col).
    rgb / intensity: add per-BLOB mean and std of those pixel values."""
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
    """Keep BLOBs with lo < value < hi for each given (lo, hi); use None for an open side.
    Returns (binary image, filtered DataFrame)."""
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
    a, b = a.astype(bool), b.astype(bool)
    return 2 * np.sum(a & b) / (a.sum() + b.sum())


# ---------------------------------------------------------------- 4. pixel classifiers

def class_stats(**classes):
    """class_stats(liver=vals1, kidney=vals2) → {name: (mean, std)} (np.std, ddof=0)."""
    out = {name: (np.mean(v), np.std(v)) for name, v in classes.items()}
    for name, (m, s) in out.items():
        print(f"{name}: mean={m:.3f} std={s:.3f} n={len(classes[name])}")
    return out


def min_dist_thresholds(*class_values):
    """Thresholds between neighbouring class means (sorted)."""
    means = np.sort([np.mean(v) for v in class_values])
    return (means[:-1] + means[1:]) / 2


def gauss_thresholds(*class_values, step=0.01):
    """Parametric classifier: points where the most probable Gaussian changes between consecutive class means."""
    params = sorted((np.mean(v), np.std(v)) for v in class_values)
    out = []
    for (m1, s1), (m2, s2) in zip(params[:-1], params[1:]):
        r = np.arange(m1, m2, step)
        flip = np.where(np.diff(norm.pdf(r, m1, s1) > norm.pdf(r, m2, s2)))[0]
        out.append(r[flip[0]] if len(flip) else np.nan)
    return np.array(out)


def param_classify(img, *class_values):
    """Label image (0, 1, …, in the order the classes are given) by the highest Gaussian pdf."""
    pdfs = [norm.pdf(img, np.mean(v), np.std(v)) for v in class_values]
    return np.argmax(pdfs, axis=0)


# ---------------------------------------------------------------- 9. LDA

def lda_fit(X, y):
    """Course LDA (lecture06b/data/LDA.py). Returns W (k × (m+1)), first column is the constant."""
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
    """Posterior probabilities (n × k) for samples X (n × m)."""
    Y = np.c_[np.ones(len(X)), X] @ W.T
    Y -= Y.max(axis=1, keepdims=True)
    return np.exp(Y) / np.exp(Y).sum(axis=1, keepdims=True)


def lda_two_class(mu1, mu2, cov, x):
    """Pen-and-paper LDA, equal priors: y = x·w − c, w = Σ⁻¹(μ2 − μ1). y > 0 → class 2."""
    mu1, mu2, x = map(np.asarray, (mu1, mu2, x))
    w = np.linalg.inv(np.asarray(cov)) @ (mu2 - mu1)
    c = 0.5 * (mu1 + mu2) @ w
    y = x @ w - c
    return y, 2 if y > 0 else 1


# ---------------------------------------------------------------- 5. PCA on a data table

def pca_table(x, scale="std", ddof=0):
    """scale: "std" (divide by std), "minmax" (divide by max−min) or None. Covariance via np.cov, eig sorted.
    Returns dict with data, cov, vals, vecs (columns), expl, cum, proj (rows = observations)."""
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
    """How many components are needed to explain at least `fraction` (e.g. 0.97)."""
    return int(np.argmax(np.asarray(cum) >= fraction) + 1)


# ---------------------------------------------------------------- 6. PCA on images

def image_matrix(images):
    """List of image arrays or paths → (X: n × pixels float in original scale, image shape)."""
    arrs = [io.imread(i) if isinstance(i, str) else i for i in images]
    return np.array([a.astype(float).ravel() for a in arrs]), arrs[0].shape


def image_pca(X, n_components):
    from sklearn.decomposition import PCA
    pca = PCA(n_components=n_components).fit(X)
    print("explained %:", np.round(pca.explained_variance_ratio_ * 100, 2))
    return pca, X.mean(axis=0), pca.transform(X)


def ssd(a, b):
    return np.sum((np.asarray(a, float) - np.asarray(b, float)) ** 2)


def nearest(points, query, components=None):
    """Index of the row in `points` closest to `query` (optionally using only some components, e.g. [1])."""
    points, query = np.atleast_2d(points), np.ravel(query)
    if components is not None:
        points, query = points[:, components], query[components]
    return int(np.argmin(np.linalg.norm(points - query, axis=1)))


def furthest_pair(points):
    """Indices (i, j) of the two rows furthest apart."""
    from scipy.spatial.distance import pdist, squareform
    d = squareform(pdist(np.atleast_2d(points)))
    i, j = np.unravel_index(np.argmax(d), d.shape)
    return int(i), int(j)


# ---------------------------------------------------------------- 7. change detection

def update_background(frames, alpha, bg=None):
    """bg = alpha * bg + (1 - alpha) * frame for each frame. Starts from frames[0] if bg is None."""
    frames = list(frames)
    if bg is None:
        bg, frames = frames[0].astype(float), frames[1:]
    for f in frames:
        bg = alpha * bg + (1 - alpha) * f
    return bg


# ---------------------------------------------------------------- 11/12. landmarks and 2D transforms

def landmark_ssd(a, b):
    return np.sum((np.asarray(a, float) - np.asarray(b, float)) ** 2)


def optimal_translation(src, dst):
    return np.mean(dst, axis=0) - np.mean(src, axis=0)


def fit_transform(src, dst, kind="similarity"):
    """Estimate src → dst. kind: similarity | euclidean | affine. Prints scale/rotation/translation and F before/after."""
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
    """warp with tform.inverse (as the exams ask) and convert to bytes."""
    return img_as_ubyte(warp(img, tform.inverse))


def landmarks_from_label_image(label_img):
    """Centre of mass of each label 1..N → array of (x, y) in label order."""
    labels = [l for l in np.unique(label_img) if l != 0]
    com = ndimage.center_of_mass(np.ones_like(label_img), label_img, labels)
    return np.array([(c, r) for r, c in com])


def T2(tx, ty):
    return np.array([[1, 0, tx], [0, 1, ty], [0, 0, 1]], float)


def R2(deg):
    """Counter-clockwise in a y-up system (looks clockwise on an image with y down). Flip the sign if needed."""
    a = np.radians(deg)
    return np.array([[np.cos(a), -np.sin(a), 0], [np.sin(a), np.cos(a), 0], [0, 0, 1]])


def S2(sx, sy=None):
    return np.diag([sx, sx if sy is None else sy, 1.0])


def apply_h(M, pts_xy):
    """Apply a 3×3 homogeneous matrix to (x, y) points."""
    pts = np.c_[np.asarray(pts_xy, float), np.ones(len(pts_xy))]
    return (M @ pts.T).T[:, :2]


def sample_bilinear(img, pts_xy):
    """Bilinear values of img at (x, y) points."""
    pts = np.asarray(pts_xy, float)
    return ndimage.map_coordinates(img.astype(float), [pts[:, 1], pts[:, 0]], order=1)


# ---------------------------------------------------------------- 14. metrics

def metrics(TP=None, FP=None, FN=None, TN=None):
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
    """Normalised correlation. subtract_mean=False: plain cosine Σab / √(Σa²Σb²) (course slides).
    subtract_mean=True: Elastix eq. 2.6.
    degrees=True returns arccos(ncc) in degrees."""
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
    """Gradient function from a cost function (central differences), if deriving by hand is risky."""
    def grad(x):
        x = np.asarray(x, float)
        return np.array([(f(x + h * e) - f(x - h * e)) / (2 * h) for e in np.eye(len(x))])
    return grad


def gradient_descent(grad, x0, step, n_iter=100, cost=None, stop_below=None):
    """x(n+1) = x(n) − step * grad(x(n)). Prints each iteration. Returns array of positions (row 0 = start)."""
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


def gradient_descent_on_map(g_r, g_c, p0, step, n_iter):
    """Descent on gradient images; position (r, c) is floored to integers each step (2025-2 style).
    Returns positions and the Euclidean distance D between consecutive positions."""
    p = np.asarray(p0, int)
    hist = [p]
    for _ in range(n_iter):
        r, c = p
        p = np.floor(p - step * np.array([g_r[r, c], g_c[r, c]])).astype(int)
        hist.append(p)
    hist = np.array(hist)
    return hist, np.linalg.norm(np.diff(hist, axis=0), axis=1)


# ---------------------------------------------------------------- 17. dynamic programming / Hough

def dp_accumulator(cost, zero_border_cols=False):
    """Accumulated cost top → bottom; each pixel adds the min of its 3 upper neighbours.
    zero_border_cols: first/last column are set to 0 and skipped (2025-2 variant)."""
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
    """Backtrack the minimal path from the last row. Returns column index per row.
    zero_border_cols: never use the first/last column (match dp_accumulator)."""
    rows, cols = acc.shape
    first, last = (1, cols - 1) if zero_border_cols else (0, cols)
    path = [first + int(np.argmin(acc[-1, first:last]))]
    for r in range(rows - 2, -1, -1):
        c = path[-1]
        lo, hi = max(c - 1, first), min(c + 2, last)
        path.append(lo + int(np.argmin(acc[r, lo:hi])))
    return path[::-1]


def hough_rho(x, y, theta_deg):
    t = np.radians(theta_deg)
    return x * np.cos(t) + y * np.sin(t)


# ---------------------------------------------------------------- 16. frame rate

def system_fps(width, height, bytes_per_pixel=3, bandwidth_MBps=None, proc_ms=None, transfer_fps=None):
    """Max fps = min(transfer fps, processing fps). MB = 1e6 bytes."""
    frame_bytes = width * height * bytes_per_pixel
    fps = {}
    if bandwidth_MBps is not None:
        fps["transfer"] = bandwidth_MBps * 1e6 / frame_bytes
    if transfer_fps is not None:
        fps["transfer"] = transfer_fps
        print(f"bandwidth = {transfer_fps * frame_bytes / 1e6:.2f} MB/s")
    if proc_ms is not None:
        fps["processing"] = 1000 / proc_ms
    print(fps, "→ system fps =", min(fps.values()))
    return min(fps.values())


# ---------------------------------------------------------------- 13. 3D (SimpleITK)

def rotation_matrix(pitch, roll, yaw, deg=True):
    """4×4 homogeneous rotation as in lecture09: pitch about x, roll about y, yaw about z (R = Rx @ Ry @ Rz)."""
    if deg:
        pitch, roll, yaw = np.radians([pitch, roll, yaw])
    Rx = np.array([[1, 0, 0, 0], [0, np.cos(pitch), -np.sin(pitch), 0], [0, np.sin(pitch), np.cos(pitch), 0], [0, 0, 0, 1]])
    Ry = np.array([[np.cos(roll), 0, np.sin(roll), 0], [0, 1, 0, 0], [-np.sin(roll), 0, np.cos(roll), 0], [0, 0, 0, 1]])
    Rz = np.array([[np.cos(yaw), -np.sin(yaw), 0, 0], [np.sin(yaw), np.cos(yaw), 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]])
    return Rx @ Ry @ Rz


def imshow_orthogonal_view(sitk_image, origin=None, title=None):
    """Axial / coronal / sagittal views (same as lecture09). origin = [z, y, x] array index."""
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
