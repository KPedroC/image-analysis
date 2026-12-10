"""Own helper functions (not from the course). The course's own functions live in course_functions.py.

Import like course_functions (the repo root must be on sys.path):
    from my_functions import gradient_descent
"""
import numpy as np
import matplotlib.pyplot as plt


# ---------------------------------------------------------------- guide 08: gradient descent

def numeric_gradient(cost, x, h=1e-6):
    """Slope of `cost` at point `x`, one number per variable, without differentiating by hand.

    Nudges one variable a tiny bit (h) up and down and measures how much the cost changes.
    """
    x = np.asarray(x, dtype=float)            # float: an int array would round the tiny nudge to 0
    grad = np.zeros_like(x)
    for i in range(len(x)):
        nudge = np.zeros_like(x)
        nudge[i] = h                                              # nudge only variable i
        grad[i] = (cost(x + nudge) - cost(x - nudge)) / (2 * h)   # slope = change in cost / change in x
    return grad


def gradient_descent(cost, start, step, n_iter=50, stop_below=None, grad=None, plot=False):
    """Walk downhill on `cost` and print every iteration.

    cost        formula as a lambda, x[0] = x1, x[1] = x2:  lambda x: x[0]**2 + x[0] * x[1] + 3 * x[1]**2
    start       (x1, x2) at iteration 0
    step        step size γ
    n_iter      max number of iterations
    stop_below  stop once the cost is below this ("how many iterations until …"); None = run all n_iter
    grad        your own gradient lambda; None = numeric_gradient (no derivatives needed)
    plot        True = plot the path (for "which path matches?")

    Returns the path: row i = position after iteration i (row 0 = start).
    """
    x = np.asarray(start, dtype=float)
    path = [x]
    print(f"0  x = {x}  cost = {cost(x):.4f}")                    # iteration 0 = the start
    for i in range(1, n_iter + 1):
        slope = grad(x) if grad is not None else numeric_gradient(cost, x)
        x = x - step * slope                                       # one step downhill
        path.append(x)
        print(f"{i}  x = {np.round(x, 4)}  cost = {cost(x):.4f}")
        if stop_below is not None and cost(x) < stop_below:
            print(f"cost below {stop_below} after {i} iterations")
            break
    path = np.array(path)
    if plot:
        plt.plot(path[:, 0], path[:, 1], marker="o")
        plt.xlabel("x1")
        plt.ylabel("x2")
        plt.title(f"step = {step}")
        plt.show()
    return path
