# Exam Question Index

Every past exam, scenario by scenario. **§** = section in [exam-overview.md](exam-overview.md). 🖼 = "which image/plot" question. Page numbers link to the PDF in `Exams/` and open on that page (browser or VS Code PDF viewer).

- Data in the repo for practice: `2024-1-spring`, `2025-2-fall` (`Exams/data/`)
- 2021 and 2022-1 are the older format: Matlab helpers, 1-based coordinates, more pen-and-paper questions

## Overview: question types

The questions that keep coming back, worded the way the exam asks them.

| The question | § | Asked in |
|---|---|---|
| **Counting** | | |
| How many foreground (white) pixels? | 15 | 25-2 · 24-1 · 23-2 · 23-1 · 22-2 · 22-1 · 21-1 |
| How many BLOBs (before / after filtering)? | 4 | 25-2 · 25-1 · 24-2 · 23-2 · 22-2 · 21-2 · 21-1 |
| How many changed pixels? | 6 | 25-2 · 25-1 · 23-2 · 23-1 · 22-2 |
| How many pixels / samples classified as X? | 5, 8 | 24-2 · 24-1 · 22-1 |
| **Segmentation result** | | |
| What is the DICE score? | 3 | 25-2 · 25-1 · 24-2 · 24-1 · 23-2 · 23-1 · 22-2 · 22-1 · 21-2 |
| Area / perimeter of a BLOB (largest, min/max, kept)? | 4 | 25-2 · 25-1 · 24-2 · 24-1 · 23-2 · 22-2 |
| Which letters / objects are left? | 4 | 25-1 · 23-1 · 21-1 |
| Mean / std / median HU in a mask? | 3 | 24-2 · 24-1 · 23-2 · 23-1 · 22-1 |
| Physical area (mm² / cm²)? | 3 | 24-2 · 22-1 |
| **Classifiers** | | |
| Threshold between two classes (min-distance / parametric)? | 5 | 24-2 · 23-2 · 22-2 · 22-1 · 21-2 · 21-1 |
| What is the class range? | 5 | 25-1 · 24-1 · 23-2 · 21-2 |
| Gaussian mean/std or pdf value? | 5 | 24-1 · 22-2 |
| LDA: y(x) + class, posterior, misclassified count? | 8 | 25-2 · 24-2 · 24-1 · 22-2 · 22-1 · 21-1 |
| **PCA** | | |
| % of variation explained by the first k components? | 1, 2 | 25-2 · 24-1 · 23-2 · 23-1 · 22-2 · 22-1 · 21-1 |
| How many components for X%? | 1, 2 | 24-2 · 23-2 · 21-2 |
| Value after scaling / covariance value? | 1 | 24-1 · 23-2 · 23-1 · 22-2 |
| Coordinates or distance in PCA space? | 1, 2 | 25-1 · 24-2 · 24-1 · 23-2 · 23-1 · 22-2 · 22-1 · 21-2 · 21-1 |
| Which image is closest / furthest / most different? | 2 | 25-2 · 25-1 · 24-2 · 24-1 · 23-2 · 23-1 |
| **Registration / transforms** | | |
| Alignment error F (before / after), optimal translation? | 10 | 25-1 · 23-2 · 23-1 · 22-2 · 21-1 |
| Scale / rotation of the found transform? | 10 | 23-2 · 23-1 |
| Pixel value after warp / rotate / filter? | 10, 11, 15 | 23-1 · 22-2 · 21-2 · 21-1 |
| Matrix element / transformed point / 3D parameters? | 11, 12 | 25-1 · 23-2 · 23-1 · 22-1 |
| **Other numbers** | | |
| Otsu threshold value? | 15 | 25-2 · 23-1 · 22-2 |
| Background image value (max / region mean)? | 6 | 25-2 · 25-1 · 23-1 |
| NCC value or angle? | 9 | 25-2 · 25-1 · 24-1 · 21-1 |
| Position after N iterations / iterations until cost < c / step size? | 7 | 25-2 · 25-1 · 24-2 · 24-1 |
| Accumulator / path cost, Hough (θ, ρ)? | 17 | 25-2 · 23-2 · 22-2 · 22-1 · 21-2 |
| Frames per second / bandwidth / size in pixels? | 16 | 23-2 · 23-1 · 22-2 · 21-2 · 21-1 |
| Sensitivity / missed cases / accuracy? | 13 | 25-2 · 24-2 |
| **No calculation** | | |
| Which image / plot looks like this? 🖼 | any | every exam |
| Which statement is false / which pipeline works? | 14 | 25-1 · 24-2 · 22-1 · 21-2 |

## Questions per topic per exam

Number = how many questions of that type. `·` = none. 2021 and 2022-1 are approximate (a few picture questions not counted).

| § | Type | 25-2 | 25-1 | 24-2 | 24-1 | 23-2 | 23-1 | 22-2 | 22-1 | 21-2 | 21-1 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | PCA on a table | 4 | · | 5 | 5 | 4 | 4 | 4 | 2 | 2 | 2 | **32** |
| 2 | PCA on images | 2 | 2 | 5 | 5 | 3 | 4 | · | 3 | 3 | 1 | **28** |
| 3 | CT + DICE | 2 | 3 | 4 | 4 | 3 | 3 | 1 | 3 | 1 | 1 | **25** |
| 15 | Pixelwise / filters / morphology | 2 | · | · | 1 | 3 | 4 | 5 | 1 | 2 | 5 | **23** |
| 5 | Pixel classifiers | 1 | 2 | 2 | 3 | 1 | · | 3 | 3 | 3 | 2 | **20** |
| 4 | BLOB analysis | 5 | 3 | 1 | · | · | 1 | 2 | · | 3 | 3 | **18** |
| 10 | Landmarks | · | 2 | 1 | · | 3 | 3 | 3 | 1 | 2 | 2 | **17** |
| 6 | Change detection | 2 | 4 | · | · | 3 | 2 | 1 | · | · | · | **12** |
| 8 | LDA | 1 | · | 3 | 2 | · | · | 1 | 2 | · | 1 | **10** |
| 17 | DP path / Hough | 1 | · | · | · | 1 | · | 2 | 4 | 1 | · | **9** |
| 7 | Gradient descent | 2 | 1 | 2 | 2 | · | · | · | · | · | · | **7** |
| 12 | 3D SimpleITK | 1 | · | · | 2 | 3 | 1 | · | · | · | · | **7** |
| 9 | NCC | 1 | 3 | · | 1 | · | · | · | · | · | 1 | **6** |
| 11 | 2D transforms / rotation | · | 3 | · | · | · | 1 | 1 | 1 | · | · | **6** |
| 16 | Frame rate / camera | · | · | · | · | 1 | 2 | 1 | · | 1 | 1 | **6** |
| 14 | Theory | · | 2 | 1 | · | · | · | · | 1 | 1 | · | **5** |
| 13 | Metrics | 1 | · | 1 | · | · | · | · | · | · | · | **2** |
| – | Haar / integral image | · | · | · | · | · | · | 2 | · | · | · | **2** |
| – | Chain code / run-length | · | · | · | · | · | · | · | 3 | · | · | **3** |

**At a glance:**
- **Always there:** PCA (table and/or images), CT + DICE, pixel classifiers
- **Every newer exam (2024–25):** gradient descent
- **Newer and growing:** NCC, change detection, BLOB features
- **Fading out:** pen-and-paper filtering, Hough, Haar, compression, camera geometry

## Practice by type

| § | Type | Where (exam p.pages) |
|---|---|---|
| 1 | PCA on a table | 2025-2 p[8](../Exams/2025-2-fall.pdf#page=8) · 2024-2 p[36–40](../Exams/2024-2-fall.pdf#page=36) · 2024-1 p[3–7](../Exams/2024-1-spring.pdf#page=3) · 2023-2 p[24–27](../Exams/2023-2-fall.pdf#page=24) · 2023-1 p[7–10](../Exams/2023-1-spring.pdf#page=7) · 2022-2 p[25–28](../Exams/2022-2-fall.pdf#page=25) · 2022-1 p[29–30](../Exams/2022-1-spring.pdf#page=29) · 2021-2 p[2–3](../Exams/2021-2-fall.pdf#page=2) · 2021-1 p[2–3](../Exams/2021-1-spring.pdf#page=2) |
| 2 | PCA on images | 2025-1 p[28–33](../Exams/2025-1-spring.pdf#page=28) · 2024-2 p[15–20](../Exams/2024-2-fall.pdf#page=15) · 2024-1 p[9–16](../Exams/2024-1-spring.pdf#page=9) · 2023-2 p[35–37](../Exams/2023-2-fall.pdf#page=35) · 2023-1 p[30–34](../Exams/2023-1-spring.pdf#page=30) · 2022-1 p[18–20](../Exams/2022-1-spring.pdf#page=18) · 2021-2 p[4–10](../Exams/2021-2-fall.pdf#page=4) · 2021-1 p[7](../Exams/2021-1-spring.pdf#page=7) |
| 3 | CT + DICE | 2025-2 p[19–22](../Exams/2025-2-fall.pdf#page=19) · 2025-1 p[31–34](../Exams/2025-1-spring.pdf#page=31) · 2024-2 p[3–6](../Exams/2024-2-fall.pdf#page=3) · 2024-1 p[18–23](../Exams/2024-1-spring.pdf#page=18) · 2023-2 p[19–21](../Exams/2023-2-fall.pdf#page=19) · 2023-1 p[3–5](../Exams/2023-1-spring.pdf#page=3) · 2022-2 p[3–4](../Exams/2022-2-fall.pdf#page=3) · 2022-1 p[6–8](../Exams/2022-1-spring.pdf#page=6) · 2021-1 p[16](../Exams/2021-1-spring.pdf#page=16) |
| 4 | BLOB analysis | 2025-2 p[3–7](../Exams/2025-2-fall.pdf#page=3), p[24–28](../Exams/2025-2-fall.pdf#page=24) · 2025-1 p[12–16](../Exams/2025-1-spring.pdf#page=12) · 2024-2 p[29](../Exams/2024-2-fall.pdf#page=29) · 2023-1 p[25](../Exams/2023-1-spring.pdf#page=25) · 2022-2 p[22–23](../Exams/2022-2-fall.pdf#page=22) · 2021-2 p[14–20](../Exams/2021-2-fall.pdf#page=14) · 2021-1 p[10–12](../Exams/2021-1-spring.pdf#page=10) |
| 5 | Pixel classifiers | 2025-2 p[30](../Exams/2025-2-fall.pdf#page=30) · 2025-1 p[39–44](../Exams/2025-1-spring.pdf#page=39) · 2024-2 p[33–34](../Exams/2024-2-fall.pdf#page=33) · 2024-1 p[25–27](../Exams/2024-1-spring.pdf#page=25) · 2023-2 p[22](../Exams/2023-2-fall.pdf#page=22) · 2022-2 p[3](../Exams/2022-2-fall.pdf#page=3), p[19–20](../Exams/2022-2-fall.pdf#page=19) · 2022-1 p[8](../Exams/2022-1-spring.pdf#page=8), p[37–38](../Exams/2022-1-spring.pdf#page=37) · 2021-2 p[19](../Exams/2021-2-fall.pdf#page=19), p[25–26](../Exams/2021-2-fall.pdf#page=25) · 2021-1 p[18–19](../Exams/2021-1-spring.pdf#page=18) |
| 6 | Change detection | 2025-2 p[19–20](../Exams/2025-2-fall.pdf#page=19) · 2025-1 p[16–21](../Exams/2025-1-spring.pdf#page=16) · 2023-2 p[13–15](../Exams/2023-2-fall.pdf#page=13) · 2023-1 p[20–21](../Exams/2023-1-spring.pdf#page=20) · 2022-2 p[42](../Exams/2022-2-fall.pdf#page=42) |
| 7 | Gradient descent | 2025-2 p[41–42](../Exams/2025-2-fall.pdf#page=41) · 2025-1 p[35](../Exams/2025-1-spring.pdf#page=35) · 2024-2 p[24–27](../Exams/2024-2-fall.pdf#page=24) · 2024-1 p[29–30](../Exams/2024-1-spring.pdf#page=29) |
| 8 | LDA | 2025-2 p[33](../Exams/2025-2-fall.pdf#page=33) · 2024-2 p[8–12](../Exams/2024-2-fall.pdf#page=8) · 2024-1 p[32–33](../Exams/2024-1-spring.pdf#page=32) · 2022-2 p[18](../Exams/2022-2-fall.pdf#page=18) · 2022-1 p[26–27](../Exams/2022-1-spring.pdf#page=26) · 2021-1 p[23](../Exams/2021-1-spring.pdf#page=23) |
| 9 | NCC | 2025-2 p[38](../Exams/2025-2-fall.pdf#page=38) · 2025-1 p[6–8](../Exams/2025-1-spring.pdf#page=6) · 2024-1 p[39](../Exams/2024-1-spring.pdf#page=39) · 2021-1 p[21](../Exams/2021-1-spring.pdf#page=21) |
| 10 | Landmarks | 2025-1 p[3–4](../Exams/2025-1-spring.pdf#page=3) · 2024-2 p[30](../Exams/2024-2-fall.pdf#page=30) · 2023-2 p[31–33](../Exams/2023-2-fall.pdf#page=31) · 2023-1 p[16–18](../Exams/2023-1-spring.pdf#page=16) · 2022-2 p[34–36](../Exams/2022-2-fall.pdf#page=34) · 2022-1 p[35](../Exams/2022-1-spring.pdf#page=35) · 2021-2 p[21–22](../Exams/2021-2-fall.pdf#page=21) · 2021-1 p[13–14](../Exams/2021-1-spring.pdf#page=13) |
| 11 | 2D transforms / rotation | 2025-1 p[24–26](../Exams/2025-1-spring.pdf#page=24) · 2023-1 p[36](../Exams/2023-1-spring.pdf#page=36) · 2022-2 p[38](../Exams/2022-2-fall.pdf#page=38) · 2022-1 p[21](../Exams/2022-1-spring.pdf#page=21) |
| 12 | 3D SimpleITK | 2025-2 p[35](../Exams/2025-2-fall.pdf#page=35) · 2024-1 p[37–40](../Exams/2024-1-spring.pdf#page=37) · 2023-2 p[8–11](../Exams/2023-2-fall.pdf#page=8) · 2023-1 p[12](../Exams/2023-1-spring.pdf#page=12) |
| 13 | Metrics | 2024-2 p[31](../Exams/2024-2-fall.pdf#page=31), p[37](../Exams/2024-2-fall.pdf#page=37) · 2025-2 p[7](../Exams/2025-2-fall.pdf#page=7) |
| 14 | Theory | 2025-1 p[22](../Exams/2025-1-spring.pdf#page=22), p[37](../Exams/2025-1-spring.pdf#page=37) · 2024-2 p[13](../Exams/2024-2-fall.pdf#page=13) · 2022-1 p[39](../Exams/2022-1-spring.pdf#page=39) · 2021-2 p[28](../Exams/2021-2-fall.pdf#page=28) |
| 15 | Pixelwise / filters / morphology | 2024-1 p[42](../Exams/2024-1-spring.pdf#page=42) · 2023-2 p[4–6](../Exams/2023-2-fall.pdf#page=4) · 2023-1 p[14](../Exams/2023-1-spring.pdf#page=14), p[23–24](../Exams/2023-1-spring.pdf#page=23) · 2022-2 p[12–16](../Exams/2022-2-fall.pdf#page=12), p[37](../Exams/2022-2-fall.pdf#page=37), p[39](../Exams/2022-2-fall.pdf#page=39) · 2021-2 p[11](../Exams/2021-2-fall.pdf#page=11), p[18](../Exams/2021-2-fall.pdf#page=18) · 2021-1 p[4–9](../Exams/2021-1-spring.pdf#page=4) |
| 16 | Frame rate / camera | 2023-2 p[2](../Exams/2023-2-fall.pdf#page=2) · 2023-1 p[27–28](../Exams/2023-1-spring.pdf#page=27) · 2022-2 p[41](../Exams/2022-2-fall.pdf#page=41) · 2021-2 p[23](../Exams/2021-2-fall.pdf#page=23) · 2021-1 p[22](../Exams/2021-1-spring.pdf#page=22) |
| 17 | DP path / Hough | 2025-2 p[39](../Exams/2025-2-fall.pdf#page=39) · 2023-2 p[16](../Exams/2023-2-fall.pdf#page=16) · 2022-2 p[5–6](../Exams/2022-2-fall.pdf#page=5) · 2022-1 p[3–4](../Exams/2022-1-spring.pdf#page=3), p[23–24](../Exams/2022-1-spring.pdf#page=23) · 2021-2 p[27](../Exams/2021-2-fall.pdf#page=27) |
| – | Haar / integral image (week 11) | 2022-2 p[9–10](../Exams/2022-2-fall.pdf#page=9) |
| – | Chain code / run-length (week 2) | 2022-1 p[10–12](../Exams/2022-1-spring.pdf#page=10) |

---

## 2025-2 fall (02503) · data in repo

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Candy sorting (candy.jpg) | [3–15](../Exams/2025-2-fall.pdf#page=3) | foreground pixels · Otsu · BLOB count after close+erode · 0.75 quantile of mean B · false positives · % first 3 PCs · 🖼 PCA scatter · 🖼 selected BLOBs · 🖼 furthest pair | 4, 15, 1 |
| CT change detection | [19–22](../Exams/2025-2-fall.pdf#page=19) | background max · changed pixels · DICE · largest overlap BLOB | 6, 3 |
| Candy quality (mm.jpg) | [24–28](../Exams/2025-2-fall.pdf#page=24) | BLOB count · candidates by circularity · centroid distance mean/std · average crop colour · most different pair | 4, 2 |
| Tiger stripes | [30–33](../Exams/2025-2-fall.pdf#page=30) | 🖼 parametric result · LDA posterior at a pixel | 5, 8 |
| 3D stitching | [35–38](../Exams/2025-2-fall.pdf#page=35) | 🖼 stitched ortho view · NCC in degrees | 12, 9 |
| Fundus vessel | [39](../Exams/2025-2-fall.pdf#page=39) | DP cost at a column | 17 |
| Distance-map descent | [41–42](../Exams/2025-2-fall.pdf#page=41) | p(1) · step distance D after 40 iterations | 7 |

## 2025-1 spring

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Pedestrian landmarks (label image) | [3–4](../Exams/2025-1-spring.pdf#page=3) | translation component · SSD after translation | 10 |
| Animal similarity | [6–8](../Exams/2025-1-spring.pdf#page=6) | NCC angle · NCC · 🖼 histogram | 9 |
| Letters on tea bag | [12–14](../Exams/2025-1-spring.pdf#page=12) | letters left · BLOB count · BLOBs with perimeter > 15 | 4 |
| Video change detection | [16–21](../Exams/2025-1-spring.pdf#page=16) | BLOBs in change image · background max · 🖼 change image · changed pixels | 6, 4 |
| Theory | [22](../Exams/2025-1-spring.pdf#page=22) | false statement | 14 |
| Satellite transforms | [24–26](../Exams/2025-1-spring.pdf#page=24) | matrix element (0,0) · bilinear mean · transformed points | 11 |
| Chest CT statistics | [28–34](../Exams/2025-1-spring.pdf#page=28) | 🖼 PCA scatter · BLOBs before filter · DICE · closest slice in PCA · kept BLOB perimeter | 2, 3 |
| Gradient descent | [35](../Exams/2025-1-spring.pdf#page=35) | 🖼 which step size | 7 |
| Tea bag quality | [37](../Exams/2025-1-spring.pdf#page=37) | which pipeline | 14 |
| Car classifier | [39–44](../Exams/2025-1-spring.pdf#page=39) | 🖼 background set to 255 · background class range | 5 |

## 2024-2 fall

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Kidneys CT | [3–6](../Exams/2024-2-fall.pdf#page=3) | minimum area for filtering · DICE · area in cm² · median HU | 3 |
| Traffic LDA | [8–12](../Exams/2024-2-fall.pdf#page=8) | 🖼 scatter · misclassified samples · rain count | 8 |
| Ski tracking | [13](../Exams/2024-2-fall.pdf#page=13) | which components | 14 |
| Screws image PCA | [15–20](../Exams/2024-2-fall.pdf#page=15) | components for 44% · closest pair · 🖼 PC1 extremes · distance in PCA space · 🖼 PCA scatter | 2 |
| Gradient descent | [24–27](../Exams/2024-2-fall.pdf#page=24) | 🖼 path · iterations until c < 2 | 7 |
| Cell analysis | [29–31](../Exams/2024-2-fall.pdf#page=29) | BLOB count · centroid distance · sensitivity → missed cells | 4, 10, 13 |
| Game dice | [33–34](../Exams/2024-2-fall.pdf#page=33) | 🖼 which ROIs (min-distance) · parametric threshold | 5 |
| Breast cancer PCA | [36–40](../Exams/2024-2-fall.pdf#page=36) | number classified positive · accuracy · class means on PC1 · 🖼 scatter · features/observations | 1, 13 |

## 2024-1 spring · data in repo

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Wine PCA | [3–7](../Exams/2024-1-spring.pdf#page=3) | class mean difference on PC1 · PC1 range · first value after scaling · mean of covariance · % first 5 PCs | 1 |
| Flowers image PCA | [9–16](../Exams/2024-1-spring.pdf#page=9) | 🖼 synthesized variation · 🖼 average · furthest pair on PC1 · % PC1 · 🖼 closest on PC2 | 2 |
| Vertebra CT | [18–23](../Exams/2024-1-spring.pdf#page=18) | 🖼 HU histogram · mean/std HU · min/max area · DICE | 3 |
| Zebra stripes | [25–27](../Exams/2024-1-spring.pdf#page=25) | white pixels in mask · class range · Gaussian mean/std | 5 |
| Gradient descent | [29–30](../Exams/2024-1-spring.pdf#page=29) | x1 after 5 iterations · iterations until C < 0.2 | 7 |
| Plastic LDA | [32–33](../Exams/2024-1-spring.pdf#page=32) | y(x) + class · 🖼 scatter | 8 |
| 3D brain | [37–40](../Exams/2024-1-spring.pdf#page=37) | 🖼 mask · NCC in mask · 🖼 rotated volume | 12, 9 |
| Red flowers on balcony | [42](../Exams/2024-1-spring.pdf#page=42) | median filter + threshold count | 15 |

## 2023-2 fall

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Turtle video frame rate | [2](../Exams/2023-2-fall.pdf#page=2) | system fps | 16 |
| Holiday photo | [4–6](../Exams/2023-2-fall.pdf#page=4) | foreground pixels · max abs Prewitt · mean after stretch | 15 |
| 3D MRI registration | [8–11](../Exams/2023-2-fall.pdf#page=8) | 🖼 apply matrix · Euler parameters · MSE in mask | 12 |
| HSV change detection | [13–15](../Exams/2023-2-fall.pdf#page=13) | largest BLOB area · threshold (mean + 2·std) · changed pixels | 6, 4 |
| Stick person Hough | [16](../Exams/2023-2-fall.pdf#page=16) | which (θ, ρ) set | 17 |
| Heart CT | [19–22](../Exams/2023-2-fall.pdf#page=19) | class range μ ± 3σ · BLOBs before filter · DICE · min-distance limit | 3, 5 |
| Pistachio PCA | [24–27](../Exams/2023-2-fall.pdf#page=24) | sum of squared projection · smallest std · components for 97% · max abs covariance | 1 |
| Stick person landmarks | [31–33](../Exams/2023-2-fall.pdf#page=31) | optimal translation · SSD before · rotation | 10 |
| Fish image PCA | [35–37](../Exams/2023-2-fall.pdf#page=35) | % first 2 PCs · SSD between two photos · furthest in PCA space | 2 |

## 2023-1 spring

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Abdominal CT | [3–5](../Exams/2023-1-spring.pdf#page=3) | mean HU kidneys · limits μ ± σ · DICE | 3 |
| Glass PCA | [7–10](../Exams/2023-1-spring.pdf#page=7) | % first 3 PCs · covariance (0,0) · first value after scaling · max abs projection | 1 |
| 3D roll/yaw | [12](../Exams/2023-1-spring.pdf#page=12) | 🖼 affine matrix | 12 |
| Cardboard boxes | [14](../Exams/2023-1-spring.pdf#page=14) | foreground pixels after HSV + dilation | 15 |
| Shoe landmarks | [16–18](../Exams/2023-1-spring.pdf#page=16) | blue difference after warp · scale · change in F | 10 |
| Video change detection | [20–21](../Exams/2023-1-spring.pdf#page=20) | changed pixels · background region mean | 6 |
| Book letters | [23–25](../Exams/2023-1-spring.pdf#page=23) | eroded foreground · median filter value · letters left | 15, 4 |
| Surveillance frame rate | [27–28](../Exams/2023-1-spring.pdf#page=27) | system fps · bandwidth | 16 |
| Pizza image PCA | [30–34](../Exams/2023-1-spring.pdf#page=30) | furthest from average · % PC1 · PC1 extremes · closest to new photo | 2 |
| Concert lights | [36](../Exams/2023-1-spring.pdf#page=36) | % foreground and Otsu after rotation | 11, 15 |

## 2022-2 fall

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Kidney CT | [3–4](../Exams/2022-2-fall.pdf#page=3) | min-distance thresholds · DICE | 5, 3 |
| Hough points | [5](../Exams/2022-2-fall.pdf#page=5) | which points cross | 17 |
| DP path | [6](../Exams/2022-2-fall.pdf#page=6) | min of last accumulator row | 17 |
| Face detection | [9–10](../Exams/2022-2-fall.pdf#page=9) | Haar feature value · integral image value | week 11 |
| Parking lot | [12–13](../Exams/2022-2-fall.pdf#page=12) | 🖼 binary image · Otsu after stretch | 15 |
| Rocket Prewitt | [16](../Exams/2022-2-fall.pdf#page=16) | white pixels | 15 |
| LDA pen and paper | [18](../Exams/2022-2-fall.pdf#page=18) | y(x) + class | 8 |
| Cows and sheep | [19–20](../Exams/2022-2-fall.pdf#page=19) | min-distance threshold · Gaussian values | 5 |
| Mini figures | [22–23](../Exams/2022-2-fall.pdf#page=22) | BLOBs above area · largest BLOB perimeter | 4 |
| Car PCA | [25–28](../Exams/2022-2-fall.pdf#page=25) | data matrix value · % first 2 PCs · abs projection · 🖼 pairplot | 1 |
| Rocket landmarks | [34–36](../Exams/2022-2-fall.pdf#page=34) | pixel after warp · F before · F after | 10 |
| Rocket Gaussian filter | [37](../Exams/2022-2-fall.pdf#page=37) | pixel value | 15 |
| Rotation | [38](../Exams/2022-2-fall.pdf#page=38) | RGB value after rotation | 11 |
| Car tracking HSV | [39](../Exams/2022-2-fall.pdf#page=39) | foreground after erosion | 15 |
| Warehouse video | [41–42](../Exams/2022-2-fall.pdf#page=41) | fps · % changed | 16, 6 |

## 2022-1 spring (older format)

| Scenario | Pages | They ask | § |
|---|---|---|---|
| DP path | [3–4](../Exams/2022-1-spring.pdf#page=3) | 🖼 optimal path · median accumulator on path | 17 |
| Aorta CT | [6–8](../Exams/2022-1-spring.pdf#page=6) | mean/std · area in mm² · parametric threshold | 3, 5 |
| Compression | [10–12](../Exams/2022-1-spring.pdf#page=10) | chain code · gray-scale run-length · binary run-length | week 2 |
| Car pixels | [16](../Exams/2022-1-spring.pdf#page=16) | foreground pixels | 15 |
| Spoon image PCA | [18–20](../Exams/2022-1-spring.pdf#page=18) | average pixel · % PC1 · PCA coordinates | 2 |
| Transform matrix | [21](../Exams/2022-1-spring.pdf#page=21) | transformed point | 11 |
| Hough lines | [23–24](../Exams/2022-1-spring.pdf#page=23) | which line · points on a line | 17 |
| Volcano LDA | [26–27](../Exams/2022-1-spring.pdf#page=26) | posterior of misclassified · count | 8 |
| Football PCA | [29–30](../Exams/2022-1-spring.pdf#page=29) | max abs projection · 🖼 explained variance | 1 |
| Registration | [34–35](../Exams/2022-1-spring.pdf#page=34) | DICE · landmark distance | 10, 3 |
| Grain classifier | [37–38](../Exams/2022-1-spring.pdf#page=37) | parametric and min-distance thresholds | 5 |
| Parking signs | [39](../Exams/2022-1-spring.pdf#page=39) | which approach | 14 |

## 2021-2 fall (older format)

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Pizza nutrient PCA | [2–3](../Exams/2021-2-fall.pdf#page=2) | components for 95% · synthesized pizza value | 1 |
| Orchid image PCA | [4–10](../Exams/2021-2-fall.pdf#page=4) | 🖼 thresholded average · PC as image value · projected value | 2 |
| Morphology | [11](../Exams/2021-2-fall.pdf#page=11) | 🖼 result | 15 |
| BLOBs | [14–15](../Exams/2021-2-fall.pdf#page=14) | count after border removal · count after filter | 4 |
| Histogram stretch | [18](../Exams/2021-2-fall.pdf#page=18) | pixel value | 15 |
| Spleen classifier | [19](../Exams/2021-2-fall.pdf#page=19) | min-distance range | 5 |
| BLOB area filter | [20](../Exams/2021-2-fall.pdf#page=20) | count | 4 |
| Landmarks | [21–22](../Exams/2021-2-fall.pdf#page=21) | centroid distance · RGB after warp | 10 |
| Ball camera | [23](../Exams/2021-2-fall.pdf#page=23) | physical diameter | 16 |
| Box segmentation | [24](../Exams/2021-2-fall.pdf#page=24) | DICE | 3 |
| Road and sky | [25–26](../Exams/2021-2-fall.pdf#page=25) | min-distance and parametric ranges (pen and paper) | 5 |
| Back-tracing | [27](../Exams/2021-2-fall.pdf#page=27) | DP backtrack value | 17 |
| Plant system | [28](../Exams/2021-2-fall.pdf#page=28) | which components | 14 |

## 2021-1 spring (older format)

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Iris PCA | [2–3](../Exams/2021-1-spring.pdf#page=2) | % first 2 PCs · projected first flower | 1 |
| Histogram stretch | [4](../Exams/2021-1-spring.pdf#page=4) | mean after stretch | 15 |
| Erosion | [5–6](../Exams/2021-1-spring.pdf#page=5) | foreground pixels | 15 |
| Image PCA | [7](../Exams/2021-1-spring.pdf#page=7) | % PC1 | 2 |
| Filters | [8–9](../Exams/2021-1-spring.pdf#page=8) | median and filter pixel values | 15 |
| BLOBs | [10–12](../Exams/2021-1-spring.pdf#page=10) | foreground after border removal · count · letters left | 4 |
| Cat landmarks | [13–14](../Exams/2021-1-spring.pdf#page=13) | SSD · 🖼 result | 10 |
| CT threshold | [16](../Exams/2021-1-spring.pdf#page=16) | foreground pixels | 3 |
| NASA dust classifier | [18–19](../Exams/2021-1-spring.pdf#page=18) | min-distance and parametric thresholds | 5 |
| NCC template | [21](../Exams/2021-1-spring.pdf#page=21) | NCC at a pixel | 9 |
| Fish camera | [22](../Exams/2021-1-spring.pdf#page=22) | width in pixels | 16 |
| Mushroom LDA | [23](../Exams/2021-1-spring.pdf#page=23) | posterior probability | 8 |
