"""Hand-checkable cases for exam_helpers, plus the 2025-2 smoke test against the official key.
Run from the repo root: pytest"""
import os
import re
import subprocess
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import numpy as np  # noqa: E402
import pytest  # noqa: E402
from pytest import approx  # noqa: E402
from skimage import io  # noqa: E402

from exam_helpers import *  # noqa: E402,F403

REPO = Path(__file__).resolve().parent.parent


# ---------------------------------------------------------------- loading

def test_load_gray_keeps_gray_stored_as_rgb(tmp_path):
    gray = np.array([[0, 100], [200, 255]], np.uint8)
    path = tmp_path / "gray.png"
    io.imsave(path, np.dstack([gray] * 3), check_contrast=False)
    out = load_gray(str(path))
    assert out.dtype == np.uint8
    assert np.array_equal(out, gray)


# ---------------------------------------------------------------- pixelwise / morphology

def test_stretch():
    assert stretch(np.array([2, 4, 6])) == approx([0, 0.5, 1])
    assert stretch(np.array([2, 4, 6]), 10, 20) == approx([10, 15, 20])


def test_threshold_is_strict():
    img = np.array([1, 2, 3])
    assert threshold(img, lo=1, hi=3).tolist() == [False, True, False]
    assert threshold(img, lo=1).tolist() == [False, True, True]


def test_morph_dilate_then_erode():
    img = np.zeros((7, 7), bool)
    img[3, 3] = True
    dilated = morph(img, ("dilate", 1))
    assert dilated.sum() == 5  # disk(1) is a plus
    assert np.array_equal(morph(dilated, ("erode", 1)), img)


def test_morph_op_radius_keywords():
    img = np.zeros((7, 7), bool)
    img[3, 3] = True
    assert np.array_equal(morph(bin_img=img, op="dilate", radius=1), morph(img, ("dilate", 1)))
    with pytest.raises(ValueError, match="unknown operation 'dilation'"):
        morph(bin_img=img, op="dilation", radius=1)
    with pytest.raises(ValueError, match="radius="):
        morph(bin_img=img, op="dilate")


# ---------------------------------------------------------------- BLOBs

def two_squares():
    img = np.zeros((10, 10), bool)
    img[1:3, 1:3] = True  # area 4
    img[5:8, 5:8] = True  # area 9
    return img


def test_blob_table_and_keep_blobs():
    lab, df = blob_table(two_squares())
    assert sorted(df["area"]) == [4, 9]
    big = df.loc[df["area"] == 9].iloc[0]
    assert (big["row"], big["col"]) == (6, 6)
    kept_img, kept = keep_blobs(lab, df, area=(5, None))
    assert len(kept) == 1 and kept_img.sum() == 9


def test_dice():
    assert dice(np.array([1, 1, 0, 0]), np.array([1, 0, 1, 0])) == 0.5


# ---------------------------------------------------------------- pixel classifiers

def test_thresholds_symmetric_classes():
    a, b = [0, 2], [10, 12]  # means 1 and 11, equal std
    assert min_dist_thresholds(a, b) == approx([6])
    assert gauss_thresholds(a, b) == approx([6], abs=0.02)
    assert param_classify(np.array([5.0, 7.0]), a, b).tolist() == [0, 1]


# ---------------------------------------------------------------- LDA

def test_lda_two_class_by_hand():
    # w = Σ⁻¹(μ2 − μ1) = [3, 2], c = ½(μ1 + μ2)·w = 91, y = 69 + 10 − 91
    y, cls = lda_two_class(mu1=[24, 3], mu2=[30, 7], cov=[[2, 0], [0, 2]], x=[23, 5])
    assert y == approx(-12) and cls == 1


def test_lda_posterior_halfway_is_even():
    X = np.array([[0], [1], [2], [4], [5], [6]], float)
    y = np.array([0, 0, 0, 1, 1, 1])
    W = lda_fit(X, y)
    assert lda_posterior(W, np.array([[3.0]]))[0] == approx([0.5, 0.5])
    assert lda_posterior(W, np.array([[0.0]]))[0, 0] > 0.9


# ---------------------------------------------------------------- PCA

def test_pca_points_on_a_line():
    x = np.array([[1, 2], [2, 4], [3, 6]], float)
    p = pca_table(x, scale=None)
    assert p["expl"] == approx([1, 0], abs=1e-12)
    assert abs(p["vecs"][:, 0]) == approx(np.array([1, 2]) / np.sqrt(5))


def test_n_components_for():
    assert n_components_for([0.5, 0.9, 1.0], 0.9) == 2
    assert n_components_for([0.5, 0.9, 1.0], 0.91) == 3


def test_nearest_and_furthest_pair():
    pts = np.array([[0, 0], [1, 3], [10, 0]])
    assert nearest(pts, [9, 0]) == 2
    assert nearest(pts, [9, 4], components=[1]) == 1
    assert furthest_pair(pts) == (0, 2)


# ---------------------------------------------------------------- change detection

def test_update_background():
    frames = [np.array(0.0), np.array(10.0), np.array(10.0)]
    assert update_background(frames[:2], alpha=0.5) == approx(5)
    assert update_background(frames, alpha=0.5) == approx(7.5)


# ---------------------------------------------------------------- landmarks / 2D transforms

def test_fit_transform_recovers_similarity():
    src = np.array([[0, 0], [1, 0], [1, 1], [0, 1]], float)
    true = SimilarityTransform(scale=2, rotation=np.pi / 2, translation=(3, 4))
    tform = fit_transform(src, true(src), "similarity")
    assert tform.scale == approx(2)
    assert tform.rotation == approx(np.pi / 2)
    assert tform.translation == approx([3, 4])


def test_optimal_translation():
    assert optimal_translation([[0, 0], [2, 2]], [[1, 3], [3, 5]]) == approx([1, 3])


def test_landmarks_from_label_image_are_xy():
    lab = np.zeros((5, 5), int)
    lab[1, 3] = 1  # row 1, col 3
    lab[4, 0] = 2
    assert landmarks_from_label_image(lab).tolist() == [[3, 1], [0, 4]]


def test_matrix_composition_rightmost_first():
    # (1, 0) → translate (5, 5) → (6, 5) → rotate 90° → (−5, 6)
    assert apply_h(R2(90) @ T2(5, 5), [[1, 0]]) == approx(np.array([[-5, 6]]))
    assert apply_h(S2(2, 3), [[1, 1]]) == approx(np.array([[2, 3]]))


def test_sample_bilinear_uses_xy():
    img = np.array([[0, 10], [20, 30]])
    assert sample_bilinear(img, [[1, 0], [0.5, 0.5]]) == approx([10, 15])


# ---------------------------------------------------------------- metrics / NCC

def test_metrics():
    m = metrics(TP=18, FP=7, FN=4, TN=71)
    assert m["sensitivity"] == approx(18 / 22)
    assert m["precision"] == approx(18 / 25)
    assert m["specificity"] == approx(71 / 78)
    assert m["accuracy"] == approx(0.89)


def test_ncc():
    a = np.array([1.0, 2.0, 4.0])
    assert ncc(a, 2 * a + 3) == approx(1)
    assert ncc([1, 0], [0, 1], subtract_mean=False) == approx(0)
    assert ncc([1, 0], [0, 1], subtract_mean=False, degrees=True) == approx(90)


# ---------------------------------------------------------------- gradient descent

def test_numeric_grad():
    grad = numeric_grad(lambda x: x[0] ** 2 + 3 * x[1] ** 2)
    assert grad([1, 1]) == approx([2, 6])


def test_gradient_descent_halves_each_step():
    hist = gradient_descent(lambda x: 2 * x, [4], step=0.25, n_iter=2)
    assert hist[:, 0] == approx([4, 2, 1])


def test_gradient_descent_on_map():
    g_r, g_c = np.ones((10, 10)), np.zeros((10, 10))
    hist, D = gradient_descent_on_map(g_r, g_c, (5, 5), step=2, n_iter=1)
    assert hist[1].tolist() == [3, 5] and D == approx([2])


# ---------------------------------------------------------------- dynamic programming / Hough

DP_COST = np.array([[1, 9, 1, 9], [9, 1, 9, 9], [9, 9, 1, 9]], float)


def test_dp_accumulator_and_path():
    acc = dp_accumulator(DP_COST)
    assert acc[-1].tolist() == [11, 11, 3, 19]
    assert dp_path(acc) == [0, 1, 2]


def test_dp_zero_border_cols_never_uses_borders():
    acc = dp_accumulator(DP_COST, zero_border_cols=True)
    assert acc[-1].tolist() == [0, 11, 3, 0]
    assert dp_path(acc, zero_border_cols=True) == [2, 1, 2]


def test_hough_rho():
    assert hough_rho(3, 7, 0) == approx(3)
    assert hough_rho(3, 7, 90) == approx(7)


# ---------------------------------------------------------------- frame rate / 3D

def test_system_fps_takes_slowest():
    assert system_fps(1000, 1000, bytes_per_pixel=1, megabytes_per_second=30, processing_ms=50) == approx(20)
    assert system_fps(1000, 1000, bytes_per_pixel=1, megabytes_per_second=10, processing_ms=50) == approx(10)


def test_rotation_matrix_pitch_rotates_y_to_z():
    R = rotation_matrix(90, 0, 0)
    assert R @ [0, 1, 0, 1] == approx([0, 0, 1, 1])
    assert R[:3, :3] @ R[:3, :3].T == approx(np.eye(3))


# ---------------------------------------------------------------- smoke test vs official key

SMOKE = REPO / "Exams" / "2025-2-fall" / "smoke-test.py"


def numbers(text, thousands_dot=False):
    if thousands_dot:  # the key writes 550.000 for 550000
        text = re.sub(r"(\d{3})\.(\d{3})(?!\d)", r"\1\2", text)
    return [float(n) for n in re.findall(r"-?\d+(?:\.\d+)?", text)]


def in_key(value, key):
    """key is "lo–hi", an exact value like "(104, 22)", or several joined by " / "."""
    for v, k in zip(value.split(" / "), key.split(" / ")):
        if "–" in k:
            lo, hi = numbers(k, thousands_dot=True)
            if not lo <= numbers(v)[0] <= hi:
                return False
        elif numbers(v) != numbers(k):
            return False
    return True


@pytest.mark.skipif(not (SMOKE.parent / "data").exists(), reason="2025-2 data missing")
def test_smoke_2025_2_fall():
    env = {**os.environ, "PYTHONIOENCODING": "utf-8"}  # Windows pipes default to cp1252
    out = subprocess.run([sys.executable, str(SMOKE)], capture_output=True, text=True, encoding="utf-8",
                         cwd=REPO, env=env, timeout=600)
    assert out.returncode == 0, out.stderr
    rows = [line for line in out.stdout.splitlines() if "| key:" in line]
    assert len(rows) == 17
    wrong = []
    for line in rows:
        left, key = line.split("| key:")
        name, value = left[:40].strip(), left[40:].strip()
        if not in_key(value, key.strip()):
            wrong.append(f"{name}: {value} (key {key.strip()})")
    assert not wrong, "\n".join(wrong)
