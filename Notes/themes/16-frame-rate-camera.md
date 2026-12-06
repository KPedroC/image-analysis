# 16 · Frame rate, bandwidth and camera size

**In one sentence:** simple arithmetic about how fast a camera system can run and how big things look in a photo.

## Frame rate: the slowest part wins

A video system has two steps:
1. **Send** the image from the camera (limited by the cable speed)
2. **Process** the image (limited by your algorithm's time)

```
image size (bytes) = width × height × 3        (RGB, 1 byte per colour)
send fps           = bandwidth (bytes/s) / image size
process fps        = 1 / processing time (s)
system fps         = the smaller of the two
```

## Worked example (2022-2)

> "30 MB/s, RGB images 1024 × 768, processing 54 ms. Max fps?"

1. Image = 1024 · 768 · 3 = 2 359 296 bytes
2. Send fps = 30 000 000 / 2 359 296 = 12.7
3. Process fps = 1 / 0.054 = 18.5
4. System = min → **12.7 → answer 12** ✓

Reverse question (2023-1): camera sends 6.25 images/s of 1600 × 800 RGB → bandwidth = 6.25 · 1600 · 800 · 3 = **24 MB/s** ✓

Code: `system_fps(1024, 768, bandwidth_MBps=30, proc_ms=54)`

## Camera size (older exams)

Thin lens: `1/f = 1/g + 1/b` (f = focal length, g = object distance, b = image distance)

Size rule (similar triangles): `object size / object distance = image size / image distance`

Steps for "how many pixels wide is the fish?":
1. Image distance b from the lens formula (b ≈ f when the object is far away)
2. Size on the sensor = object size · b / g
3. Pixels = size on sensor / pixel size (pixel size = sensor width / number of pixels)

## From the course

- Slides: [week 2](../../Lecture-Slides/week02-acquisition-change-detection.pdf#page=23): lens and focal length p23–25, `1/g + 1/b = 1/f` and `B/b = G/g` p37, system frame rate p68
- Exercise: `exercise/lecture02/lect-2.ipynb`: computing camera parameters

## Traps

- MB = 1 000 000 bytes here
- ms → seconds: divide by 1000
- Keep all lengths in the same unit (mm or m)
