# 04 · Pixel classifiers (minimum distance and parametric)

**Practise:** every past question of this type, by exam: [exam-index → 04](../exam-index.md#04-pixel-classifiers). Each links to the exam's `my-solution.ipynb`.

**What is this?**
You want to sort pixels into groups, like "dark stripe" or "light stripe". You get example pixels of each group.
From the examples you work out a cut-off number: below it is group A, above it is group B. The exam asks for that number.

## The idea

- A **class** = one group you sort pixels into.
- You get example pixels of each class (e.g. "black stripes" and "white stripes"), usually via mask images (True/False images: True = "this pixel is an example of the class"). These examples are the **training** values.
- Each class has a typical value (its **mean**, μ) and a spread (its **standard deviation**, σ).
- You want a threshold: below it → class A, above it → class B.
- Two ways to pick it:

| Method | How the threshold is found | When to use |
|---|---|---|
| **minimum distance** | halfway between the two means | "minimum distance classifier" |
| **parametric** | where the two bell curves (Gaussians) cross | "parametric classifier", "Gaussian" |

```
   class A            class B
     /\                 /\
    /  \       |       /  \        minimum distance: | halfway between the peaks
   /    \      |      /    \       parametric: where the curves cross
 ---------------------------
```

- Minimum distance: a pixel goes to the class whose mean is closest. The point where both means are equally close = halfway.
- Parametric: each class gets a bell curve (Gaussian) from its μ and σ. A pixel goes to the class whose curve is higher at its value. The switch happens where the curves cross.
- If one class is much wider (bigger σ), its curve reaches further, so the parametric threshold moves toward the narrower class.

The real zebra numbers (2024-1), a histogram (bar chart of how many pixels have each gray value) of both classes:

```
how many pixels
  │    ▆▆                                      ▆▆
  │   ████                                    ████
  │  ██████▄▄                               ▄██████
  │ ██████████▄▄▄                         ▄█████████
  └────────────────────┼──┼───────────────────────────── gray value
  0   black: μ=33       110 124          white: μ=187           255
      (wide, σ=37)       │   │           (narrow, σ=24)
                         │   └ parametric: where the curves cross
                         └ minimum distance: halfway (33 + 187) / 2

black class range = [0, 124]      white class range = ]124, 255]
```


## Words you need

| Word | Meaning |
|---|---|
| class | one group to sort pixels into (e.g. "black stripe") |
| training values | the example pixel values of a class, picked with a mask: `img[mask]` |
| mean (μ) | average value of the class pixels |
| std (σ) | standard deviation: how spread out the values are around μ. Most values lie within μ ± 2σ |
| Gaussian / normal distribution | the bell curve defined by μ (where the peak is) and σ (how wide it is) |
| class range | the values belonging to a class: from one threshold to the next, e.g. black = [0, 124]. Slides write `[0, 60], ]60, 100], ]100, 255]`: `]` means the end value is not included |

## How the exam asks it

- "What is the threshold / class limit between A and B?"
- "What is the class range for class X?"
- "What are the mean and std of class X?"
- "How many pixels inside the mask are classified as X?"
- 🖼 "Which image shows the classification?"

## How to solve it: 5 moves

```
training values per class → mean + std → sort by mean → threshold (min-distance OR parametric) → class ranges / count
```

**1. Training values: one flat list per class**
The examples come as masks (most common), as a label image (`roi == 90`) or as numbers in the text / a text file.

```python
myo = ct[io.imread(D + "MyocardiumROI.png") > 0]    # HU values of the myocardium examples
blood = ct[io.imread(D + "BloodROI.png") > 0]       # HU values of the blood examples
```

Same `img[mask]` trick as in CT (02): the result is a flat list of values.

**2. Mean and std per class**

```python
m1, s1 = myo.mean(), myo.std()
m2, s2 = blood.mean(), blood.std()
print("myo:", m1, s1, "blood:", m2, s2)
```

**3. Sort the classes by mean**
Thresholds only go between **neighbouring** classes on the number line. With 3 classes (e.g. fat < liver < bone) you get 2 thresholds: fat|liver and liver|bone. Never fat|bone.

```
  fat         liver              bone
───●────|──────●───────|───────────●───→ value
       t1              t2
```

**4a. Minimum distance: halfway between the two means**
A pixel goes to the class whose mean is closest. The switch point is exactly in the middle:

```python
t = (m1 + m2) / 2
```

**4b. Parametric: where the two bell curves cross**
Each class becomes a bell curve (Gaussian) from its μ and σ. A pixel goes to the class whose curve is **higher** at its value. Try every value between the two means and find where the other curve takes over:

```python
# class A must be the one with the smaller mean
r = np.arange(m1, m2, 0.01)          # candidate values from mean A to mean B
a = norm.pdf(r, m1, s1)              # height of A's bell curve at each value
b = norm.pdf(r, m2, s2)              # height of B's bell curve
t = r[np.argmax(b > a)]              # first value where B is higher = the threshold
print("parametric threshold:", t)
```

`np.argmax` on a True/False list gives the position of the **first True**. Some questions ask for the curve heights at one value ("value 38: what are the two Gaussians?"): that's just `norm.pdf(38, m1, s1)` and `norm.pdf(38, m2, s2)`.

**5. Answer: class ranges or counts**
- "Class range of A" → from the lower edge to `t`: e.g. black = [0, 124]
- "How many pixels are classified as B?" → `((img > t1) & (img <= t2)).sum()`
- 🖼 "Which image shows the classification?" → make the class masks and look with `plt.imshow`

## Worked example (2024-1 zebra)

> "Train a parametric classifier on the white and black stripe masks. What is the class range for black? What are mean and std of white?"

```python
img = io.imread("Zebra.png")[..., 0]     # TRAP: gray saved as 3 equal channels → keep one, raw 0–255
black = img[io.imread("Zebra_blackStripes.png") > 0]
white = img[io.imread("Zebra_whiteStripes.png") > 0]
black.mean(), black.std(), white.mean(), white.std()     # (mean ± std) black 33.4 ± 36.7, white 186.6 ± 23.6 → "[180,190] and [20,30]" ✓
r = np.arange(black.mean(), white.mean(), 0.01)
t = r[np.argmax(norm.pdf(r, white.mean(), white.std()) > norm.pdf(r, black.mean(), black.std()))]
t                                         # 124 → black class range [0, 124] ✓
(black.mean() + white.mean()) / 2         # 110 (what a minimum-distance question would want)
```

## From the course

- Slides: [week 7](../../Lecture-Slides/week07-pixel-classification.pdf#page=14): minimum distance p14–16, parametric p28–43, class-range quiz p39
- Exercise: `Exercises/lecture06/lect-6.ipynb`: section 2 (minimum distance), section 3 (parametric, finding where the Gaussians cross)

## Traps

- Three classes → two thresholds (one between each pair of neighbouring classes, sorted by mean). The middle class range is between them
- Use the original gray values, not a 0–1 conversion, if the question's numbers are 0–255
- Training values can come as masks, as values in a label image (`roi == 90`), or as text files (`np.loadtxt`)

Practice: [exam-index](../exam-index.md), row "Pixel classifiers".
