"""Checks for course_functions.py (the course's own functions) and the 2025-2 smoke test against the official key.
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
import SimpleITK as sitk  # noqa: E402
from pytest import approx  # noqa: E402
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis  # noqa: E402

from course_functions import (  # noqa: E402
    LDA, show_comparison, plot_comparison, read_landmark_file, create_u_byte_image_from_vector,
    imshow_orthogonal_view, overlay_slices, composite2affine,
)

REPO = Path(__file__).resolve().parent.parent


def posterior(W, X):
    """Softmax of the LDA scores, as the guides do it."""
    Y = np.c_[np.ones(len(X)), X] @ W.T
    Y = Y - Y.max(axis=1, keepdims=True)
    return np.exp(Y) / np.exp(Y).sum(axis=1, keepdims=True)


def test_lda_close_to_sklearn():
    rng = np.random.default_rng(0)
    X = np.r_[rng.normal([0, 0], 1, (40, 2)), rng.normal([3, 1], 1, (60, 2))]
    y = np.r_[np.zeros(40), np.ones(60)]
    W = LDA(X, y)
    assert W.shape == (2, 3)                 # one row per class: [constant, w1, w2]
    sk = LinearDiscriminantAnalysis().fit(X, y)
    # not identical: the course pools the covariance with n − k, sklearn with n → differs in the 3rd decimal
    assert posterior(W, X[:5]) == approx(sk.predict_proba(X[:5]), abs=0.01)


def test_lda_one_feature_halfway_is_even():
    X = np.array([[0.0], [2.0], [10.0], [12.0]])
    W = LDA(X, np.array([0, 0, 1, 1]))
    assert posterior(W, np.array([[6.0]]))[0] == approx([0.5, 0.5])


def test_read_landmark_file_gives_three_xy():
    lm = read_landmark_file(str(REPO / "Exercises" / "lecture08" / "data" / "ModelCat.jpg.cat"))
    assert lm.shape == (3, 2)


def test_create_u_byte_image_from_vector_stretches():
    out = create_u_byte_image_from_vector(np.array([2.0, 4, 6, 8]), 2, 2, 1)
    assert out.dtype == np.uint8 and out.shape == (2, 2, 1)
    assert out.min() == 0 and out.max() == 255


def test_composite2affine_combines_in_order():
    shift = sitk.TranslationTransform(3, (1, 2, 3))
    scale = sitk.ScaleTransform(3, (2, 2, 2))
    composite = sitk.CompositeTransform([scale, shift])     # SimpleITK applies the last one first: shift, then scale
    affine = composite2affine(composite)
    p = (1.0, 1.0, 1.0)
    assert affine.TransformPoint(p) == approx(composite.TransformPoint(p))


def test_plot_functions_run():
    img = np.zeros((5, 5))
    show_comparison(img, img, "x")
    plot_comparison(img, img, "x")
    vol = sitk.GetImageFromArray(np.arange(27, dtype=float).reshape(3, 3, 3) + 1)
    imshow_orthogonal_view(vol, title="t")
    overlay_slices(vol, vol)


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
