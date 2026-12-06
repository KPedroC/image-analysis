# 13 · Metrics: how good is a detector?

**In one sentence:** count what the system got right and wrong, then turn the counts into percentages.

## The four counts

| | Expert says YES | Expert says NO |
|---|---|---|
| **System says YES** | TP (true positive): correct find | FP (false positive): false alarm |
| **System says NO** | FN (false negative): missed | TN (true negative): correctly ignored |

## The formulas

| Name | Formula | Plain words |
|---|---|---|
| sensitivity (recall) | TP / (TP + FN) | of all real ones, how many did we find? |
| precision | TP / (TP + FP) | of everything we found, how many were real? |
| specificity | TN / (TN + FP) | of all non-ones, how many did we correctly ignore? |
| accuracy | (TP + TN) / all | how often were we right overall? |

## Worked example (2024-2 cells)

> "18 cells found correctly, 7 false objects, X cells missed, sensitivity 0.82. What is X?"

- 18 = TP, 7 = FP, X = FN
- 0.82 = 18 / (18 + X) → 18 + X = 18 / 0.82 = 21.95 → **X ≈ 4** → "between 2 and 5" ✓

Code: `metrics(TP=18, FP=7, FN=4)` checks it.

## How the exam asks it

- "What is the sensitivity / precision / accuracy?"
- "How many false positives?" (count the wrong finds, e.g. BLOBs classified as blue that aren't blue)
- Reverse questions: given the sensitivity, find a missing count

## From the course

- Slides: [week 6](../../Lecture-Slides/week06-blob-analysis.pdf#page=56) p56–66: accuracy, sensitivity, specificity, how they trade off

## Traps

- Decide first what "positive" means in the question (cancer? blue candy?)
- 2024-2 breast cancer: positive = **without** cancer. Read the labels
