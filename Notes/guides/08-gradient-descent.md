# 08 · Gradient descent

**Practise:** every past question of this type, by exam: [exam-index → 08](../exam-index.md#08-gradient-descent). Each links to the exam's `my-solution.ipynb`.

**What is this?**
You want the lowest point of a function. Picture yourself standing on a hill in thick fog.
You feel which way is downhill and take a step, again and again until you reach the bottom. The exam asks where you are after some steps, or how many steps it takes.

## The idea

- Imagine standing on a hill in fog. You can only feel the slope under your feet.
- Step in the downhill direction, then feel again, step again, until you're at the bottom.
- The "hill" is a **cost function**: a formula C(x1, x2) whose value you want as small as possible.
- In math: the **gradient** = the slope in each direction (one number per variable). It points uphill, so you step the opposite way:
  `x_new = x_old − step_size · gradient(x_old)`
  - x_old = where you stand now (a point, e.g. (x1, x2))
  - gradient(x_old) = the slope at that point
  - step_size = how far to move (the slides call it γ, gamma; also called learning rate)
  - the minus sign = go downhill, not uphill
- One such step is one **iteration**. Repeat until the cost stops dropping (or for the number of steps asked).
- In image registration (aligning two images) the "hill" is how badly two images match, so walking downhill = matching better.
```
cost
 │ \                                /
 │  \ ①                            /
 │   \    ②                       /
 │    \       ③                  /
 │     \          ④    ⑤       /
 │      \_____________●_______/
 └──────────────────────────────── x
       steps get smaller as the slope flattens; ● = minimum
```

Step size, seen from above:

```
too small:   ①②③④⑤⑥⑦⑧⑨…              crawls, many iterations
good:        ①────②───③──④─⑤●          smooth, few iterations
too big:     ①──────────②               jumps over the valley
             ③──────────④               and bounces back and forth
```


## Words you need

| Word | Meaning |
|---|---|
| cost function C(x1, x2) | the formula you want as small as possible |
| partial derivative ∂C/∂x1 | the slope of C when only x1 changes (treat x2 as a fixed number) |
| gradient | the list of partial derivatives: (∂C/∂x1, ∂C/∂x2). Points uphill |
| step size (γ, learning rate) | how far you move each step |
| iteration | one step |
| minimum | the lowest point of C: where the gradient is (0, 0) |
| distance map | an image where each pixel stores the distance to the nearest object (2025-2 variant) |

## Derivatives you need (by hand)

Differentiate each term separately and add up. "w.r.t. x1" = with respect to x1 (x2 counts as a constant).
More terms, the rules and a check function: [partial-derivatives.md](../partial-derivatives.md).

| Term | Derivative w.r.t. x1 | Derivative w.r.t. x2 |
|---|---|---|
| a·x1² | 2a·x1 | 0 |
| x1·x2 | x2 | x1 |
| b·x2² | 0 | 2b·x2 |
| x1³ | 3·x1² | 0 |

Unsure? Check one partial derivative numerically: nudge one variable a tiny bit and measure the change in cost,
`(cost(x + [h, 0]) - cost(x - [h, 0])) / (2 * h)` with `h = 1e-6` and `x` a numpy array; it should match your formula.

## Step size

- Too small → barely moves, needs many iterations
- Good → smooth path to the minimum
- Too big → overshoots, zig-zags or flies away
- "Which step size was used?" → compare the path picture with this

## How the exam asks it

- "What is x1 after 5 iterations?"
- "How many iterations until the cost is below 2.0?"
- 🖼 "Which path matches your descent?"
- Distance-map variant: "What is p(1)?" / "distance between steps after 40 iterations?"

## How to solve it

### Shortcut: `gradient_descent` from `my_functions.py`

Own helper (not the course's), in the repo root. It does exactly what the fill-in cell below does.

```python
from my_functions import gradient_descent   # add to the notebook's import cell

path = gradient_descent(
    cost=lambda x: x[0]**2 + x[0] * x[1] + 3 * x[1]**2,   # x[0] = x1, x[1] = x2
    start=[1, 1],
    step=0.1,
    n_iter=50,            # max iterations
    stop_below=0.01,      # "until the cost is below …"; leave out if not asked
    plot=True,            # path picture, for "which path / which step size?"
)
path[5]                   # (x1, x2) after 5 iterations (path[0] = start)
```

- Prints every iteration: number, position, cost; and "cost below … after N iterations" if `stop_below` is given
- Got the derivative by hand? Pass `grad=lambda x: np.array([...])` to use it instead of the numeric slope

### Fill-in cell: no derivatives needed

Type the cost formula, start and step from the question. The slope is estimated by nudging each variable a tiny bit, so you skip the differentiation. On the formula-type questions of 2024-1, 2024-2 and 2025-1 it gives the same path as the course scripts' hand-made gradients.

```python
import numpy as np
import matplotlib.pyplot as plt

# --- parameters (copy from the question)
cost = lambda x: x[0]**2 + x[0] * x[1] + 3 * x[1]**2   # x[0] = x1, x[1] = x2, ** = power
start = [1, 1]           # (x1, x2) at iteration 0
step = 0.1               # step size γ
n_iter = 50              # max number of iterations
stop_below = 0.01        # "until the cost is below …"; None if not asked

def numeric_gradient(cost, x, h=1e-6):
    grad = np.zeros_like(x)
    for i in range(len(x)):
        nudge = np.zeros_like(x)
        nudge[i] = h                                              # nudge only variable i
        grad[i] = (cost(x + nudge) - cost(x - nudge)) / (2 * h)   # slope = change in cost / change in x
    return grad

x = np.array(start, dtype=float)       # float, so the tiny nudge isn't rounded to 0
path = [x]
print(0, x, cost(x))                   # iteration 0 = the start
for i in range(1, n_iter + 1):
    x = x - step * numeric_gradient(cost, x)   # one step downhill
    path.append(x)
    print(i, np.round(x, 4), round(cost(x), 4))
    if stop_below is not None and cost(x) < stop_below:
        print(f"cost below {stop_below} after {i} iterations")
        break

path = np.array(path)                  # for "which path matches?": compare with the pictures
plt.plot(path[:, 0], path[:, 1], marker="o")
plt.xlabel("x1"); plt.ylabel("x2"); plt.show()
```

- "x1 after 5 iterations" → read row 5 of the printout
- "How many iterations until the cost is below …" → the last line
- "Which step size?" → change `step` and compare the plots
- The distance-map variant (2025-2) is different: its slope comes from images, and the question gives that code

### With the hand-made gradient

Template: **08 Gradient descent** (uses `gradient_descent`, plus the distance-map version).

```python
# x[0] = x1, x[1] = x2. x0 = start point, step = step size, n_iter = max iterations
cost = lambda x: 7 * x[0]**2 + x[0] * x[1] + 3 * x[1]**2
grad = lambda x: np.array([14 * x[0] + x[1], x[0] + 6 * x[1]])   # partial derivatives, from the table above
x, step = np.array([-5, 4], float), 0.1
for i in range(1, 11):                 # at most 10 iterations
    x = x - step * grad(x)             # one step downhill
    print(i, x, cost(x))
    if cost(x) < 2.0:                  # "how many iterations until the cost is below 2.0"
        break
```

It prints every iteration: number, position and cost.

## Worked example by hand (one step)

C = 7·x1² + x1·x2 + 3·x2², start (−5, 4), step 0.1

1. Gradient = (14·x1 + x2, x1 + 6·x2) (from the table above) = (14·(−5) + 4, −5 + 6·4) = (−66, 19)
2. New = (−5, 4) − 0.1 · (−66, 19) = (−5 + 6.6, 4 − 1.9) = **(1.6, 2.1)**
3. Cost = 7·1.6² + 1.6·2.1 + 3·2.1² = 17.92 + 3.36 + 13.23 = **34.51**

The template prints exactly this for iteration 1.

## Course example (week 10 slides 55–62)

C = x1² + x1·x2 + 3·x2², gradient = (2·x1 + x2, x1 + 6·x2), start (1, 1)

First step with γ (step) = 0.1:
1. Gradient at (1, 1) = (2 + 1, 1 + 6) = (3, 7)
2. New = (1, 1) − 0.1 · (3, 7) = **(0.7, 0.3)**
3. Cost = 0.49 + 0.21 + 0.27 = **0.97**

What the slides show for different step sizes:

| Step γ | Result |
|---|---|
| 0.0001 | too small: 1000 steps and still not there |
| 0.1 | reaches the minimum in 37 iterations |
| 0.2 | best: 17 iterations |
| 0.3 | too big: unstable, jumps around (65 iterations) |

## Real exam (2025-2, distance map)

Same idea, but the "hill" is an image instead of a formula.
- The cost image is a (negated) distance map. Its gradient is two images (slope along rows, slope along columns), made with a Prewitt filter (see [01](01-pixelwise-filters-morphology.md)). The code for this is given in the question.
- Each step: look up the gradient at the current pixel, step, round down to whole pixels.
- D = distance between the last two positions.

Start (243, 167), step 0.35, 40 iterations → D = 1.414 (= √2: one pixel diagonally) → "between 1.35 and 1.45" ✓

## From the course

- Slides: [week 10 advanced registration](../../Lecture-Slides/week10-advanced-registration.pdf#page=53) p53–64: definition (p53), worked example with step sizes (p55–62)
- Exercise: none in the repo. The slides' example is the best practice

## Traps

- Count iterations correctly: the start is iteration 0, the first step is iteration 1
- The distance-map version rounds the position **down** (floor) after each step
- In the distance-map variant the position is (row, col), not (x, y)

Practice: [exam-index](../exam-index.md), row "Gradient descent".
