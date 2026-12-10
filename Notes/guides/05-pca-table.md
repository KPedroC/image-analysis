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

PCA doesn't compare data with other data. It **rotates the axes**: the old axes are the measurements (height, weight), and the new axes (PC1, PC2) point where the data actually varies.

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

A PC is a **recipe for mixing the features**, e.g. `PC1 = 0.7·height + 0.7·weight`. The numbers (0.7, 0.7) are the eigenvector. A row's **score** on PC1 is what you get when you plug its (scaled) values into the recipe = its position along the new axis.

Scaling one column, step by step (values 2, 4, 6):

```
original          2      4      6
− mean (4)       −2      0      2
÷ std (1.63)    −1.22    0     1.22      ← divide by std
÷ max−min (4)   −0.5     0     0.5       ← divide by max − min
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

## Variance vs covariance, by hand

- **Variance** = how spread out **one** feature is around its own mean.
- **Covariance** = how **two** features move **together**: when one is above its mean, is the other one too?
- Variance is the covariance of a feature with itself.

Three people:

```
          height  weight      minus mean →   height  weight    product
person A   170     60                         −10     −10       +100
person B   180     70                           0       0          0
person C   190     80                         +10     +10       +100
mean       180     70                                   sum =   200
```

- Covariance(height, weight) = sum of products / (n − 1) = 200 / 2 = **100**. Positive = they go up together.
- With weights 80, 70, 60 instead, the products are −100, 0, −100 → **−100**. Negative = one up, the other down.
- No pattern → the + and − products cancel → about 0.
- Variance(height) = same sum with height × height = (100 + 0 + 100) / 2 = 100.

The **covariance matrix** puts every pair into one table:

```
            height   weight
height   [   100      100  ]    ← diagonal = variance of each feature
weight   [   100      100  ]    ← off-diagonal = covariance of the pair
```

It describes the **shape of the cloud**: how wide it is along each feature and how tilted it is. Its eigenvectors are the directions of the cigar (the PCs); its eigenvalues say how long the cigar is in each direction.

## Words you need

| Word | Meaning |
|---|---|
| observation / sample | one row |
| feature / measurement | one column |
| subtract the mean (centre) | make every column average 0 |
| variance / std | variance = average squared distance to the mean = how spread out **one** column is. std (standard deviation) = √variance |
| scale / normalise / standardise | divide each column by its std (or by max − min) so all columns count equally. "Standardise" usually means mean 0 and std 1 |
| covariance | how much **two** columns move together. Positive = both go up together, negative = one up while the other goes down, ~0 = unrelated |
| covariance matrix | table of the covariance of every pair of columns (features × features). Diagonal = variance of each column |
| eigenvectors | special directions of the covariance matrix = the principal component directions. One column of numbers per PC, one number per feature |
| eigenvalues | one number per eigenvector = how much variance the data has along that PC |
| explained variance | eigenvalue / sum of eigenvalues = share of all variation that PC holds, often in % |
| cumulative | added up: first k PCs together |
| projection / PCA space / scores | the coordinates of each row in the new axes |

## The recipe in plain code, line by line

The worked example is 2024-1 wine, run from `Exams/2024-1-spring/`. The steps are always the same; only the file, the label column and the scaling change.

```python
import numpy as np

# 1. Load. Lines starting with % are comments in the file
x = np.loadtxt("data/winePCA/wine-data.txt", comments="%")
features = x[:, :13]                   # columns 0–12 = measurements; column 13 = producer (a label, leave it out)

# 2. Centre: move the origin to the middle of the cloud
mean = features.mean(axis=0)           # axis=0 → one mean per column (per feature)
centered = features - mean             # every column now averages 0

# 3. Scale: READ WHICH ONE the question asks for
spread = centered.max(axis=0) - centered.min(axis=0)
data = centered / spread               # "divide by max − min"
# data = centered / centered.std(axis=0)   # "divide by the standard deviation"
print("first wine, alcohol, after scaling:", data[0, 0])          # 0.32

# 4. Covariance matrix: the shape of the cloud (13 × 13)
cov = np.cov(data, rowvar=False)       # rowvar=False: rows are samples. Same as the course's np.cov(data.T)

# 5. Eigenvectors = PC directions, eigenvalues = spread along each
values, vectors = np.linalg.eig(cov)
values, vectors = values.real, vectors.real   # eig may return complex numbers with imaginary part 0
order = np.argsort(values)[::-1]       # positions from biggest to smallest eigenvalue
values = values[order]
vectors = vectors[:, order]            # reorder the COLUMNS: column k = PC(k+1)
# Asked NOT to sort ("in the order eig returns them")? Skip the three lines above.

# 6. Explained variance: share of all spread per PC
explained = values / values.sum()
cumulative = np.cumsum(explained)      # first 1, first 2, first 3, … together
print("first five PCs explain (%):", cumulative[4] * 100)        # 81.3

# 7. Project: each row's coordinates on the new axes
proj = data @ vectors                  # one row per wine, one column per PC
print("first wine on PC1:", proj[0, 0])   # −0.706 (sklearn gives +0.706: sign flip, same axis)
```

### Do I need to sort?

**Yes, always. It costs three lines and removes a risk.** You may hear "you don't need to sort" because the course scripts don't. On every past exam dataset, `eig` happened to return the **big** eigenvalues first, and exams ask about PC1–PC3. But the order isn't guaranteed:

| Dataset | Big ones first? | Fully sorted? |
|---|---|---|
| 2022-2 car | ✓ 5.48, 1.48, 0.37, … | ✗ tail 0.063, 0.087, 0.101 |
| 2023-1 glass | ✓ | ✓ |
| 2023-2 pistachio | ✓ | ✓ |
| 2024-1 wine | ✓ | ✗ tail out of order |
| 2024-2 breast | ✓ | ✗ tail out of order |

- `np.linalg.eigh` (for symmetric matrices) returns them **smallest first**: forget to sort and your "PC1" is the least important direction.
- sklearn's `PCA` always sorts for you.

### Same thing with sklearn

```python
from sklearn.decomposition import PCA

pca = PCA()                            # all components; PCA(n_components=5) keeps 5
proj = pca.fit_transform(data)         # centres (again, harmless) + sorts for you
explained = pca.explained_variance_ratio_
vectors = pca.components_.T            # sklearn stores PCs as ROWS; .T makes them columns like eig
```

- sklearn does **not** scale for you: do steps 2–3 yourself first.
- Same percentages as the numpy version; the projections can have the opposite sign.

## How the exam asks it → what to read

Uses the names from the recipe above.

| Question | Code |
|---|---|
| "Value at row 0 after scaling" | `data[0, col]` |
| "Covariance at (0, 0)" / "max abs value" / "average" | `cov[0, 0]`, `np.abs(cov).max()`, `cov.mean()` |
| "% explained by the first k" | `cumulative[k - 1] * 100` (index k − 1 = first k together) |
| "How many components for 97%" | `np.argmax(cumulative >= 0.97) + 1` (first k that reaches 97%) |
| "Coordinates of the first sample in PCA space" | `proj[0]` |
| "Max / min / range on PC1" | `proj[:, 0].max()`, `proj[:, 0].min()`, `np.ptp(proj[:, 0])` |
| "Average PC1 value of group A" | `proj[groups == A, 0].mean()` (`groups = x[:, 13]`, the label column) |
| "Which feature has the smallest std" | `np.argmin(features.std(axis=0))` |

The template's **1. PCA on a data table** cell does these same steps in plain code.

## From the course

- Slides: [PCA tutorial](../../Lecture-Slides/week01b-pca-tutorial.pdf): covariance, eigenvectors p32, explained variance p34
- Exercise: `Exercises/lecture01b/lect-1b.ipynb`: iris data. Section 2 (covariance by hand), section 3 (PCA with `np.linalg.eig` and with sklearn)
- The course scripts: `values, vectors = np.linalg.eig(c_x)` without sorting, and project with `vectors.T.dot(data.T)`. That gives the same numbers as `data @ vectors`, but turned around: one **column** per sample.

## Traps

- **std vs max−min:** the question says which. Wrong choice = wrong answers everywhere
- Leave out label columns (producer, class) before the PCA
- **Sort** after `np.linalg.eig` (see above); with `eigh` the order is smallest first
- `eig` can return complex numbers (`… + 0j`): take `.real`
- Eigenvectors are the **columns** of `vectors` (`vectors[:, 0]` = PC1), not the rows. In sklearn it's the other way round (`pca.components_[0]`)
- PC signs can flip (+/−): a direction and its opposite are the same axis. That's why they often ask for absolute values
- If no option matches, try the std with `ddof=1`: `centered.std(axis=0, ddof=1)` (divides by n − 1 instead of n, n = number of rows)

Practice: [exam-index](../exam-index.md), row "PCA on a table".
