# 05 · PCA on a table of numbers

**Practise:** every past question of this type, by exam: [exam-index → 05](../exam-index.md#05-pca-on-a-table-of-numbers). Each links to the exam's `my-solution.ipynb`.

**What is this?**
You get a table with many columns of measurements. Many columns say almost the same thing (big cars are also heavy).
PCA (Principal Component Analysis) squeezes them into a few new columns that keep most of the information. The exam asks how much each new column keeps, and where each row ends up.

## The idea

- You get a text file: each **row** is one thing (a wine, a car, a nut), each **column** is a measurement (alcohol, length, area).
- Many columns move together (long cars are also heavy). PCA combines them into new directions, the **principal components** (PCs).
- PC1 is the direction where the data varies (spreads out) the most, PC2 the next most (at a right angle to PC1), and so on.
- "% explained by PC1" = how much of all the variation PC1 captures alone.
- "Projecting" a row = writing it in the new axes (its coordinates along PC1, PC2, …).
- Before PCA, every column is centred (mean subtracted) and scaled, so a column with big numbers (e.g. in mm) doesn't dominate one with small numbers.

Picture a cloud of points shaped like a cigar: PC1 points along the cigar, PC2 across it.
```
the data file (rows = samples, columns = features)
            alcohol   acid   ash   …
wine 1   [   14.2      1.7    2.4   … ]
wine 2   [   13.2      1.8    2.1   … ]
wine 3   [   13.2      2.4    2.7   … ]

plotted (2 features):
feature 2
   │                      ·  ·
   │                  · ·· ·  ·     ↗ PC1 = direction of most spread
   │              · ·· · ·
   │          · · ·· ·              ↖ PC2 = across it
   │       ·  · ·
   │    ·  ·
   └─────────────────────────── feature 1
```

Scaling one column, step by step (values 2, 4, 6):

```
original          2      4      6
− mean (4)       −2      0      2
÷ std (1.63)    −1.22    0     1.22      ← scale="std"
÷ max−min (4)   −0.5     0     0.5       ← scale="minmax"
```

- std = √(average of the squared distances to the mean) = √((4 + 0 + 4) / 3) = 1.63.
- You do **one** of the two divisions (the question says which), not both.

Explained variance (2024-1 wine, scaled by max − min):

```
PC1  ████████████████████  40.8 %
PC2  █████████             19.0 %     first 2 together: 59.7 %
PC3  ████                   8.6 %     first 3 together: 68.3 %
PC4  ████                   7.4 %
…
```


## Words you need

| Word | Meaning |
|---|---|
| observation / sample | one row |
| feature / measurement | one column |
| subtract the mean (centre) | make every column average 0 |
| variance / std | variance = average squared distance to the mean = how spread out a column is. std (standard deviation) = √variance |
| scale / normalise / standardise | divide each column by its std (or by max − min) so all columns count equally. "Standardise" usually means mean 0 and std 1 |
| covariance | how much two columns move together. Positive = both go up together, negative = one up while the other goes down, ~0 = unrelated |
| covariance matrix | table of the covariance of every pair of columns (features × features). Diagonal = variance of each column |
| eigenvectors | special directions of the covariance matrix = the principal component directions. One column of numbers per PC, one number per feature |
| eigenvalues | one number per eigenvector = how much variance the data has along that PC |
| explained variance | eigenvalue / sum of eigenvalues = share of all variation that PC holds, often in % |
| cumulative | added up: first k PCs together |
| projection / PCA space | the coordinates of each row in the new axes |

## The recipe (always the same)

1. Load: `x = np.loadtxt(file, comments="%")` (only the measurement columns; lines starting with `%` are skipped)
2. Subtract the column means → data is centred on 0
3. Divide by std **or** by (max − min): read which one! → all columns on a similar scale
4. Covariance matrix → eigenvalues and eigenvectors (sorted biggest eigenvalue first) → PC1 is the first
5. Explained % = eigenvalues / sum → how much each PC holds
6. Projection = scaled data @ eigenvectors (`@` = matrix multiplication) → each row's coordinates on PC1, PC2, …

`p = pca_table(x, scale="std")` does all 6 steps and returns a dict: `data` (scaled data), `cov`, `vals` (eigenvalues), `vecs` (eigenvectors, one column per PC), `expl` (explained, 0–1), `cum` (cumulative), `proj` (projections, one row per sample).

## How the exam asks it → what to read

| Question | Code |
|---|---|
| "Value at row 0 after scaling" | `p["data"][0, col]` |
| "Covariance at (0, 0)" / "max abs value" / "average" | `p["cov"][0, 0]`, `np.abs(p["cov"]).max()`, `p["cov"].mean()` |
| "% explained by the first k" | `p["cum"][k - 1] * 100` |
| "How many components for 97%" | `np.argmax(p["cum"] >= 0.97) + 1` (first k that reaches 97%) |
| "Coordinates of the first sample in PCA space" | `p["proj"][0]` |
| "Max / min / range on PC1" | `p["proj"][:, 0].max()` … |
| "Average PC1 value of group A" | `p["proj"][groups == A, 0].mean()` (`groups` = the label column, e.g. producer) |
| "Which feature has the smallest std" | `np.argmin(x.std(axis=0))` |

Template: **1. PCA on a data table** prints all of these at once.

## Worked example (2024-1 wine)

> "Subtract the mean, divide by max − min. What is the alcohol value of the first wine? How much do the first five PCs explain?"

```python
x = np.loadtxt("wine-data.txt", comments="%")[:, :13]   # column 13 is the producer, not a measurement
p = pca_table(x, scale="minmax")
p["data"][0, 0]        # 0.32  (row 0 = first wine, column 0 = alcohol)
p["cum"][4] * 100      # 81.3 %  (index 4 = first five PCs together)
```

## From the course

- Slides: [PCA tutorial](../../Lecture-Slides/week01b-pca-tutorial.pdf): covariance, eigenvectors p32, explained variance p34
- Exercise: `Exercises/lecture01b/lect-1b.ipynb`: iris data. Section 2 (covariance by hand), section 3 (PCA with `np.linalg.eig` and with sklearn)

## Traps

- **std vs max−min:** the question says which. Wrong choice = wrong answers everywhere
- Leave out label columns (producer, class) before the PCA
- PC signs can flip (+/−): a direction and its opposite are the same axis. That's why they often ask for absolute values
- If no option matches, try `pca_table(x, scale="std", ddof=1)` (std divides by n − 1 instead of n, n = number of rows)

Practice: [exam-index](../exam-index.md), row "PCA on a table".
