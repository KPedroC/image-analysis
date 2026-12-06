# 17 · Dynamic programming path and Hough transform

## Part 1: shortest path (dynamic programming)

**In one sentence:** find the cheapest path from the top row to the bottom row, moving one row down at a time.

### The idea

- Each pixel has a cost (e.g. its gray value: dark vessels are cheap).
- From a pixel you can go to the 3 pixels below it (down-left, down, down-right).
- Build an **accumulator image**: each value = cheapest total cost to reach that pixel from the top.
- Rule: `acc[row, col] = cost[row, col] + min(acc of the 3 pixels above)`
- The smallest value in the last row = cost of the best path. Walk back up to find the path.

### Worked example by hand

```
cost             accumulator
3 1 4            3 1 4                    (first row = copy)
2 5 1     →      2+min(3,1)=3   5+min(3,1,4)=6   1+min(1,4)=2   →  3 6 2
6 2 3            6+min(3,6)=9   2+min(3,6,2)=4   3+min(6,2)=5   →  9 4 5
```

Best path cost = min of last row = **4**: path 1 → 1 → 2 (columns 1, 2, 1).

### Code

Template: **12. Dynamic programming path**.

```python
acc = dp_accumulator(cost_img)                          # zero_border_cols=True for the 2025-2 variant
acc[-1].min()                                           # best path cost
dp_path(acc)                                            # column per row
```

2025-2 fundus: cost at column 46 = 2367 → "between 2100 and 2599" ✓

## Part 2: Hough transform

**In one sentence:** a trick to find straight lines by letting every point vote for all lines through it.

### The idea

- A line is written with two numbers: angle θ and distance ρ from the origin:
  `ρ = x·cos θ + y·sin θ`
- One point (x, y) lies on many lines → in (θ, ρ) space it draws a wave (a "sinogram" curve).
- Points on the **same line** have waves that **cross** at that line's (θ, ρ).

### How the exam asks it

- "Two curves cross at (ρ = 0.29, θ = 151°): which points?" → compute ρ for each point at θ = 151°, pick the two closest to 0.29
- "Which (θ, ρ) set describes this stick figure?" → check a line: is ρ = x·cos θ + y·sin θ for its points?
- "How many points does the line ρ = 10, θ = 0° pass through?" → θ = 0 means x = 10: count points with x = 10

### Example (2022-2)

At θ = 151°: point (3, 6) → ρ = 3·cos151° + 6·sin151° = −2.62 + 2.91 = 0.29. Code: `hough_rho(3, 6, 151)`.

## From the course

- Slides: [week 5](../../Lecture-Slides/week05-hough-path-tracing.pdf#page=15): Hough space `r = x·cos θ + y·sin θ` p15–27, accumulator image step by step p51–56
- Exercise: none in the repo

## Traps

- DP: the first row is just the cost (nothing above it)
- DP: at the image edges only 2 pixels above exist (unless the question zeros the border columns)
- Hough: θ in degrees in the question, radians in numpy (`hough_rho` converts)
