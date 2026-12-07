# 16 · Frame rate, bandwidth and camera size

**Practise:** [`Theme-Solutions/16-frame-rate-camera.ipynb`](../../Theme-Solutions/16-frame-rate-camera.ipynb): past 2021–2023 questions of this type, data already loaded.

**What is this?**
Simple math: how many pictures per second a camera system can handle, and how big something looks in a photo.
Only the older exams ask this, and it's quick points.

## Words you need

| Word | Meaning |
|---|---|
| frame | one picture of a video |
| fps (frames per second) | how many pictures per second |
| bandwidth | how many bytes per second the cable can send, e.g. 30 MB/s |
| byte | one number from 0 to 255; an RGB pixel has 3 (red, green, blue) |
| processing time | how long your algorithm needs for one image |
| lens / focal length f | the lens bends light onto the sensor. f is a fixed property of the lens (in mm) |
| sensor | the chip behind the lens that records the image; it's split into pixels |
| object distance g | lens → object |
| image distance b | lens → sensor (where the sharp image forms) |

## Frame rate: the slowest part wins

A video system has two steps:
1. **Send** the image from the camera (limited by the cable speed)
2. **Process** the image (limited by your algorithm's time)

Each image must go through both steps, so the system can't be faster than its slowest step.
```
camera ──cable──> computer ──algorithm──> result
        12.7 fps            18.5 fps
          ↑ slowest part = system fps = 12.7
```


```
image size (bytes) = width × height × 3        (RGB, 1 byte per colour)
send fps           = bandwidth (bytes/s) / image size      how many images fit through the cable per second
process fps        = 1 / processing time (s)               e.g. 0.5 s per image → 2 images per second
system fps         = the smaller of the two
```

## Worked example (2022-2)

> "30 MB/s, RGB images 1024 × 768, processing 54 ms. Max fps?"

1. Image = 1024 · 768 · 3 = 2 359 296 bytes
2. Send fps = 30 000 000 / 2 359 296 = 12.7
3. Process fps = 1 / 0.054 = 18.5 (54 ms = 0.054 s)
4. System = min → **12.7 → answer 12** ✓ (round down: 13 full frames per second isn't reachable)

Reverse question (2023-1): camera sends 6.25 images/s of 1600 × 800 RGB → bandwidth = images per second × bytes per image = 6.25 · 1600 · 800 · 3 = **24 MB/s** ✓

Code: `system_fps(1024, 768, megabytes_per_second=30, processing_ms=54)`

## Camera size (older exams)

Thin lens formula: `1/f = 1/g + 1/b` (f = focal length, g = object distance, b = image distance)
- It tells you where the sharp image forms (b) for an object at distance g.

Size rule (similar triangles): `object size / object distance = image size / image distance`
- Why: a light ray through the lens centre goes straight, so the two triangles in the drawing have the same shape.
```
 object G                    lens                 sensor
   │ ╲                         │                ╱ │
   │   ╲                       │             ╱    │ B (size on sensor)
   │     ╲                     │          ╱       │
 ──┼───────────────────────────┼───────────────────┼──
   │←──────── g ──────────────→│←────── b ────────→│

   G / g = B / b          and         1/g + 1/b = 1/f
   G = real object size     B = its size on the sensor
```


Steps for "how many pixels wide is the fish?":
1. Image distance b from the lens formula: b = 1 / (1/f − 1/g). When the object is far away, 1/g ≈ 0, so b ≈ f
2. Size on the sensor: B = G · b / g
3. Pixels = B / pixel size (pixel size = sensor width / number of pixels across)

## From the course

- Slides: [week 2](../../Lecture-Slides/week02-acquisition-change-detection.pdf#page=23): lens and focal length p23–25, `1/g + 1/b = 1/f` and `B/b = G/g` p37, system frame rate p68
- Exercise: `Exercises/lecture02/lect-2.ipynb`: computing camera parameters

## Traps

- MB = 1 000 000 bytes here
- ms → seconds: divide by 1000
- Keep all lengths in the same unit (mm or m)
- Grayscale image = 1 byte per pixel, not 3. Check if the image is RGB
