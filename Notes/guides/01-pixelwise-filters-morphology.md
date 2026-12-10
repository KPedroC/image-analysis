# 01 · Building blocks: threshold, Otsu, stretch, filters, morphology

**Practise:** every past question of this type, by exam: [exam-index → 01](../exam-index.md#01-building-blocks). Each links to the exam's `my-solution.ipynb`.

**What is this?**
Small tools you use in almost every exam question: make an image black and white, blur it, find edges, clean up spots.
On their own they're easy. The exam chains several of them.

## How to solve it: the chain in 6 moves

A question in this topic is a list of steps. Find each one in the text, in order, and make the decision written next to it. Sections 1–6 below explain each tool in detail.

```
load → (gray / colour) → (stretch / filter) → threshold → (morphology) → read off the answer
```

**1. Load: what kind of numbers do you have?**
`io.imread` gives the raw file: usually uint8 (0–255), with 3 channels if it's a colour photo. Check it, because the thresholds in the text must fit the range:

```python
rgb = io.imread(D + "photo.jpg")[..., :3]   # [..., :3] drops a 4th transparency channel if there is one
print(rgb.dtype, rgb.shape, rgb.min(), rgb.max())
```

The text says 0.6 → you need a float image (0–1). The text says 100 → uint8 (0–255).

**2. Gray or colour: what does the text ask for?**
- "Convert to gray" → `gray = color.rgb2gray(rgb)`: always float 0–1
- "R > 100 and B < 50" → stay in RGB: `R = rgb[..., 0]` …
- "hue", "saturation", "value" → `hsv = color.rgb2hsv(rgb)`: all three channels are 0–1

**3. Change the pixel values (only if asked): stretch or filter**
- "Linear histogram stretch to [0.2, 0.8]" → `rescale_intensity(gray.astype(float), out_range=(0.2, 0.8))`
- "Median filter, size 5" → `median(gray, footprint=np.ones((5, 5)))`
- "Gaussian, sigma 3" → `gaussian(gray, sigma=3)`
- "Prewitt" → `prewitt(gray)` or `prewitt_h(gray)`; often the question asks for the max **absolute** value: `np.abs(edges).max()`

**4. Threshold: which number, and which side?**
- Fixed number → `gray > 0.6`. Read "above" / "below" carefully: "pixels **below** are foreground" → `gray < 0.6`
- "Otsu" → `t = threshold_otsu(gray)`, then **you** still choose `>` or `<`
- "Between" → `(img > a) & (img < b)`, with brackets
- Colour rules → one comparison per channel joined with `&`

Sanity check: `plt.imshow(binary)`. The objects you want should be white.

**5. Morphology: in the exact order of the text**

```python
b = closing(binary, footprint=disk(3))   # "closing with a disk of radius 3"
b = erosion(b, footprint=disk(1))        # "then erosion with radius 1"
```

Swapping the order gives a different answer.

**6. Read off the answer: what exactly do they want?**

| They ask | Code |
|---|---|
| number of foreground pixels | `b.sum()` |
| average value after the stretch | `s.mean()` |
| value of one pixel | `img[row, col]`: row first! |
| "as a byte" / "converted to uint8" | `img_as_ubyte(result)[row, col]` |
| the Otsu threshold | `print(t)` |

Full example: the Holiday photo section in [`Exams/2023-2-fall/my-solution.ipynb`](../../Exams/2023-2-fall/my-solution.ipynb).

## Words you need

| Word | Meaning |
|---|---|
| binary image / mask | True/False image. True = white = foreground (the pixels you want). See 00 · Basics |
| histogram | bar chart: for each pixel value, how many pixels have it |
| neighbourhood | the small square of pixels around a pixel (e.g. the 3 × 3 around it) |
| footprint | the shape of that neighbourhood, given as a True/False array. `np.ones((8, 8))` = 8 × 8 square |
| filter | replaces every pixel by a value computed from its neighbourhood |
| noise | random wrong pixel values. "Salt-and-pepper" = single random white or black pixels |
| structuring element | the footprint used in morphology (section 6), usually a disk. `disk(r)` = disk of radius r, fits in a (2r+1) × (2r+1) box |
| uint8 / float | 0–255 whole numbers / 0–1 decimals (see 00 · Basics) |

## 1. Threshold: make a black/white image

📑 Slides: [week 3 p57–59](../../Lecture-Slides/week03a-pixelwise-colour.pdf#page=57) (thresholding, choosing T from the histogram)

- Pick a number (the threshold). Pixels above it become white (True), the rest black (False).
- `binary = gray > 0.6` or "between": `(img > 100) & (img < 250)` (strict: `100 < value < 250`)
- Count white pixels: `binary.sum()`

`.` = black (False) · `#` = white (True):

```
gray                 gray > 100           count
 20  40 200          .  .  #
 30 150 220    →     .  #  #       →     4
 10  20 180          .  .  #
```

### Which side: `<` or `>`?

A threshold asks **one yes/no question per pixel**:
- `gray > t` asks "brighter than t?", so **bright** pixels become True (white)
- `gray < t` asks "darker than t?", so **dark** pixels become True (white). It paints the dark spots white:

```
photo (gray)          gray < 0.5          shown with plt.imshow
0.9  0.9  0.9         F  F  F             ⬛ ⬛ ⬛
0.9  0.1  0.9   →     F  T  F      →      ⬛ ⬜ ⬛    ← the dark spot is now white
0.9  0.9  0.9         F  F  F             ⬛ ⬛ ⬛
```

**White in the binary image means "what I'm looking for"**, not "was bright in the photo". So pick the side your objects are on:

| Objects | Background | Foreground = |
|---|---|---|
| dark (figures, letters, holds) | light (plate, paper) | `gray < t` |
| light (coins, cells, stars) | dark (table, sky) | `gray > t` |

The text often says it directly ("pixels below the threshold are foreground" → `<`). How *many* objects there are doesn't matter, only how bright they are.

**Check you picked right:**

```python
plt.imshow(binary); plt.show()   # your objects should be WHITE, the background black
print(binary.mean())             # fraction of foreground: small objects → expect a small number
```

A white background with black holes, or `binary.mean()` near 0.9, means you picked the wrong side. Flip the `<` / `>`.


## 2. Otsu: let the computer pick the threshold

📑 Slides: [week 3 p61](../../Lecture-Slides/week03a-pixelwise-colour.pdf#page=61)

- Otsu is a method that looks at the histogram and finds the number that best splits it into a dark group and a bright group.

```
how many pixels
  │  ▆▆                           ▆▆
  │  ████                       ██████
  │ ██████                     ████████
  │████████▄                 ▄██████████
  └──────────────────┼─────────────────── pixel value
     dark pixels     t      bright pixels
                     Otsu puts t in the valley
```
(Slides: Otsu tries every t and picks the one where the spread of values (variance) **inside** each group is smallest. Small spread = each group is tight = a clean split.)

- `t = threshold_otsu(gray)` → then `binary = gray > t`
- The exam asks "What is the threshold found by Otsu?": just print `t`.

## 3. Histogram stretch: use the full brightness range

📑 Slides: [week 3 p29–37](../../Lecture-Slides/week03a-pixelwise-colour.pdf#page=29) (formula p33)

- Why: if an image only uses a narrow range (e.g. 32–208), stretching spreads it out → more contrast.
- Moves the darkest pixel to a new min and the brightest to a new max, everything else in between in a straight line.
- "minimum 0.1 and maximum 0.6" → `s = rescale_intensity(gray.astype(float), out_range=(0.1, 0.6))`
- Formula if you need it: `new = (old − min) / (max − min) * (new_max − new_min) + new_min`
  - `old` = pixel value now, `new` = pixel value after
  - `min`, `max` = darkest / brightest value in the image now
  - `new_min`, `new_max` = the range you want (from the question)
  - `(old − min) / (max − min)` = where the pixel sits between darkest and brightest, as 0–1

Slide example (week 3 p33): the darkest pixel in the image is 32, the brightest is 208. Stretch to 0–255.
The stretch is applied to the **whole image at once**: every pixel goes through the same formula. To see what it does, here are three example pixels, picked by their **value** (not their position):

```
before:   0 ──────[32 ················ 208]────── 255
after:    [0 ································ 255]

a pixel with value  32 → (32  − 32) / 176 · 255 =   0      darkest stays darkest
a pixel with value 120 → (120 − 32) / 176 · 255 = 127.5    halfway stays halfway
a pixel with value 208 → (208 − 32) / 176 · 255 = 255      brightest becomes 255
                                (176 = 208 − 32)
```

In the exam: stretch the whole image, then read off what they ask, e.g. `s[10, 20]` (one pixel) or `s.mean()`.

### Gamma mapping: brighten or darken without a straight line

📑 Slides: [week 3 p46–49](../../Lecture-Slides/week03a-pixelwise-colour.pdf#page=46) · asked in 2021-1 p[8–9](../../Exams/2021-1-spring/2021-1-spring.pdf#page=8)

- Formula: `new = old ** γ`, on values in **0–1**. γ < 1 brightens the dark parts, γ > 1 darkens them. 0 and 1 stay where they are.
- On a 0–255 image: scale to 0–1 first, map, scale back (slide p48: byte → [0, 1] → gamma → byte).

```python
gray_float = img_as_float(gray)                    # 0–255 → 0–1 (a float image stays as it is)
gamma_float = gray_float ** 0.5                    # γ = 0.5: dark parts get brighter
gamma_byte = img_as_ubyte(gamma_float)             # back to 0–255, if they ask for a byte value
```

```
pixel 64 → 64/255 = 0.25 → 0.25 ** 0.5 = 0.5 → 0.5 · 255 ≈ 128     (γ = 0.5 doubles this dark value)
```

Same thing in one call: `adjust_gamma(gray_float, gamma=0.5)` (`from skimage.exposure import adjust_gamma`).
On a uint8 image `adjust_gamma` rounds to whole bytes, so compare with the options before you trust the last decimal.
Your own version is `gamma_map` in `Exercises/lecture03/lect-3.ipynb` (section 4).


## 4. Colour rules (RGB / HSV)

📑 Slides: [week 3 p68–80](../../Lecture-Slides/week03a-pixelwise-colour.pdf#page=68) (RGB p68, colour thresholding p80)

A colour pixel is 3 numbers: Red, Green, Blue (each 0–255). A colour rule thresholds each one, combined with "and".

*"Find the red letters: R > 100, G < 100, B < 100"*

```
pixel     R    G    B     R>100  G<100  B<100
red     200   30   20       ✓      ✓      ✓    →  # kept
white   250  250  250       ✓      ✗      ✗    →  . dropped
yellow  230  220   20       ✓      ✗      ✓    →  . dropped
```

```python
R, G, B = rgb[..., 0], rgb[..., 1], rgb[..., 2]   # how much red / green / blue each pixel has (see 00 · Basics)
red = (R > 100) & (G < 100) & (B < 100)        # & = "and"; brackets required
```

**HSV** = same colour as 3 other numbers (0–1): H = which colour (0 red · 0.17 yellow · 0.33 green · 0.67 blue), S = how strong, V = how bright.
Handy when the rule is about one colour ("yellow" ≈ one rule on H). Code: `hsv = color.rgb2hsv(rgb)`, then threshold `hsv[..., 0]` etc. the same way.

## 5. Filters: replace each pixel by something computed from its neighbours

📑 Slides: [week 4 p16–57](../../Lecture-Slides/week04-filtering-morphology.pdf#page=16) (median p16, mean p49) · edges/Prewitt [week 4 p79–81](../../Lecture-Slides/week04-filtering-morphology.pdf#page=79)

| Filter | What it does | Code |
|---|---|---|
| mean | average of neighbours → blur | `ndimage.uniform_filter` |
| median | middle value of neighbours → removes salt-and-pepper noise, keeps edges | `median(gray, footprint=np.ones((8, 8)))` |
| Gaussian | weighted average (close neighbours count more) → smooth blur. sigma (σ) = blur width: bigger = blurrier | `gaussian(gray, sigma=3)` |
| Prewitt / Sobel | finds **edges** (where brightness changes fast). Output is big at edges, ~0 in flat areas | `prewitt(gray)` (edges in all directions), `prewitt_h(gray)` (horizontal edges only) |

Imports: `from skimage.filters import median, gaussian, prewitt, prewitt_h`
Median vs mean on a 3 × 3 neighbourhood with one noisy pixel:

```
neighbourhood       sorted values                         median   mean
 10  12  11
 13 [250] 12   →    10 11 11 12 12 13 14 15 250      →     12      38.7
 14  11  15                     ↑ middle value
```
The median ignores the noise (12 fits its neighbours). The mean gets pulled up by the 250.

### Your own kernel, and what happens at the image border

📑 Slides: [week 4 p52–57](../../Lecture-Slides/week04-filtering-morphology.pdf#page=52) (border handling) · exercise `lecture04` sections 1–2

A filter with given weights (a **kernel**) = `ndimage.correlate`: each output pixel is the sum of neighbour × weight.
A mean filter is the kernel `1/9` everywhere (3 × 3):

```python
from scipy import ndimage
weights = np.ones((3, 3)) / 9                              # 3 × 3 mean filter: 9 weights of 1/9
mean_img = ndimage.correlate(gray.astype(float), weights, mode="reflect")
# same result as ndimage.uniform_filter(gray.astype(float), size=3)
```

At the border part of the kernel falls **outside** the image. `mode=` says what to pretend is there:

```
row:  [10  20  30]   3-wide mean at the first pixel (10), the missing left neighbour is …
mode="reflect"   → 10  (edge pixel repeated)  → (10 + 10 + 20) / 3 = 13.3
mode="mirror"    → 20  (mirror, edge not repeated) → (20 + 10 + 20) / 3 = 16.7
mode="nearest"   → 10  (nearest pixel)        → 13.3   (same as reflect for a 3-wide kernel)
mode="constant", cval=0 → 0                   → (0 + 10 + 20) / 3 = 10   ← dark border
```

| Function | Default `mode` |
|---|---|
| `ndimage.correlate`, `ndimage.convolve`, `ndimage.uniform_filter`, `ndimage.median_filter` | `"reflect"` |
| skimage `gaussian`, `median` | `"nearest"` |
| skimage `prewitt`, `sobel` (and `prewitt_h`, `prewitt_v`) | `"reflect"` |

Only pixels within half a kernel width of the border change. A question about a pixel far inside the image doesn't depend on `mode`.
If it asks about a pixel near the edge, or about the mean/max of the whole filtered image, use the `mode` the question names.

Edge filter idea (Prewitt): big output where the brightness **jumps**:

```
row of pixels:   10  10  10  10  200  200  200
edge strength:    0   0   0  high high  0    0
```


## 6. Morphology: clean up a black/white image

📑 Slides: [week 4 p94–135](../../Lecture-Slides/week04-filtering-morphology.pdf#page=94) (dilation p94, erosion p103, opening/closing p127–135)

Morphology = changing the shape of the white areas in a binary image.
Think of a small shape, usually a disk, the **structuring element**. You slide it over every pixel and look at what is under it.
Example with a 3 × 3 square as structuring element (in code: `square(3)`; `disk(1)` is a small plus shape, so results differ a bit) (`.` = black (False) · `#` = white (True)):

```
original                 erosion                  dilation
. . . . . . .            . . . . . . .            # # # # # # .
. # # # # . .            . . . . . . .            # # # # # # .
. # # # # . .     →      . . # # . . .            # # # # # # #
. # # # # # .            . . . . . . .            # # # # # # #
. . . . . . .            . . . . . . .            # # # # # # #

erosion: a pixel stays white only if the WHOLE square around it is white
dilation: a pixel becomes white if ANY pixel in the square is white
```

Opening and closing (`.` = black (False) · `#` = white (True)):

```
opening = erosion, then dilation          closing = dilation, then erosion
removes small white specks                fills small black holes

before         after                      before         after
# # # . #      # # # . .                  # # # # #      # # # # #
# # # . .  →   # # # . .                  # . # # #  →   # # # # #
# # # . .      # # # . .                  # # # . #      # # # # #
        ↑ 1-pixel speck gone                ↑ 1-pixel holes filled
```


| Operation | What it does | Use it for |
|---|---|---|
| erosion | white shrinks (disk must fit inside white) | remove thin lines, separate touching objects |
| dilation | white grows | fill small gaps |
| opening | erosion then dilation | remove small white noise, keep big objects |
| closing | dilation then erosion | fill small black holes inside objects |

`clean = closing(binary, footprint=disk(3))`, then `clean = erosion(clean, footprint=disk(6))`: closing with `disk(3)`, then erosion with `disk(6)`, **in this order**.

## How the exam asks it

- "How many foreground pixels after …?" → do every step, then `.sum()`
- "What is the threshold found by Otsu?" → `threshold_otsu(gray)`
- "What is the pixel value at (row, col) after filtering?" → filter, then `img_as_ubyte(result)[row, col]` if they say "convert to bytes" (`img_as_ubyte` turns 0–1 floats into 0–255 whole numbers)
- "What is the average after stretching?" → `rescale_intensity(...).mean()`

## Worked example (2025-2 candy)

> "Convert to gray. Threshold 0.6, pixels **below** are foreground. How many foreground pixels? Also compute Otsu."

```python
gray = color.rgb2gray(io.imread("candy.jpg")[..., :3])   # colour photo → gray 0–1
fg = gray < 0.6          # below!
fg.sum()                 # 572 790  → answer "between 550.000 and 600.000" ✓
threshold_otsu(gray)     # 0.45     → answer "between 0.40 and 0.50" ✓
```

## From the course

| Topic | Slides | Exercise |
|---|---|---|
| Histogram stretch (formula p33) | [week 3](../../Lecture-Slides/week03a-pixelwise-colour.pdf#page=29) p29–37 | `lecture03` section 3 |
| Gamma mapping | [week 3](../../Lecture-Slides/week03a-pixelwise-colour.pdf#page=46) p46–49 | `lecture03` section 4 |
| Thresholding, Otsu ("minimises combined variance", p61) | [week 3](../../Lecture-Slides/week03a-pixelwise-colour.pdf#page=57) p57–61 | `lecture03` section 5 |
| Colour / HSV | [week 3](../../Lecture-Slides/week03a-pixelwise-colour.pdf#page=68) p68–80 | `lecture01` sections 6–8, `lecture03` section 5 |
| Mean / median / Gaussian filters | [week 4](../../Lecture-Slides/week04-filtering-morphology.pdf#page=17) p17–57 | `lecture04` sections 1–6 |
| Border handling (`mode=`) | [week 4](../../Lecture-Slides/week04-filtering-morphology.pdf#page=52) p52–57 | `lecture04` section 2 |
| Edge filters (Prewitt) | [week 4](../../Lecture-Slides/week04-filtering-morphology.pdf#page=79) p79–81 | `lecture04` sections 7–8 |
| Erosion, dilation, opening, closing | [week 4](../../Lecture-Slides/week04-filtering-morphology.pdf#page=94) p94–135 | `lecture04b` sections 1–5 |

## Traps

- Steps in the wrong order give a different answer: close-then-erode ≠ erode-then-close
- "Radius 3" means `disk(3)`. "Square footprint of size 8" means `np.ones((8, 8))`
- `gaussian` returns floats. When asked for a byte value use `img_as_ubyte(...)`
- Median on a uint8 image stays 0–255, median on a float image stays 0–1
- Filter value at a pixel near the edge: check the border `mode`. Defaults differ (`ndimage` = `"reflect"`, skimage `gaussian`/`median` = `"nearest"`)
- Gamma: map values in 0–1, not 0–255 (`255 ** 2` is not a pixel value)
