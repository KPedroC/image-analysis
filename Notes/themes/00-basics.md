# 00 · Basics: what an image is

**In one sentence:** an image is just a table (grid) of numbers, and image analysis is doing math on that table.

## The idea

- A gray image is a grid. Each cell is a **pixel**. Each pixel has one number: how bright it is.
- Small number = dark, big number = bright.
- A colour image has **three** grids on top of each other: Red, Green, Blue (RGB). Each pixel has 3 numbers.
- Everything in the exam is: load the grid → change the numbers → count or measure something.

```
gray image (5 × 5)          what you see
 10  10  10  10  10         dark  dark  dark  dark  dark
 10 200 200 200  10         dark  BRIGHT BRIGHT BRIGHT dark
 10 200 255 200  10   →     dark  BRIGHT WHITE BRIGHT dark
 10 200 200 200  10         ...
 10  10  10  10  10
```

## Words you need

| Word | Meaning |
|---|---|
| pixel | one cell in the grid |
| shape | size of the grid: `(rows, cols)` for gray, `(rows, cols, 3)` for colour |
| uint8 | numbers stored as whole numbers 0–255 (how photos are saved) |
| float | numbers with decimals, usually 0.0–1.0 after `rgb2gray` |
| gray scale | one number per pixel (no colour) |
| RGB | three numbers per pixel: red, green, blue |
| HSV | another way to write colour: Hue (which colour), Saturation (how strong), Value (how bright) |
| binary image / mask | only two values: True/False (1/0). White = foreground, black = background |
| foreground | the pixels you care about (set to 1 / True) |
| threshold | a cut-off number: above it → foreground, below → background |
| histogram | a bar chart of how many pixels have each value |
| DICOM (`.dcm`) | medical scan file. Pixel values are Hounsfield units (see 03) |

## Rows and columns vs x and y (important!)

- In code you get a pixel with `img[row, col]`. Row = up/down (starts at the top), col = left/right.
- Points and landmarks in the exam are usually written `(x, y)`, where **x = col** and **y = row**.
- So the point (x=10, y=20) is `img[20, 10]`. Swapping these is the most common mistake.

## The 5 lines you'll use all the time

```python
from exam_helpers import *
img = load_gray("photo.png")     # colour → gray (0–1). Gray file → unchanged (0–255)
rgb = load_rgb("photo.png")      # keeps colour: rgb[..., 0] = red, [..., 1] = green, [..., 2] = blue
quick_look(img)                  # prints shape, type, min, max, mean and shows the image
binary = img > 0.5               # threshold → True/False image
binary.sum()                     # how many True (foreground) pixels
```

## Check first, every time

Run `quick_look(img)` and look at **max**:
- max ≤ 1 → float image (0–1). Thresholds in the question look like 0.6.
- max up to 255 → uint8 image. Thresholds look like 100 or 200.
- If the question's threshold doesn't fit the range you see, you loaded it wrong.

## From the course

- Slides: [week 1 intro](../../Lecture-Slides/week01a-intro.pdf): images and pixels, 16-bit images and Hounsfield units (p80)
- Exercise: `exercise/lecture01/lect-1.ipynb`: sections 1–8 (loading, colour maps, histograms, pixel coordinates, colour channels)

## Traps

- `rgb2gray` turns 0–255 into 0–1. If the question says "the image is gray, don't convert", use the raw values (`load_gray` handles this)
- Subtracting two uint8 images wraps around: 10 − 20 = 246, not −10. Convert first: `img.astype(float)`
- "Above" means `>`, "below" means `<`. Read which side is foreground
