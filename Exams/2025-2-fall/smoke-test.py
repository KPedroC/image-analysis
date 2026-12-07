"""Fall 2025 exam (02503) solved with exam_helpers. Usage: python smoke-test.py [data_dir] [--plot]
Each line prints: our value | answer from the official key."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from exam_helpers import *  # noqa: E402,F403

D = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
PLOT = "--plot" in sys.argv
if not PLOT:
    plt.show = lambda *a, **k: plt.close("all")


def check(name, value, expected):
    print(f"{name:<40} {value!s:<30} | key: {expected}")


# ---- Candy sorting ------------------------------------------------------------
rgb = io.imread(f"{D}/candy/candy.jpg")[..., :3]
gray = load_gray(f"{D}/candy/candy.jpg")
fg = gray < 0.6
check("candy: foreground pixels (<0.6)", fg.sum(), "550.000–600.000")
check("candy: Otsu threshold", round(threshold_otsu(gray), 3), "0.40–0.50")

clean = erosion(closing(fg, footprint=disk(3)), footprint=disk(6))
lab, df = blob_table(clean, rgb=rgb)
check("candy: BLOBs after cleaning", len(df), "35–40")
check("candy: 0.75 quantile of mean B", round(np.quantile(df["mean_B"], 0.75), 2), "65–75")

feats = df[["mean_R", "mean_G", "mean_B", "std_R", "std_G", "std_B", "area", "perimeter", "circularity"]].values
p = pca_table(feats, scale="std")
check("candy: PCA first 3 explain %", round(p["cum"][2] * 100, 2), "80–85")
# Visual questions (PCA scatter, |PC1|>1.5 & |PC2|>2 BLOBs, furthest pair): plot p["proj"][:, :2] with --plot

# ---- Change detection on CT ---------------------------------------------------
train = [pydicom.dcmread(f"{D}/ct/1-0{i}.dcm").pixel_array.astype(float) for i in range(20, 31)]
test = pydicom.dcmread(f"{D}/ct/1-040.dcm").pixel_array.astype(float)
bg = update_background(train, alpha=0.85)
check("ct: max of background", round(bg.max(), 1), "1400–1600")
check("ct: |test - bg| > 400 pixels", int((np.abs(test - bg) > 400).sum()), "8000–9000")
bg_bin, test_bin = bg > 400, test > 400
check("ct: DICE(bg>400, test>400)", round(2 * (bg_bin & test_bin).sum() / (bg_bin.sum() + test_bin.sum()), 3), "0.20–0.30")
_, ov = blob_table(bg_bin & test_bin)
check("ct: largest overlap BLOB area", int(ov["area"].max()), "300–400")

# ---- Candy quality control ----------------------------------------------------
mm = io.imread(f"{D}/candy/mm.jpg")[..., :3]
mm_gray = load_gray(f"{D}/candy/mm.jpg")
mm_bin = erosion(closing(mm_gray < 0.65, footprint=disk(3)), footprint=disk(1))
mm_lab, mm_df = blob_table(mm_bin)
check("mm: BLOBs", len(mm_df), "140–150")
cand_bin, cand = keep_blobs(mm_lab, mm_df, area=(100, None), circularity=(0.7, None))
check("mm: candy candidates", len(cand), "40–45")
center = np.array(mm_gray.shape) / 2
dist = np.linalg.norm(cand[["row", "col"]].values - center, axis=1)
check("mm: centre distance mean / std", f"{dist.mean():.1f} / {dist.std():.1f}", "410–430 / 150–160")
crops = []
for r, c in cand[["row", "col"]].values.astype(int):
    crop = mm[r - 50:r + 50, c - 50:c + 50]
    if crop.shape[:2] == (100, 100):
        crops.append(crop)
X = np.array([c.astype(float).ravel() for c in crops])   # one flattened crop per row
shape = crops[0].shape
show(X.mean(axis=0).reshape(shape).astype(np.uint8), titles=["average candy crop (key: brown)"])
i, j = furthest_pair(X)
show(crops[i], crops[j], titles=["largest SSD pair", "(key: yellow and dark brown)"])

# ---- Tiger --------------------------------------------------------------------
tiger = load_gray(f"{D}/tiger/Tiger.png")
roi = io.imread(f"{D}/tiger/ROI_Tiger.png")
c1, c2 = tiger[roi == 90].astype(float), tiger[roi == 165].astype(float)
print(f"stripes: mean={c1.mean():.2f} std={c1.std():.2f} | other: mean={c2.mean():.2f} std={c2.std():.2f}")
show(norm.pdf(tiger, c1.mean(), c1.std()) > norm.pdf(tiger, c2.mean(), c2.std()), titles=["parametric: class 1 (stripes) white"])
X_lda = np.r_[c1, c2][:, None]
y_lda = np.r_[np.zeros(len(c1)), np.ones(len(c2))]
W = lda_fit(X_lda, y_lda)
post = lda_posterior(W, np.array([[tiger[347, 247]]]))
check("tiger: LDA P(class 1) at (347, 247)", round(post[0, 0], 3), "0.70–0.87")

# ---- 3D volumes: NCC in overlap -----------------------------------------------
import SimpleITK as sitk  # noqa: E402
A = sitk.GetArrayFromImage(sitk.ReadImage(f"{D}/volumes/volA.nii")).astype(float)
B = sitk.GetArrayFromImage(sitk.ReadImage(f"{D}/volumes/volB.nii")).astype(float)
overlap = (A != 0) & (B != 0)
check("volumes: NCC in degrees (no mean sub.)", round(ncc(A, B, mask=overlap, subtract_mean=False, degrees=True), 2), "21–40")

# ---- Dynamic programming on fundus -------------------------------------------
fundus = io.imread(f"{D}/fundus/Eye_Fundus_1.png")
acc = dp_accumulator(fundus, zero_border_cols=True)
check("fundus: total cost at column 46", acc[-1, 46], "2100–2599")

# ---- Gradient descent on distance map ----------------------------------------
obj = io.imread(f"{D}/gradient/MergedObjects.png").astype("uint8")
dist_map = -ndimage.distance_transform_edt(obj)
g_r, g_c = ndimage.prewitt(dist_map, axis=0), ndimage.prewitt(dist_map, axis=1)
hist, _ = gradient_descent_on_map(g_r, g_c, (104, 22), step=0.12, n_iter=1)
check("gradient: p(1) from (104, 22), step 0.12", tuple(int(v) for v in hist[1]), "(104, 22)")
hist, D_steps = gradient_descent_on_map(g_r, g_c, (243, 167), step=0.35, n_iter=40)
check("gradient: D after 40 iterations", round(D_steps[-1], 3), "1.35–1.45")
