# 15 · Building blocks: threshold, Otsu, stretch, filters, morphology

**In one sentence:** small operations that appear as steps inside almost every exam scenario.

## 1. Threshold: make a black/white image

- Pick a number. Pixels above it become white (True), the rest black (False).
- `binary = gray > 0.6` or "between": `threshold(img, lo=100, hi=250)`
- Count white pixels: `binary.sum()`

## 2. Otsu: let the computer pick the threshold

- Otsu looks at the histogram and finds the number that best splits it into a dark group and a bright group.
- `t = otsu(gray)` → then `binary = gray > t`
- The exam asks "What is the threshold found by Otsu?": just print `t`.

## 3. Histogram stretch: use the full brightness range

- Moves the darkest pixel to a new min and the brightest to a new max, everything else in between in a straight line.
- "minimum 0.1 and maximum 0.6" → `s = stretch(gray, 0.1, 0.6)`
- Formula if you need it: `new = (old − min) / (max − min) * (new_max − new_min) + new_min`

## 4. Colour rules (RGB / HSV)

- "Red letters: R > 100 and G < 100 and B < 100" → `(rgb[...,0] > 100) & (rgb[...,1] < 100) & (rgb[...,2] < 100)`
- HSV: `hsv = color.rgb2hsv(rgb)`, then `hsv[...,0]` = H (which colour), `hsv[...,1]` = S (how strong), `hsv[...,2]` = V (brightness). All 0–1.

## 5. Filters: replace each pixel by something computed from its neighbours

| Filter | What it does | Code |
|---|---|---|
| mean | average of neighbours → blur | `ndimage.uniform_filter` |
| median | middle value of neighbours → removes salt-and-pepper noise, keeps edges | `median(gray, footprint=np.ones((8, 8)))` |
| Gaussian | smooth blur, sigma = how much | `gaussian(gray, sigma=3)` |
| Prewitt / Sobel | finds **edges** (where brightness changes fast) | `prewitt(gray)`, `prewitt_h(gray)` (horizontal edges) |

Imports: `from skimage.filters import median, gaussian, prewitt, prewitt_h`

## 6. Morphology: clean up a black/white image

Think of a small disk ("structuring element") with a radius. You slide it over the image.

| Operation | What it does | Use it for |
|---|---|---|
| erosion | white shrinks (disk must fit inside white) | remove thin lines, separate touching objects |
| dilation | white grows | fill small gaps |
| opening | erosion then dilation | remove small white noise, keep big objects |
| closing | dilation then erosion | fill small black holes inside objects |

`clean = morph(binary, ("close", 3), ("erode", 6))`: does the steps **in this order**.

## How the exam asks it

- "How many foreground pixels after …?" → do every step, then `.sum()`
- "What is the threshold found by Otsu?" → `otsu(gray)`
- "What is the pixel value at (row, col) after filtering?" → filter, then `img_as_ubyte(result)[row, col]` if they say "convert to bytes"
- "What is the average after stretching?" → `stretch(...).mean()`

## Worked example (2025-2 candy)

> "Convert to gray. Threshold 0.6, pixels **below** are foreground. How many foreground pixels? Also compute Otsu."

```python
gray = load_gray("candy.jpg")
fg = gray < 0.6          # below!
fg.sum()                 # 572 790  → answer "between 550.000 and 600.000" ✓
otsu(gray)               # 0.45     → answer "between 0.40 and 0.50" ✓
```

## From the course

| Topic | Slides | Exercise |
|---|---|---|
| Histogram stretch (formula p33) | [week 3](../../Lecture-Slides/week03a-pixelwise-colour.pdf#page=29) p29–37 | `lecture03` section 3 |
| Thresholding, Otsu ("minimises combined variance", p61) | [week 3](../../Lecture-Slides/week03a-pixelwise-colour.pdf#page=61) p61 | `lecture03` section 5 |
| Colour / HSV | week 3 | `lecture01` sections 6–8, `lecture03` section 5 |
| Mean / median / Gaussian filters | [week 4](../../Lecture-Slides/week04-filtering-morphology.pdf#page=17) p17–57 | `lecture04` sections 1–6 |
| Edge filters (Prewitt) | [week 4](../../Lecture-Slides/week04-filtering-morphology.pdf#page=79) p79–81 | `lecture04` sections 7–8 |
| Erosion, dilation, opening, closing | [week 4](../../Lecture-Slides/week04-filtering-morphology.pdf#page=103) p103–135 | `lecture04b` sections 1–5 |

## Traps

- Steps in the wrong order give a different answer: close-then-erode ≠ erode-then-close
- "Radius 3" means `disk(3)`. "Square footprint of size 8" means `np.ones((8, 8))`
- `gaussian` returns floats. When asked for a byte value use `img_as_ubyte(...)`
- Median on a uint8 image stays 0–255, median on a float image stays 0–1
