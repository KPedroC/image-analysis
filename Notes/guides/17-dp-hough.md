# 17 · Dynamic programming path and Hough transform

**Practise:** every past question of this type, by exam: [exam-index → 17](../exam-index.md#17-dynamic-programming-path-and-hough-transform). Each links to the exam's `my-solution.ipynb`.

## Part 1: shortest path (dynamic programming)

**What is this?**
The image is a map where every pixel has a cost (dark = cheap). You want the cheapest route from the top to the bottom.
You go down one row at a time and keep track of the cheapest way to reach each pixel.
"Dynamic programming" = solve a big problem by reusing answers to smaller ones (here: the best way to each pixel in the row above).

### The idea

- **Cost image**: each pixel has a cost (e.g. its gray value: dark vessels are cheap, so the path follows them).
- From a pixel you can go to the 3 pixels below it (down-left, down, down-right). So the path has one pixel per row.
- Build an **accumulator image** (same size as the image): each value = cheapest total cost to reach that pixel from the top.
- Rule: `acc[row, col] = cost[row, col] + min(acc of the 3 pixels above)`
  - Why: the best way to this pixel = its own cost + the best way to one of the 3 pixels you could come from.
- The smallest value in the last row = cost of the best path.
- Walk back up to find the path: from that pixel, step to the smallest of the 3 accumulator values above it; repeat until the top row.

### Worked example by hand

```
cost             accumulator
3 1 4            3 1 4                    (first row = copy)
2 5 1     →      2+min(3,1)=3   5+min(3,1,4)=6   1+min(1,4)=2   →  3 6 2
6 2 3            6+min(3,6)=9   2+min(3,6,2)=4   3+min(6,2)=5   →  9 4 5
```

- Edge pixels have only 2 pixels above, so their min has 2 values.
- Best path cost = min of last row = **4** (column 1).
- Walk back: above column 1 the smallest is 2 (column 2); above that the smallest is 1 (column 1).
- Path = columns 1, 2, 1 (counting from 0), with costs 1 + 1 + 2 = 4.

### Code

Template: **12. Dynamic programming path**.

```python
acc = cost_img.astype(float).copy()          # row 0 = the cost image itself
n_rows, n_cols = acc.shape
for r in range(1, n_rows):                   # top → bottom
    for c in range(n_cols):
        left, right = max(c - 1, 0), min(c + 1, n_cols - 1)   # edge pixels have only 2 above
        acc[r, c] += acc[r - 1, left:right + 1].min()          # add the cheapest of the pixels above
acc[-1].min()                                # best path cost
# backtrack: start at np.argmin(acc[-1]), then each row up take the cheapest of the (up to) 3 above
```

- 2025-2 variant: the first and last column are set to 0 and never used → loop `c` over `1 … n_cols − 2` and keep
  `left`/`right` inside those columns. Template **12** has this variant with a `zero_border_cols` switch and the backtracking.

2025-2 fundus: cost at column 46 = 2367 → "between 2100 and 2599" ✓

## Part 2: Hough transform

**What is this?**
You have some dots and want to know which ones lie on the same straight line.
Every dot "votes" for all lines through it. The line with the most votes is the one you're looking for.

### The idea

- A line is written with two numbers: angle θ (theta) and distance ρ (rho; the slides call it r) from the origin:
  `ρ = x·cos θ + y·sin θ`
  - Every point (x, y) on the line gives the same ρ for that θ. That's what makes it "the" line.
```
 y
 │╲
 │ ╲  ← the line
 │  ╲
 │ ρ ╲      ρ = shortest distance from the origin (0, 0) to the line
 │ ↗  ╲     θ = the angle between the x-axis and that shortest path
 │╱ θ  ╲
 └──────╲───── x
```

- **Hough space** = a chart with θ on one axis and ρ on the other. Every point in it is one line in the image.
- One point (x, y) lies on many lines (one for each θ) → in Hough space it draws a wave (a "sinogram" curve).
- Points on the **same line** have waves that **cross** at that line's (θ, ρ).
- **Accumulator** (in Hough) = Hough space cut into cells; each wave adds 1 vote to the cells it passes. The cell with most votes = the best line.
- ρ can be negative (the line is on the other side of the origin for that θ).

### How the exam asks it

- "Two curves cross at (ρ = 0.29, θ = 151°): which points?" → compute ρ for each point at θ = 151°, pick the two closest to 0.29
- "Which (θ, ρ) set describes this stick figure?" → check a line: is ρ = x·cos θ + y·sin θ for its points?
- "How many points does the line ρ = 10, θ = 0° pass through?" → θ = 0: cos 0 = 1, sin 0 = 0, so ρ = x, the line is x = 10: count points with x = 10

### Example (2022-2)

At θ = 151°: point (3, 6) → ρ = 3·cos151° + 6·sin151° = −2.62 + 2.91 = 0.29. Code: `t = np.radians(151); 3 * np.cos(t) + 6 * np.sin(t)`.

## From the course

- Slides: [week 5](../../Lecture-Slides/week05-hough-path-tracing.pdf#page=15): Hough space `r = x·cos θ + y·sin θ` p15–27; DP accumulator image step by step p51–56
- Exercise: `Exercises/lecture11/lect-11.ipynb`: section 1 (accumulator + backtracking on the fundus image), 2 (paths through a PCB), 3 (seam carving), 4 (polar resampling)

## Traps

- DP: the first row is just the cost (nothing above it)
- DP: at the image edges only 2 pixels above exist (unless the question zeros the border columns)
- Hough: θ in degrees in the question, radians in numpy (`np.radians(θ)` converts)
- Hough: points are (x, y) = (col, row), not (row, col)
