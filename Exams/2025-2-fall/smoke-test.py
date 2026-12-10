"""Fall 2025 exam (02503) solved with plain library code + the course's LDA. Usage: python smoke-test.py [data_dir] [--plot]
Each line prints: our value | answer from the official key. pytest runs it (tests/test_course_functions.py)."""
import os
import sys

import numpy as np
import matplotlib.pyplot as plt
import pydicom
import SimpleITK as sitk
from scipy import ndimage
from scipy.stats import norm
from scipy.spatial.distance import pdist, squareform
from skimage import io, color, measure
from skimage.filters import threshold_otsu
from skimage.morphology import disk, closing, erosion

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from course_functions import LDA  # noqa: E402

D = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
PLOT = "--plot" in sys.argv
if not PLOT:
    plt.show = lambda *a, **k: plt.close("all")


def check(name, value, expected):
    print(f"{name:<40} {value!s:<30} | key: {expected}")


def show(*imgs, titles):
    fig, axes = plt.subplots(1, len(imgs), figsize=(5 * len(imgs), 5), squeeze=False)
    for ax, im, title in zip(axes[0], imgs, titles):
        ax.imshow(im, cmap="gray"); ax.set_title(title); ax.axis("off")
    plt.show()


# ---- Candy sorting ------------------------------------------------------------
rgb = io.imread(f"{D}/candy/candy.jpg")[..., :3]
gray = color.rgb2gray(rgb)                                   # colour photo → gray 0–1
fg = gray < 0.6
check("candy: foreground pixels (<0.6)", fg.sum(), "550.000–600.000")
check("candy: Otsu threshold", round(threshold_otsu(gray), 3), "0.40–0.50")

clean = erosion(closing(fg, footprint=disk(3)), footprint=disk(6))
lab = measure.label(clean)
props = measure.regionprops(lab)
check("candy: BLOBs after cleaning", len(props), "35–40")
feats = []                                                   # one row per BLOB
for p in props:
    pix = rgb[lab == p.label].astype(float)                  # the BLOB's pixels, n × (R, G, B)
    circularity = 2 * np.sqrt(np.pi * p.area) / p.perimeter  # exam formula: 1 = circle
    feats.append([*pix.mean(axis=0), *pix.std(axis=0), p.area, p.perimeter, circularity])
feats = np.array(feats)          # columns: mean R, G, B · std R, G, B · area · perimeter · circularity
check("candy: 0.75 quantile of mean B", round(np.quantile(feats[:, 2], 0.75), 2), "65–75")

feats_scaled = (feats - feats.mean(axis=0)) / feats.std(axis=0)
eigenvalues = np.sort(np.linalg.eigvalsh(np.cov(feats_scaled.T)))[::-1]   # biggest first
check("candy: PCA first 3 explain %", round(eigenvalues[:3].sum() / eigenvalues.sum() * 100, 2), "80–85")

# ---- Change detection on CT ---------------------------------------------------
train = [pydicom.dcmread(f"{D}/ct/1-0{i}.dcm").pixel_array.astype(float) for i in range(20, 31)]
test = pydicom.dcmread(f"{D}/ct/1-040.dcm").pixel_array.astype(float)
bg = train[0].copy()
for frame in train[1:]:
    bg = 0.85 * bg + 0.15 * frame
check("ct: max of background", round(bg.max(), 1), "1400–1600")
check("ct: |test - bg| > 400 pixels", int((np.abs(test - bg) > 400).sum()), "8000–9000")
bg_bin, test_bin = bg > 400, test > 400
check("ct: DICE(bg>400, test>400)", round(2 * (bg_bin & test_bin).sum() / (bg_bin.sum() + test_bin.sum()), 3), "0.20–0.30")
overlap_areas = [p.area for p in measure.regionprops(measure.label(bg_bin & test_bin))]
check("ct: largest overlap BLOB area", int(max(overlap_areas)), "300–400")

# ---- Candy quality control ----------------------------------------------------
mm = io.imread(f"{D}/candy/mm.jpg")[..., :3]
mm_gray = color.rgb2gray(mm)
mm_bin = erosion(closing(mm_gray < 0.65, footprint=disk(3)), footprint=disk(1))
mm_props = measure.regionprops(measure.label(mm_bin))
check("mm: BLOBs", len(mm_props), "140–150")
cand = [p for p in mm_props if p.area > 100 and 2 * np.sqrt(np.pi * p.area) / p.perimeter > 0.7]
check("mm: candy candidates", len(cand), "40–45")
center = np.array(mm_gray.shape) / 2                          # (row, col), like p.centroid
dist = np.array([np.linalg.norm(np.array(p.centroid) - center) for p in cand])
check("mm: centre distance mean / std", f"{dist.mean():.1f} / {dist.std():.1f}", "410–430 / 150–160")
crops = []
for p in cand:
    r, c = np.array(p.centroid).astype(int)
    crop = mm[r - 50:r + 50, c - 50:c + 50]
    if crop.shape[:2] == (100, 100):
        crops.append(crop)
X = np.array([c.astype(float).ravel() for c in crops])        # one flattened crop per row
shape = crops[0].shape
show(X.mean(axis=0).reshape(shape).astype(np.uint8), titles=["average candy crop (key: brown)"])
distances = squareform(pdist(X))
i, j = np.unravel_index(np.argmax(distances), distances.shape)
show(crops[i], crops[j], titles=["largest SSD pair", "(key: yellow and dark brown)"])

# ---- Tiger --------------------------------------------------------------------
tiger = io.imread(f"{D}/tiger/Tiger.png")                     # gray file, 0–255
roi = io.imread(f"{D}/tiger/ROI_Tiger.png")
c1, c2 = tiger[roi == 90].astype(float), tiger[roi == 165].astype(float)
print(f"stripes: mean={c1.mean():.2f} std={c1.std():.2f} | other: mean={c2.mean():.2f} std={c2.std():.2f}")
show(norm.pdf(tiger, c1.mean(), c1.std()) > norm.pdf(tiger, c2.mean(), c2.std()), titles=["parametric: class 1 (stripes) white"])
W = LDA(np.r_[c1, c2][:, None], np.r_[np.zeros(len(c1)), np.ones(len(c2))])
Y = np.c_[1, tiger[347, 247]] @ W.T                           # y_k = w_k0 + w_k · x
Y = Y - Y.max(axis=1, keepdims=True)
post = np.exp(Y) / np.exp(Y).sum(axis=1, keepdims=True)
check("tiger: LDA P(class 1) at (347, 247)", round(post[0, 0], 3), "0.70–0.87")

# ---- 3D volumes: NCC in overlap -----------------------------------------------
A = sitk.GetArrayFromImage(sitk.ReadImage(f"{D}/volumes/volA.nii")).astype(float)
B = sitk.GetArrayFromImage(sitk.ReadImage(f"{D}/volumes/volB.nii")).astype(float)
overlap = (A != 0) & (B != 0)
a, b = A[overlap], B[overlap]                                 # no mean subtraction (formula in the question)
ncc = np.sum(a * b) / np.sqrt(np.sum(a ** 2) * np.sum(b ** 2))
check("volumes: NCC in degrees (no mean sub.)", round(np.degrees(np.arccos(ncc)), 2), "21–40")

# ---- Dynamic programming on fundus -------------------------------------------
acc = io.imread(f"{D}/fundus/Eye_Fundus_1.png").astype(float)
n_rows, n_cols = acc.shape
acc[:, 0] = acc[:, -1] = 0                                    # first/last column zeroed and never used
for r in range(1, n_rows):
    for c in range(1, n_cols - 1):
        left, right = max(c - 1, 1), min(c + 1, n_cols - 2)
        acc[r, c] += acc[r - 1, left:right + 1].min()
check("fundus: total cost at column 46", acc[-1, 46], "2100–2599")

# ---- Gradient descent on distance map ----------------------------------------
obj = io.imread(f"{D}/gradient/MergedObjects.png").astype("uint8")
dist_map = -ndimage.distance_transform_edt(obj)
g_r, g_c = ndimage.prewitt(dist_map, axis=0), ndimage.prewitt(dist_map, axis=1)


def descend(start, step, n_iter):
    """Positions (row, col), rounded down to whole pixels after each step."""
    positions = [np.array(start)]
    for _ in range(n_iter):
        r, c = positions[-1]
        positions.append(np.floor(positions[-1] - step * np.array([g_r[r, c], g_c[r, c]])).astype(int))
    return np.array(positions)


positions = descend((104, 22), step=0.12, n_iter=1)
check("gradient: p(1) from (104, 22), step 0.12", tuple(int(v) for v in positions[1]), "(104, 22)")
positions = descend((243, 167), step=0.35, n_iter=40)
check("gradient: D after 40 iterations", round(np.linalg.norm(positions[-1] - positions[-2]), 3), "1.35–1.45")
