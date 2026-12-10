# 09 · LDA (Linear Discriminant Analysis)

**Practise:** every past question of this type, by exam: [exam-index → 09](../exam-index.md#09-lda). Each links to the exam's `my-solution.ipynb`.

**What is this?**
You have two groups of points, like two clouds on a graph. LDA draws the best straight line between them.
For a new point you compute one number: positive means group 2, negative means group 1.

## The idea

- Each sample has a few numbers (**features**), e.g. (x1, x2). Plot them: two clouds of points, one per **class** (group).
- LDA finds the best straight line between the clouds. It assumes both clouds have the same shape and spread, only a different centre.
- New point → compute one number y(x). Positive → class 2, negative → class 1, exactly 0 → on the line.
- It can also give a **probability** of belonging to each class (the **posterior**).
```
 x2
  │  o   o
  │    o    o          class 2 (o)
  │  o    o     ╱
  │      o    ╱    ← the line: y(x) = 0
  │         ╱   x   x
  │       ╱   x   x       class 1 (x)
  │     ╱       x   x
  └─────────────────────────── x1

  new point on the o side → y(x) > 0 → class 2
  new point on the x side → y(x) < 0 → class 1
```


## Words you need

| Word | Meaning |
|---|---|
| feature | one measured number per sample |
| class | one of the groups (class 1, class 2) |
| mean vector μ (mu) | the centre of a class cloud: the average of each feature. μ1 = class 1, μ2 = class 2 |
| covariance matrix Σ (sigma) | a small table: diagonal = how much each feature spreads (variance), off-diagonal = how two features move together. LDA assumes both classes share it |
| Σ⁻¹ | the inverse matrix of Σ. For a diagonal Σ: just 1 / each diagonal value |
| prior | how common each class is before you look at the sample (usually 50/50) |
| posterior probability | the probability that a sample belongs to a class, after looking at its features |
| hyperplane | the dividing line (2D) or plane (3D) |
| `a · b` (vectors) | dot product: multiply element by element, add up. (6, 4) · (3, 2) = 18 + 8 = 26 |

## Pen-and-paper version (formula given)

Equal priors, shared covariance:
```
w = Σ⁻¹ · (μ2 − μ1)
c = ½ · (μ1 + μ2) · w
y(x) = x · w − c          y > 0 → class 2, y < 0 → class 1
```
- w = the direction from class 1 towards class 2 (corrected for the cloud shape)
- c = x · w at the midpoint ½(μ1 + μ2) between the two centres, so y = 0 exactly halfway
- y(x) = how far x is past the midpoint, in the direction of class 2

The slides write the same rule as
`−½(μ2+μ1)ᵀΣ⁻¹(μ2−μ1) + xᵀΣ⁻¹(μ2−μ1) > ln T` → class 2.
- ᵀ = transpose (turn a column into a row), so `aᵀb` is just the dot product a · b
- T = threshold on P(class 2 | x) / P(class 1 | x). Usually T = 1 (pick the more likely class), so ln T = 0 and the rule is y > 0

## Worked example (2022-2)

> "Means (24, 3) and (30, 7), Σ = [[2, 0], [0, 2]]. What is y for x = (23, 5) and which class?"

By hand:
1. μ2 − μ1 = (6, 4). Σ⁻¹ = ½ on the diagonal → w = ½ · (6, 4) = (3, 2)
2. c = ½ · (54, 10) · (3, 2) = ½ · (162 + 20) = 91
3. y = 23·3 + 5·2 − 91 = 69 + 10 − 91 = **−12 → class 1** ✓

Code (same steps):

```python
mu1, mu2 = np.array([24, 3]), np.array([30, 7])
cov = np.array([[2, 0], [0, 2]])
w = np.linalg.inv(cov) @ (mu2 - mu1)     # (3, 2)
c = 0.5 * (mu1 + mu2) @ w                # 91
y = np.array([23, 5]) @ w - c            # −12 → y < 0 → class 1
```

## Trained-on-data version

Template: **6. LDA**.

```python
X = np.r_[class1_values, class2_values]          # rows = samples, columns = features
y = np.r_[np.zeros(len(class1_values)), np.ones(len(class2_values))]
W = LDA(X, y)                                    # the course's function (lecture 6b): one row per class
Y = np.c_[np.ones(len(new_samples)), new_samples] @ W.T   # y_k(x) = w_k0 + w_k·x, one column per class
Y = Y - Y.max(axis=1, keepdims=True)             # TRAP: exp of a big y overflows → subtract the row max (same result)
posterior = np.exp(Y) / np.exp(Y).sum(axis=1, keepdims=True)   # columns: P(class 1), P(class 2)
```
- `LDA` estimates μ1, μ2 and the shared Σ from the data, and uses the class sizes as priors
- the last line (softmax) gives, per sample, the probability of each class (each row adds up to 1)
- sklearn is almost the same: `LinearDiscriminantAnalysis().fit(X, y).predict_proba(new_samples)` differs in the 3rd decimal
  (it divides the pooled covariance by n, the course's `LDA` by n − k). Fine for interval answers; the course's `LDA` is the reference

2025-2 tiger: one feature (gray value), P(class 1) at pixel (347, 247) = 0.78 → "between 0.70 and 0.87" ✓

## How the exam asks it

- "What is y(x) and which class?" (pen and paper)
- "How many test samples are misclassified?" (predicted class ≠ true class)
- "What is the probability that this pixel/sample is class 1?"
- 🖼 "Which scatter plot matches the data?"

## From the course

- Slides: [week 7](../../Lecture-Slides/week07-pixel-classification.pdf#page=59) p59–69: LDA formula (p62, p64), Fisher's LDA (p66), quiz with Σ = 2·I (p62)
- Exercise: `Exercises/lecture06b/lect-6b.ipynb`: LDA on MRI brain data with `LDA` from `course_functions.py`

## Traps

- Features must be columns: one feature → reshape to `(n, 1)` with `[:, None]` (n = number of samples)
- Check which class is "class 1" in the question
- y > 0 means class 2 (the formula points from μ1 towards μ2)

Practice: [exam-index](../exam-index.md), row "LDA".
