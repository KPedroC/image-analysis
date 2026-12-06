# 08 · LDA (Linear Discriminant Analysis)

**In one sentence:** a classifier that draws a straight line (or plane) between two classes and tells you which side a new point is on.

## The idea

- Each sample has a few numbers (features), e.g. (x1, x2). Plot them: two clouds of points, one per class.
- LDA finds the best straight line between the clouds.
- New point → compute one number y(x). Positive → class 2, negative → class 1.
- It can also give a **probability** of belonging to each class.

## Words you need

| Word | Meaning |
|---|---|
| feature | one measured number per sample |
| mean vector μ | the centre of a class cloud |
| covariance Σ | the shape/spread of the clouds (LDA assumes both classes share it) |
| prior | how common each class is (usually 50/50) |
| hyperplane | the dividing line (2D) or plane (3D) |
| posterior probability | the probability that a sample belongs to a class |

## Pen-and-paper version (formula given)

Equal priors, shared covariance:
```
w = Σ⁻¹ · (μ2 − μ1)
c = ½ · (μ1 + μ2) · w
y(x) = x · w − c          y > 0 → class 2, y < 0 → class 1
```

## Worked example (2022-2)

> "Means (24, 3) and (30, 7), Σ = [[2, 0], [0, 2]]. What is y for x = (23, 5) and which class?"

By hand:
1. μ2 − μ1 = (6, 4). Σ⁻¹ = ½ on the diagonal → w = (3, 2)
2. c = ½ · (54, 10) · (3, 2) = ½ · (162 + 20) = 91
3. y = 23·3 + 5·2 − 91 = 69 + 10 − 91 = **−12 → class 1** ✓

Code: `lda_two_class([24, 3], [30, 7], [[2, 0], [0, 2]], [23, 5])` → (−12, 1)

## Trained-on-data version

Template: **6. LDA**.

```python
X = np.r_[class1_values, class2_values]          # rows = samples, columns = features
y = np.r_[np.zeros(len(class1_values)), np.ones(len(class2_values))]
W = lda_fit(X, y)
lda_posterior(W, new_samples)                    # columns: P(class 1), P(class 2)
```

2025-2 tiger: one feature (gray value), P(class 1) at pixel (347, 247) = 0.78 → "between 0.70 and 0.87" ✓

## How the exam asks it

- "What is y(x) and which class?" (pen and paper)
- "How many test samples are misclassified?"
- "What is the probability that this pixel/sample is class 1?"
- 🖼 "Which scatter plot matches the data?"

## From the course

- Slides: [week 7](../../Lecture-Slides/week07-pixel-classification.pdf#page=59) p59–69: LDA formula (p62, p64), Fisher's LDA (p66), quiz with Σ = 2·I (p62)
- Exercise: `exercise/lecture06b/lect-6b.ipynb`: LDA on MRI brain data with `LDA.py` (same function as `lda_fit`)

## Traps

- Features must be columns: one feature → reshape to `(n, 1)` with `[:, None]`
- Check which class is "class 1" in the question
- y > 0 means class 2 (the formula points from μ1 towards μ2)

Practice: [exam-index](../exam-index.md), row "LDA".
