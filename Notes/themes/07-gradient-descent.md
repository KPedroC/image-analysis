# 07 · Gradient descent

**In one sentence:** find the lowest point of a function by taking repeated small steps downhill.

## The idea

- Imagine standing on a hill in fog. You can only feel the slope under your feet.
- Step in the downhill direction, then feel again, step again, until you're at the bottom.
- In math: the **gradient** tells you the uphill direction, so you step the opposite way:
  `x_new = x_old − step_size · gradient(x_old)`
- In image registration the "hill" is the cost (how badly two images match), so walking downhill = matching better.

## Words you need

| Word | Meaning |
|---|---|
| cost function C(x1, x2) | the formula you want as small as possible |
| gradient | the partial derivatives: (∂C/∂x1, ∂C/∂x2). Points uphill |
| step size | how far you move each step |
| iteration | one step |
| distance map | an image where each pixel stores the distance to the nearest object (2025-2 variant) |

## Derivatives you need (by hand)

| Term | Derivative w.r.t. x1 | Derivative w.r.t. x2 |
|---|---|---|
| a·x1² | 2a·x1 | 0 |
| x1·x2 | x2 | x1 |
| b·x2² | 0 | 2b·x2 |
| x1³ | 3·x1² | 0 |

Unsure? `numeric_grad(cost)` computes the gradient for you.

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
cost = lambda x: 7 * x[0]**2 + x[0] * x[1] + 3 * x[1]**2
hist = gradient_descent(numeric_grad(cost), x0=[-5, 4], step=0.1, n_iter=10, cost=cost, stop_below=2.0)
```

It prints every iteration: position and cost.

## Worked example by hand (one step)

C = 7·x1² + x1·x2 + 3·x2², start (−5, 4), step 0.1

1. Gradient = (14·x1 + x2, x1 + 6·x2) = (14·(−5) + 4, −5 + 6·4) = (−66, 19)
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

The code for the distance map is given in the question. Start (243, 167), step 0.35, 40 iterations → step distance D = 1.414 → "between 1.35 and 1.45" ✓

## From the course

- Slides: [week 10 advanced registration](../../Lecture-Slides/week10-advanced-registration.pdf#page=53) p53–64: definition (p53), worked example with step sizes (p55–62)
- Exercise: none in the repo. The slides' example is the best practice

## Traps

- Count iterations correctly: the start is iteration 0, the first step is iteration 1
- The distance-map version rounds the position **down** (floor) after each step
- Positions in images are (row, col)

Practice: [exam-index](../exam-index.md), row "Gradient descent".
