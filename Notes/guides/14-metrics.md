# 14 · Metrics: how good is a detector?

**Practise:** [`Theme-Solutions/14-metrics.ipynb`](../../Theme-Solutions/14-metrics.ipynb): past 2021–2023 questions of this type, data already loaded.

**What is this?**
A detector (a program that says "yes, this is a cell" or "no") finds things, but sometimes it's wrong: it misses some, and it finds some that aren't there.
You compare it to the right answers (from an expert) and turn the counts into scores between 0 and 1 (or percentages).

## The four counts

"Positive" = the thing we're looking for (a cell, a blue candy). "True/false" = was the system right or wrong.

| | Expert says YES | Expert says NO |
|---|---|---|
| **System says YES** | TP (true positive): correct find | FP (false positive): false alarm |
| **System says NO** | FN (false negative): missed | TN (true negative): correctly ignored |

- TP + FN = all real ones (everything the expert says YES to)
- TP + FP = everything the system found

## The formulas

| Name | Formula | Plain words |
|---|---|---|
| sensitivity (recall) | TP / (TP + FN) | of all real ones, how many did we find? |
| precision | TP / (TP + FP) | of everything we found, how many were real? |
| specificity | TN / (TN + FP) | of all non-ones, how many did we correctly ignore? |
| accuracy | (TP + TN) / all | how often were we right overall? (all = TP + FP + FN + TN) |

- All four are between 0 (bad) and 1 (perfect).
- Trade-off: a detector that says YES more often finds more real ones (sensitivity up) but also gives more false alarms (specificity and precision down).

## Worked example (2024-2 cells)

> "18 cells found correctly, 7 false objects, X cells missed, sensitivity 0.82. What is X?"

- 18 = TP (found, correct), 7 = FP (found, wrong), X = FN (missed)
- Sensitivity uses TP and FN, so: 0.82 = 18 / (18 + X)
- Solve: 18 + X = 18 / 0.82 = 21.95 → X = 3.95 → **X ≈ 4** → "between 2 and 5" ✓
- The 7 false objects are not needed here (they'd matter for precision).

Code: `metrics(TP=18, FP=7, FN=4)` checks it.

## How the exam asks it

- "What is the sensitivity / precision / accuracy?"
- "How many false positives?" (count the wrong finds, e.g. BLOBs classified as blue that aren't blue; BLOB = one connected object, see 03)
- Reverse questions: given the sensitivity, find a missing count (put the numbers in the formula and solve for the unknown)

## From the course

- Slides: [week 6](../../Lecture-Slides/week06-blob-analysis.pdf#page=56) p56–66: accuracy, sensitivity, specificity, how they trade off

## Traps

- Decide first what "positive" means in the question (cancer? blue candy?)
- 2024-2 breast cancer: positive = **without** cancer. Read the labels
- No TN count given? Then specificity and accuracy can't be computed; use sensitivity or precision (in object detection "correctly ignored" things often can't be counted)
