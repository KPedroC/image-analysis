# 04 · Pixel classifiers (minimum distance and parametric)

**Practise:** [`Theme-Solutions/04-pixel-classifiers.ipynb`](../../Theme-Solutions/04-pixel-classifiers.ipynb): past 2021–2023 questions of this type, data already loaded.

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

## How to solve it

Template: **5. Pixel classifiers**. Put each class's training values in `classes = {...}`. It prints the means, stds, both thresholds and pixel counts.

```python
v1 = img[io.imread("classA.png") > 0].astype(float)   # training values of class A
v2 = img[io.imread("classB.png") > 0].astype(float)
m1, s1 = v1.mean(), v1.std()     # mean and std of each class
m2, s2 = v2.mean(), v2.std()
(m1 + m2) / 2                    # minimum distance: halfway between the means
gauss_thresholds(v1, v2)         # parametric: where the Gaussians cross (helper)
```

## Worked example (2024-1 zebra)

> "Train a parametric classifier on the white and black stripe masks. What is the class range for black? What are mean and std of white?"

```python
img = load_gray("Zebra.png")              # gray stored as RGB → raw 0–255 kept
black = img[io.imread("Zebra_blackStripes.png") > 0]
white = img[io.imread("Zebra_whiteStripes.png") > 0]
black.mean(), black.std(), white.mean(), white.std()     # (mean ± std) black 33.4 ± 36.7, white 186.6 ± 23.6 → "[180,190] and [20,30]" ✓
gauss_thresholds(black, white)            # 124 → black class range [0, 124] ✓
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
