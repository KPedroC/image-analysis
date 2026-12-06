# 01 · PCA on a table of numbers

**In one sentence:** PCA finds new axes that capture the most variation in data with many columns, so a few numbers can describe each row.

## The idea

- You get a text file: each **row** is one thing (a wine, a car, a nut), each **column** is a measurement (alcohol, length, area).
- Many columns move together (long cars are also heavy). PCA combines them into new directions, the **principal components** (PCs).
- PC1 is the direction where the data varies the most, PC2 the next most, and so on.
- "% explained by PC1" = how much of all the variation PC1 captures alone.
- "Projecting" a row = writing it in the new axes (its coordinates along PC1, PC2, …).

Picture a cloud of points shaped like a cigar: PC1 points along the cigar, PC2 across it.

## Words you need

| Word | Meaning |
|---|---|
| observation / sample | one row |
| feature / measurement | one column |
| subtract the mean | make every column average 0 |
| scale / normalise | divide each column by its std (or by max − min) so all columns count equally |
| covariance matrix | table of how much each pair of columns moves together. Diagonal = variance of each column |
| eigenvectors | the principal component directions |
| eigenvalues | how much variance each PC has |
| explained variance | eigenvalue / sum of eigenvalues, often in % |
| projection / PCA space | the coordinates of each row in the new axes |

## The recipe (always the same)

1. Load: `x = np.loadtxt(file, comments="%")` (only the measurement columns)
2. Subtract the column means
3. Divide by std **or** by (max − min): read which one!
4. Covariance → eigenvalues and eigenvectors (sorted biggest first)
5. Explained % = eigenvalues / sum
6. Projection = scaled data @ eigenvectors

`p = pca_table(x, scale="std")` does all 6 steps.

## How the exam asks it → what to read

| Question | Code |
|---|---|
| "Value at row 0 after scaling" | `p["data"][0, col]` |
| "Covariance at (0, 0)" / "max abs value" / "average" | `p["cov"][0, 0]`, `np.abs(p["cov"]).max()`, `p["cov"].mean()` |
| "% explained by the first k" | `p["cum"][k - 1] * 100` |
| "How many components for 97%" | `n_components_for(p["cum"], 0.97)` |
| "Coordinates of the first sample in PCA space" | `p["proj"][0]` |
| "Max / min / range on PC1" | `p["proj"][:, 0].max()` … |
| "Average PC1 value of group A" | `p["proj"][groups == A, 0].mean()` |
| "Which feature has the smallest std" | `np.argmin(x.std(axis=0))` |

Template: **1. PCA on a data table** prints all of these at once.

## Worked example (2024-1 wine)

> "Subtract the mean, divide by max − min. What is the alcohol value of the first wine? How much do the first five PCs explain?"

```python
x = np.loadtxt("wine-data.txt", comments="%")[:, :13]   # column 13 is the producer, not a measurement
p = pca_table(x, scale="minmax")
p["data"][0, 0]        # 0.32  (alcohol = column 0)
p["cum"][4] * 100      # 81.3 %
```

## From the course

- Slides: [PCA tutorial](../../Lecture-Slides/week01b-pca-tutorial.pdf): covariance, eigenvectors p32, explained variance p34
- Exercise: `exercise/lecture01b/lect-1b.ipynb`: iris data. Section 2 (covariance by hand), section 3 (PCA with `np.linalg.eig` and with sklearn)

## Traps

- **std vs max−min:** the question says which. Wrong choice = wrong answers everywhere
- Leave out label columns (producer, class) before the PCA
- PC signs can flip (+/−). That's why they often ask for absolute values
- If no option matches, try `pca_table(x, scale="std", ddof=1)`

Practice: [exam-index](../exam-index.md), row "PCA on a table".
