"""Checks for my_functions.py (own helpers). Run from the repo root: pytest"""
import matplotlib

matplotlib.use("Agg")

import numpy as np  # noqa: E402
from pytest import approx  # noqa: E402

from my_functions import numeric_gradient, gradient_descent  # noqa: E402

# Course slides week 10 p55–62: C = x1² + x1·x2 + 3·x2², gradient (2·x1 + x2, x1 + 6·x2), start (1, 1)
cost = lambda x: x[0]**2 + x[0] * x[1] + 3 * x[1]**2
grad = lambda x: np.array([2 * x[0] + x[1], x[0] + 6 * x[1]])


def test_numeric_gradient_matches_hand_gradient():
    assert numeric_gradient(cost, [1, 1]) == approx([3, 7])        # int start must work too
    assert numeric_gradient(cost, [-2.5, 0.4]) == approx(grad(np.array([-2.5, 0.4])))


def test_first_step_matches_slides():
    path = gradient_descent(cost, start=[1, 1], step=0.1, n_iter=1)
    assert path.shape == (2, 2)                                     # row 0 = start, row 1 = after 1 iteration
    assert path[1] == approx([0.7, 0.3])
    assert cost(path[1]) == approx(0.97)


def test_numeric_and_hand_gradient_give_same_path():
    numeric = gradient_descent(cost, start=[1, 1], step=0.2, n_iter=20)
    hand = gradient_descent(cost, start=[1, 1], step=0.2, n_iter=20, grad=grad)
    assert numeric == approx(hand, abs=1e-6)


def test_stop_below_stops_at_first_iteration_under_the_limit():
    path = gradient_descent(cost, start=[1, 1], step=0.1, n_iter=100, stop_below=0.5)
    costs = [cost(p) for p in path]
    assert costs[-1] < 0.5 and all(c >= 0.5 for c in costs[:-1])
    assert len(path) - 1 == 2                                       # 5 → 0.97 → 0.31: below 0.5 after 2 iterations


def test_plot_runs():
    gradient_descent(cost, start=[1, 1], step=0.1, n_iter=3, plot=True)
