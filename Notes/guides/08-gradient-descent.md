# 08 · Gradient descent

**Practise:** [`Theme-Solutions/08-gradient-descent.ipynb`](../../Theme-Solutions/08-gradient-descent.ipynb): past 2021–2023 questions of this type, data already loaded.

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

| Term | Derivative w.r.t. x1 | Derivative w.r.t. x2 |
|---|---|---|
| a·x1² | 2a·x1 | 0 |
| x1·x2 | x2 | x1 |
| b·x2² | 0 | 2b·x2 |
| x1³ | 3·x1² | 0 |

Unsure? `numeric_grad(cost)` computes the gradient for you (by nudging each variable a tiny bit and measuring the change in cost).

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

Template: **11. Gradient descent**.

```python
# x[0] = x1, x[1] = x2. x0 = start point, step = step size, n_iter = max iterations
cost = lambda x: 7 * x[0]**2 + x[0] * x[1] + 3 * x[1]**2
hist = gradient_descent(numeric_grad(cost), x0=[-5, 4], step=0.1, n_iter=10, cost=cost, stop_below=2.0)
```

It prints every iteration: position and cost.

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
