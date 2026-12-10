# Exam Question Index

Every past exam, scenario by scenario. **§** = section in [exam-overview.md](exam-overview.md). 🖼 = "which image/plot" question. Page numbers link to the PDF in `Exams/` and open on that page (browser or VS Code PDF viewer).

- Every exam has `data/` and a `my-solution.ipynb` (`Exams/<exam>/`): solve a scenario from start to finish there
- 2021 and 2022-1 are the older format: Matlab helpers, 1-based coordinates, more pen-and-paper questions

## Overview: question types

The questions that keep coming back, worded the way the exam asks them.

| The question | § | Asked in |
|---|---|---|
| **Counting** | | |
| How many foreground (white) pixels? | 1 | 25-2 · 24-1 · 23-2 · 23-1 · 22-2 · 22-1 · 21-1 |
| How many BLOBs (before / after filtering)? | 3 | 25-2 · 25-1 · 24-2 · 23-2 · 22-2 · 21-2 · 21-1 |
| How many changed pixels? | 7 | 25-2 · 25-1 · 23-2 · 23-1 · 22-2 |
| How many pixels / samples classified as X? | 4, 9 | 24-2 · 24-1 · 22-1 |
| **Segmentation result** | | |
| What is the DICE score? | 2 | 25-2 · 25-1 · 24-2 · 24-1 · 23-2 · 23-1 · 22-2 · 22-1 · 21-2 |
| Area / perimeter of a BLOB (largest, min/max, kept)? | 3 | 25-2 · 25-1 · 24-2 · 24-1 · 23-2 · 22-2 |
| Which letters / objects are left? | 3 | 25-1 · 23-1 · 21-1 |
| Mean / std / median HU in a mask? | 2 | 24-2 · 24-1 · 23-2 · 23-1 · 22-1 |
| Physical area (mm² / cm²)? | 2 | 24-2 · 22-1 |
| **Classifiers** | | |
| Threshold between two classes (min-distance / parametric)? | 4 | 24-2 · 23-2 · 22-2 · 22-1 · 21-2 · 21-1 |
| What is the class range? | 4 | 25-1 · 24-1 · 23-2 · 21-2 |
| Gaussian mean/std or pdf value? | 4 | 24-1 · 22-2 |
| LDA: y(x) + class, posterior, misclassified count? | 9 | 25-2 · 24-2 · 24-1 · 22-2 · 22-1 · 21-1 |
| **PCA** | | |
| % of variation explained by the first k components? | 5, 6 | 25-2 · 24-1 · 23-2 · 23-1 · 22-2 · 22-1 · 21-1 |
| How many components for X%? | 5, 6 | 24-2 · 23-2 · 21-2 |
| Value after scaling / covariance value? | 5 | 24-1 · 23-2 · 23-1 · 22-2 |
| Coordinates or distance in PCA space? | 5, 6 | 25-1 · 24-2 · 24-1 · 23-2 · 23-1 · 22-2 · 22-1 · 21-2 · 21-1 |
| Which image is closest / furthest / most different? | 6 | 25-2 · 25-1 · 24-2 · 24-1 · 23-2 · 23-1 |
| **Registration / transforms** | | |
| Alignment error F (before / after), optimal translation? | 11 | 25-1 · 23-2 · 23-1 · 22-2 · 21-1 |
| Scale / rotation of the found transform? | 11 | 23-2 · 23-1 |
| Pixel value after warp / rotate / filter? | 11, 12, 1 | 23-1 · 22-2 · 21-2 · 21-1 |
| Matrix element / transformed point / 3D parameters? | 12, 13 | 25-1 · 23-2 · 23-1 · 22-1 |
| **Other numbers** | | |
| Otsu threshold value? | 1 | 25-2 · 23-1 · 22-2 |
| Background image value (max / region mean)? | 7 | 25-2 · 25-1 · 23-1 |
| NCC value or angle? | 10 | 25-2 · 25-1 · 24-1 · 21-1 |
| Position after N iterations / iterations until cost < c / step size? | 8 | 25-2 · 25-1 · 24-2 · 24-1 |
| Accumulator / path cost, Hough (θ, ρ)? | 17 | 25-2 · 23-2 · 22-2 · 22-1 · 21-2 |
| Frames per second / bandwidth / size in pixels? | 16 | 23-2 · 23-1 · 22-2 · 21-2 · 21-1 |
| Sensitivity / missed cases / accuracy? | 14 | 25-2 · 24-2 |
| **No calculation** | | |
| Which image / plot looks like this? 🖼 | any | every exam |
| Which statement is false / which pipeline works? | 15 | 25-1 · 24-2 · 22-1 · 21-2 |

## Questions per topic per exam

Number = how many questions of that type. `·` = none. 2021 and 2022-1 are approximate (a few picture questions not counted).

| § | Type | 25-2 | 25-1 | 24-2 | 24-1 | 23-2 | 23-1 | 22-2 | 22-1 | 21-2 | 21-1 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5 | PCA on a table | 4 | · | 5 | 5 | 4 | 4 | 4 | 2 | 2 | 2 | **32** |
| 6 | PCA on images | 2 | 2 | 5 | 5 | 3 | 4 | · | 3 | 3 | 1 | **28** |
| 2 | CT + DICE | 2 | 3 | 4 | 4 | 3 | 3 | 1 | 3 | 1 | 1 | **25** |
| 1 | Pixelwise / filters / morphology | 2 | · | · | 1 | 3 | 4 | 5 | 1 | 3 | 5 | **24** |
| 4 | Pixel classifiers | 1 | 2 | 2 | 3 | 1 | · | 3 | 3 | 3 | 2 | **20** |
| 3 | BLOB analysis | 5 | 3 | 1 | · | · | 1 | 2 | · | 3 | 3 | **18** |
| 11 | Landmarks | · | 2 | 1 | · | 3 | 3 | 3 | 1 | 2 | 2 | **17** |
| 7 | Change detection | 2 | 4 | · | · | 3 | 2 | 1 | · | · | · | **12** |
| 9 | LDA | 1 | · | 3 | 2 | · | · | 1 | 2 | · | 1 | **10** |
| 17 | DP path / Hough | 1 | · | · | · | 1 | · | 2 | 4 | 1 | · | **9** |
| 8 | Gradient descent | 2 | 1 | 2 | 2 | · | · | · | · | · | · | **7** |
| 13 | 3D SimpleITK | 1 | · | · | 2 | 3 | 1 | · | · | · | · | **7** |
| 10 | NCC | 1 | 3 | · | 1 | · | · | · | · | · | 1 | **6** |
| 12 | 2D transforms / rotation | · | 3 | · | · | · | 1 | 1 | 1 | · | · | **6** |
| 16 | Frame rate / camera | · | · | · | · | 1 | 2 | 1 | · | 1 | 1 | **6** |
| 15 | Theory | · | 2 | 1 | · | · | · | · | 1 | 1 | · | **5** |
| 14 | Metrics | 1 | · | 1 | · | · | · | · | · | · | · | **2** |
| – | Haar / integral image | · | · | · | · | · | · | 2 | · | · | · | **2** |
| – | Chain code / run-length | · | · | · | · | · | · | · | 3 | · | · | **3** |

**At a glance:**
- **Always there:** PCA (table and/or images), CT + DICE, pixel classifiers
- **Every newer exam (2024–25):** gradient descent
- **Newer and growing:** NCC, change detection, BLOB features
- **Fading out:** pen-and-paper filtering, Hough, Haar, compression, camera geometry

## Practice by type

Every scenario grouped by topic, newest exam first. The name opens the exam's `my-solution.ipynb`
(scroll to the `##` heading with that name), the pages open the PDF. A scenario that mixes topics is listed under each.

### 01 Building blocks

Guide: [01-pixelwise-filters-morphology](guides/01-pixelwise-filters-morphology.md) · Exercise: [lect-3](../Exercises/lecture03/lect-3.ipynb) §3–5 (stretch, gamma, threshold, Otsu, colour) · [lect-4](../Exercises/lecture04/lect-4.ipynb) §1–8 (filters, border handling, edges) · [lect-4b](../Exercises/lecture04b/lect-4b.ipynb) §1–5 (morphology) · [lect-1](../Exercises/lecture01/lect-1.ipynb) §6–8 (colour channels)

- 2025-2 · [Candy sorting](../Exams/2025-2-fall/my-solution.ipynb) · p[3–15](../Exams/2025-2-fall/2025-2-fall.pdf#page=3) · foreground pixels · Otsu · BLOB count after close+erode · 0.75 quantile of mean B · false positives · % first 3 PCs · 🖼 PCA scatter · 🖼 selected BLOBs · 🖼 furthest pair
- 2024-1 · [Red flowers on the balcony (standalone question)](../Exams/2024-1-spring/my-solution.ipynb) · p[42](../Exams/2024-1-spring/2024-1-spring.pdf#page=42) · median filter + threshold count
- 2023-2 · [Holiday photo](../Exams/2023-2-fall/my-solution.ipynb) · p[4–6](../Exams/2023-2-fall/2023-2-fall.pdf#page=4) · foreground pixels · max abs Prewitt · mean after stretch
- 2023-1 · [Cardboard boxes](../Exams/2023-1-spring/my-solution.ipynb) · p[14](../Exams/2023-1-spring/2023-1-spring.pdf#page=14) · foreground pixels after HSV + dilation
- 2023-1 · [Book letters](../Exams/2023-1-spring/my-solution.ipynb) · p[23–25](../Exams/2023-1-spring/2023-1-spring.pdf#page=23) · eroded foreground · median filter value · letters left
- 2023-1 · [Concert lights](../Exams/2023-1-spring/my-solution.ipynb) · p[36](../Exams/2023-1-spring/2023-1-spring.pdf#page=36) · % foreground and Otsu after rotation
- 2022-2 · [Parking lot](../Exams/2022-2-fall/my-solution.ipynb) · p[12–13](../Exams/2022-2-fall/2022-2-fall.pdf#page=12) · 🖼 binary image · Otsu after stretch
- 2022-2 · [Rocket Prewitt](../Exams/2022-2-fall/my-solution.ipynb) · p[16](../Exams/2022-2-fall/2022-2-fall.pdf#page=16) · white pixels
- 2022-2 · [Rocket Gaussian filter](../Exams/2022-2-fall/my-solution.ipynb) · p[37](../Exams/2022-2-fall/2022-2-fall.pdf#page=37) · pixel value
- 2022-2 · [Car tracking HSV](../Exams/2022-2-fall/my-solution.ipynb) · p[39](../Exams/2022-2-fall/2022-2-fall.pdf#page=39) · foreground after erosion
- 2022-1 · [Car pixels](../Exams/2022-1-spring/my-solution.ipynb) · p[16](../Exams/2022-1-spring/2022-1-spring.pdf#page=16) · foreground pixels
- 2021-2 · [Morphology](../Exams/2021-2-fall/my-solution.ipynb) · p[11](../Exams/2021-2-fall/2021-2-fall.pdf#page=11) · 🖼 result
- 2021-2 · [Prewitt filter on the HSV S channel](../Exams/2021-2-fall/my-solution.ipynb) · p[16–17](../Exams/2021-2-fall/2021-2-fall.pdf#page=16) · 🖼 filtered S channel
- 2021-2 · [Histogram stretch](../Exams/2021-2-fall/my-solution.ipynb) · p[18](../Exams/2021-2-fall/2021-2-fall.pdf#page=18) · pixel value
- 2021-1 · [Histogram stretch](../Exams/2021-1-spring/my-solution.ipynb) · p[4](../Exams/2021-1-spring/2021-1-spring.pdf#page=4) · mean after stretch
- 2021-1 · [Erosion](../Exams/2021-1-spring/my-solution.ipynb) · p[5–6](../Exams/2021-1-spring/2021-1-spring.pdf#page=5) · foreground pixels
- 2021-1 · [Filters](../Exams/2021-1-spring/my-solution.ipynb) · p[8–9](../Exams/2021-1-spring/2021-1-spring.pdf#page=8) · median and filter pixel values

### 02 CT segmentation + DICE

Guide: [02-ct-segmentation](guides/02-ct-segmentation.md) · Exercise: [lect-6](../Exercises/lecture06/lect-6.ipynb) §1, §4–6 (spleen finder, DICE, test set)

- 2025-2 · [Change detection on computed tomography](../Exams/2025-2-fall/my-solution.ipynb) · p[19–22](../Exams/2025-2-fall/2025-2-fall.pdf#page=19) · background max · changed pixels · DICE · largest overlap BLOB
- 2025-1 · [Statistical analysis of chest CT scans](../Exams/2025-1-spring/my-solution.ipynb) · p[28–34](../Exams/2025-1-spring/2025-1-spring.pdf#page=28) · 🖼 PCA scatter · BLOBs before filter · DICE · closest slice in PCA · kept BLOB perimeter
- 2024-2 · [Finding the kidneys in computed tomography scans](../Exams/2024-2-fall/my-solution.ipynb) · p[3–6](../Exams/2024-2-fall/2024-2-fall.pdf#page=3) · minimum area for filtering · DICE · area in cm² · median HU
- 2024-1 · [Spine analysis on computed tomography scans](../Exams/2024-1-spring/my-solution.ipynb) · p[18–23](../Exams/2024-1-spring/2024-1-spring.pdf#page=18) · 🖼 HU histogram · mean/std HU · min/max area · DICE
- 2023-2 · [Heart CT](../Exams/2023-2-fall/my-solution.ipynb) · p[19–22](../Exams/2023-2-fall/2023-2-fall.pdf#page=19) · class range μ ± 3σ · BLOBs before filter · DICE · min-distance limit
- 2023-1 · [Abdominal CT](../Exams/2023-1-spring/my-solution.ipynb) · p[3–5](../Exams/2023-1-spring/2023-1-spring.pdf#page=3) · mean HU kidneys · limits μ ± σ · DICE
- 2022-2 · [Kidney CT](../Exams/2022-2-fall/my-solution.ipynb) · p[3–4](../Exams/2022-2-fall/2022-2-fall.pdf#page=3) · min-distance thresholds · DICE
- 2022-1 · [Aorta CT](../Exams/2022-1-spring/my-solution.ipynb) · p[6–8](../Exams/2022-1-spring/2022-1-spring.pdf#page=6) · mean/std · area in mm² · parametric threshold
- 2022-1 · [Registration](../Exams/2022-1-spring/my-solution.ipynb) · p[34–35](../Exams/2022-1-spring/2022-1-spring.pdf#page=34) · DICE · landmark distance
- 2021-2 · [Box segmentation](../Exams/2021-2-fall/my-solution.ipynb) · p[24](../Exams/2021-2-fall/2021-2-fall.pdf#page=24) · DICE
- 2021-1 · [CT threshold](../Exams/2021-1-spring/my-solution.ipynb) · p[16](../Exams/2021-1-spring/2021-1-spring.pdf#page=16) · foreground pixels

### 03 BLOB analysis

Guide: [03-blob-analysis](guides/03-blob-analysis.md) · Exercise: [lect-5](../Exercises/lecture05/lect-5.ipynb) §1–2 (LEGO, cell counting: area + circularity)

- 2025-2 · [Candy sorting](../Exams/2025-2-fall/my-solution.ipynb) · p[3–15](../Exams/2025-2-fall/2025-2-fall.pdf#page=3) · foreground pixels · Otsu · BLOB count after close+erode · 0.75 quantile of mean B · false positives · % first 3 PCs · 🖼 PCA scatter · 🖼 selected BLOBs · 🖼 furthest pair
- 2025-2 · [Candy quality control](../Exams/2025-2-fall/my-solution.ipynb) · p[24–28](../Exams/2025-2-fall/2025-2-fall.pdf#page=24) · BLOB count · candidates by circularity · centroid distance mean/std · average crop colour · most different pair
- 2025-1 · [Letter recognition](../Exams/2025-1-spring/my-solution.ipynb) · p[12–14](../Exams/2025-1-spring/2025-1-spring.pdf#page=12) · letters left · BLOB count · BLOBs with perimeter > 15
- 2025-1 · [Change detection in video](../Exams/2025-1-spring/my-solution.ipynb) · p[16–21](../Exams/2025-1-spring/2025-1-spring.pdf#page=16) · BLOBs in change image · background max · 🖼 change image · changed pixels
- 2024-2 · [Cell analysis](../Exams/2024-2-fall/my-solution.ipynb) · p[29–31](../Exams/2024-2-fall/2024-2-fall.pdf#page=29) · BLOB count · centroid distance · sensitivity → missed cells
- 2023-2 · [HSV change detection](../Exams/2023-2-fall/my-solution.ipynb) · p[13–15](../Exams/2023-2-fall/2023-2-fall.pdf#page=13) · largest BLOB area · threshold (mean + 2·std) · changed pixels
- 2023-1 · [Book letters](../Exams/2023-1-spring/my-solution.ipynb) · p[23–25](../Exams/2023-1-spring/2023-1-spring.pdf#page=23) · eroded foreground · median filter value · letters left
- 2022-2 · [Mini figures](../Exams/2022-2-fall/my-solution.ipynb) · p[22–23](../Exams/2022-2-fall/2022-2-fall.pdf#page=22) · BLOBs above area · largest BLOB perimeter
- 2021-2 · [BLOBs](../Exams/2021-2-fall/my-solution.ipynb) · p[14–15](../Exams/2021-2-fall/2021-2-fall.pdf#page=14) · count after border removal · count after filter
- 2021-2 · [BLOB area filter](../Exams/2021-2-fall/my-solution.ipynb) · p[20](../Exams/2021-2-fall/2021-2-fall.pdf#page=20) · count
- 2021-1 · [BLOBs](../Exams/2021-1-spring/my-solution.ipynb) · p[10–12](../Exams/2021-1-spring/2021-1-spring.pdf#page=10) · foreground after border removal · count · letters left

### 04 Pixel classifiers

Guide: [04-pixel-classifiers](guides/04-pixel-classifiers.md) · Exercise: [lect-6](../Exercises/lecture06/lect-6.ipynb) §2–3 (minimum distance, parametric)

- 2025-2 · [Tiger identification](../Exams/2025-2-fall/my-solution.ipynb) · p[30–33](../Exams/2025-2-fall/2025-2-fall.pdf#page=30) · 🖼 parametric result · LDA posterior at a pixel
- 2025-1 · [Car navigation](../Exams/2025-1-spring/my-solution.ipynb) · p[39–44](../Exams/2025-1-spring/2025-1-spring.pdf#page=39) · 🖼 background set to 255 · background class range
- 2024-2 · [Game dice](../Exams/2024-2-fall/my-solution.ipynb) · p[33–34](../Exams/2024-2-fall/2024-2-fall.pdf#page=33) · 🖼 which ROIs (min-distance) · parametric threshold
- 2024-1 · [Analysis of zebra stripe patterns](../Exams/2024-1-spring/my-solution.ipynb) · p[25–27](../Exams/2024-1-spring/2024-1-spring.pdf#page=25) · white pixels in mask · class range · Gaussian mean/std
- 2023-2 · [Heart CT](../Exams/2023-2-fall/my-solution.ipynb) · p[19–22](../Exams/2023-2-fall/2023-2-fall.pdf#page=19) · class range μ ± 3σ · BLOBs before filter · DICE · min-distance limit
- 2022-2 · [Kidney CT](../Exams/2022-2-fall/my-solution.ipynb) · p[3–4](../Exams/2022-2-fall/2022-2-fall.pdf#page=3) · min-distance thresholds · DICE
- 2022-2 · [Cows and sheep](../Exams/2022-2-fall/my-solution.ipynb) · p[19–20](../Exams/2022-2-fall/2022-2-fall.pdf#page=19) · min-distance threshold · Gaussian values
- 2022-1 · [Aorta CT](../Exams/2022-1-spring/my-solution.ipynb) · p[6–8](../Exams/2022-1-spring/2022-1-spring.pdf#page=6) · mean/std · area in mm² · parametric threshold
- 2022-1 · [Grain classifier](../Exams/2022-1-spring/my-solution.ipynb) · p[37–38](../Exams/2022-1-spring/2022-1-spring.pdf#page=37) · parametric and min-distance thresholds
- 2021-2 · [Spleen classifier](../Exams/2021-2-fall/my-solution.ipynb) · p[19](../Exams/2021-2-fall/2021-2-fall.pdf#page=19) · min-distance range
- 2021-2 · [Road and sky](../Exams/2021-2-fall/my-solution.ipynb) · p[25–26](../Exams/2021-2-fall/2021-2-fall.pdf#page=25) · min-distance and parametric ranges (pen and paper)
- 2021-1 · [NASA dust classifier](../Exams/2021-1-spring/my-solution.ipynb) · p[18–19](../Exams/2021-1-spring/2021-1-spring.pdf#page=18) · min-distance and parametric thresholds

### 05 PCA on a table of numbers

Guide: [05-pca-table](guides/05-pca-table.md) · Exercise: [lect-1b](../Exercises/lecture01b/lect-1b.ipynb) §1–3 (iris: covariance, PCA by hand and with sklearn)

- 2025-2 · [Candy sorting](../Exams/2025-2-fall/my-solution.ipynb) · p[3–15](../Exams/2025-2-fall/2025-2-fall.pdf#page=3) · foreground pixels · Otsu · BLOB count after close+erode · 0.75 quantile of mean B · false positives · % first 3 PCs · 🖼 PCA scatter · 🖼 selected BLOBs · 🖼 furthest pair
- 2024-2 · [Analysis of breast cancer data](../Exams/2024-2-fall/my-solution.ipynb) · p[36–40](../Exams/2024-2-fall/2024-2-fall.pdf#page=36) · number classified positive · accuracy · class means on PC1 · 🖼 scatter · features/observations
- 2024-1 · [Statistical analysis of wine measurements](../Exams/2024-1-spring/my-solution.ipynb) · p[3–7](../Exams/2024-1-spring/2024-1-spring.pdf#page=3) · class mean difference on PC1 · PC1 range · first value after scaling · mean of covariance · % first 5 PCs
- 2023-2 · [Pistachio PCA](../Exams/2023-2-fall/my-solution.ipynb) · p[24–27](../Exams/2023-2-fall/2023-2-fall.pdf#page=24) · sum of squared projection · smallest std · components for 97% · max abs covariance
- 2023-1 · [Glass PCA](../Exams/2023-1-spring/my-solution.ipynb) · p[7–10](../Exams/2023-1-spring/2023-1-spring.pdf#page=7) · % first 3 PCs · covariance (0,0) · first value after scaling · max abs projection
- 2022-2 · [Car PCA](../Exams/2022-2-fall/my-solution.ipynb) · p[25–28](../Exams/2022-2-fall/2022-2-fall.pdf#page=25) · data matrix value · % first 2 PCs · abs projection · 🖼 pairplot
- 2022-1 · [Football PCA](../Exams/2022-1-spring/my-solution.ipynb) · p[29–30](../Exams/2022-1-spring/2022-1-spring.pdf#page=29) · max abs projection · 🖼 explained variance
- 2021-2 · [Pizza nutrient PCA](../Exams/2021-2-fall/my-solution.ipynb) · p[2–3](../Exams/2021-2-fall/2021-2-fall.pdf#page=2) · components for 95% · synthesized pizza value
- 2021-1 · [Iris PCA](../Exams/2021-1-spring/my-solution.ipynb) · p[2–3](../Exams/2021-1-spring/2021-1-spring.pdf#page=2) · % first 2 PCs · projected first flower

### 06 PCA on images

Guide: [06-pca-images](guides/06-pca-images.md) · Exercise: [lect-8](../Exercises/lecture08/lect-8.ipynb) §1–7 (cats: mean image, SSD, PCA space, synthesis)

- 2025-2 · [Candy quality control](../Exams/2025-2-fall/my-solution.ipynb) · p[24–28](../Exams/2025-2-fall/2025-2-fall.pdf#page=24) · BLOB count · candidates by circularity · centroid distance mean/std · average crop colour · most different pair
- 2025-1 · [Statistical analysis of chest CT scans](../Exams/2025-1-spring/my-solution.ipynb) · p[28–34](../Exams/2025-1-spring/2025-1-spring.pdf#page=28) · 🖼 PCA scatter · BLOBs before filter · DICE · closest slice in PCA · kept BLOB perimeter
- 2024-2 · [Sorting screws and bolts using machine vision](../Exams/2024-2-fall/my-solution.ipynb) · p[15–20](../Exams/2024-2-fall/2024-2-fall.pdf#page=15) · components for 44% · closest pair · 🖼 PC1 extremes · distance in PCA space · 🖼 PCA scatter
- 2024-1 · [Flower design using principal component analysis (PCA)](../Exams/2024-1-spring/my-solution.ipynb) · p[9–16](../Exams/2024-1-spring/2024-1-spring.pdf#page=9) · 🖼 synthesized variation · 🖼 average · furthest pair on PC1 · % PC1 · 🖼 closest on PC2
- 2023-2 · [Fish image PCA](../Exams/2023-2-fall/my-solution.ipynb) · p[35–37](../Exams/2023-2-fall/2023-2-fall.pdf#page=35) · % first 2 PCs · SSD between two photos · furthest in PCA space
- 2023-1 · [Pizza image PCA](../Exams/2023-1-spring/my-solution.ipynb) · p[30–34](../Exams/2023-1-spring/2023-1-spring.pdf#page=30) · furthest from average · % PC1 · PC1 extremes · closest to new photo
- 2022-1 · [Spoon image PCA](../Exams/2022-1-spring/my-solution.ipynb) · p[18–20](../Exams/2022-1-spring/2022-1-spring.pdf#page=18) · average pixel · % PC1 · PCA coordinates
- 2021-2 · [Orchid image PCA](../Exams/2021-2-fall/my-solution.ipynb) · p[4–10](../Exams/2021-2-fall/2021-2-fall.pdf#page=4) · 🖼 thresholded average · PC as image value · projected value
- 2021-1 · [Image PCA](../Exams/2021-1-spring/my-solution.ipynb) · p[7](../Exams/2021-1-spring/2021-1-spring.pdf#page=7) · % PC1

### 07 Change detection

Guide: [07-change-detection](guides/07-change-detection.md) · Exercise: [lect-2b](../Exercises/lecture02b/lect-2b.ipynb) §1–2 (differencing, background subtraction)

- 2025-2 · [Change detection on computed tomography](../Exams/2025-2-fall/my-solution.ipynb) · p[19–22](../Exams/2025-2-fall/2025-2-fall.pdf#page=19) · background max · changed pixels · DICE · largest overlap BLOB
- 2025-1 · [Change detection in video](../Exams/2025-1-spring/my-solution.ipynb) · p[16–21](../Exams/2025-1-spring/2025-1-spring.pdf#page=16) · BLOBs in change image · background max · 🖼 change image · changed pixels
- 2023-2 · [HSV change detection](../Exams/2023-2-fall/my-solution.ipynb) · p[13–15](../Exams/2023-2-fall/2023-2-fall.pdf#page=13) · largest BLOB area · threshold (mean + 2·std) · changed pixels
- 2023-1 · [Video change detection](../Exams/2023-1-spring/my-solution.ipynb) · p[20–21](../Exams/2023-1-spring/2023-1-spring.pdf#page=20) · changed pixels · background region mean
- 2022-2 · [Warehouse video](../Exams/2022-2-fall/my-solution.ipynb) · p[41–42](../Exams/2022-2-fall/2022-2-fall.pdf#page=41) · fps · % changed

### 08 Gradient descent

Guide: [08-gradient-descent](guides/08-gradient-descent.md) · Exercise: none in the repo (lectures 10–12 not done yet)

- 2025-2 · [Finding objects using gradient descent](../Exams/2025-2-fall/my-solution.ipynb) · p[41–42](../Exams/2025-2-fall/2025-2-fall.pdf#page=41) · p(1) · step distance D after 40 iterations
- 2025-1 · [Gradient descent](../Exams/2025-1-spring/my-solution.ipynb) · p[35](../Exams/2025-1-spring/2025-1-spring.pdf#page=35) · 🖼 which step size
- 2024-2 · [Gradient descent](../Exams/2024-2-fall/my-solution.ipynb) · p[24–27](../Exams/2024-2-fall/2024-2-fall.pdf#page=24) · 🖼 path · iterations until c < 2
- 2024-1 · [Image registration using gradient descent](../Exams/2024-1-spring/my-solution.ipynb) · p[29–30](../Exams/2024-1-spring/2024-1-spring.pdf#page=29) · x1 after 5 iterations · iterations until C < 0.2

### 09 LDA

Guide: [09-lda](guides/09-lda.md) · Exercise: [lect-6b](../Exercises/lecture06b/lect-6b.ipynb) (LDA on T1 + T2 brain MRI)

- 2025-2 · [Tiger identification](../Exams/2025-2-fall/my-solution.ipynb) · p[30–33](../Exams/2025-2-fall/2025-2-fall.pdf#page=30) · 🖼 parametric result · LDA posterior at a pixel
- 2024-2 · [Traffic jam analysis](../Exams/2024-2-fall/my-solution.ipynb) · p[8–12](../Exams/2024-2-fall/2024-2-fall.pdf#page=8) · 🖼 scatter · misclassified samples · rain count
- 2024-1 · [Sorting plastic using linear discriminant analysis](../Exams/2024-1-spring/my-solution.ipynb) · p[32–33](../Exams/2024-1-spring/2024-1-spring.pdf#page=32) · y(x) + class · 🖼 scatter
- 2022-2 · [LDA pen and paper](../Exams/2022-2-fall/my-solution.ipynb) · p[17](../Exams/2022-2-fall/2022-2-fall.pdf#page=17) · y(x) + class
- 2022-1 · [Volcano LDA](../Exams/2022-1-spring/my-solution.ipynb) · p[26–27](../Exams/2022-1-spring/2022-1-spring.pdf#page=26) · posterior of misclassified · count
- 2021-1 · [Mushroom LDA](../Exams/2021-1-spring/my-solution.ipynb) · p[23](../Exams/2021-1-spring/2021-1-spring.pdf#page=23) · posterior probability

### 10 NCC

Guide: [10-ncc](guides/10-ncc.md) · Exercise: none in the repo (lectures 10–12 not done yet)

- 2025-2 · [Registration of 3D microscopy images](../Exams/2025-2-fall/my-solution.ipynb) · p[35–38](../Exams/2025-2-fall/2025-2-fall.pdf#page=35) · 🖼 stitched ortho view · NCC in degrees
- 2025-1 · [Animal similarity](../Exams/2025-1-spring/my-solution.ipynb) · p[6–8](../Exams/2025-1-spring/2025-1-spring.pdf#page=6) · NCC angle · NCC · 🖼 histogram
- 2024-1 · [3D image registration](../Exams/2024-1-spring/my-solution.ipynb) · p[37–40](../Exams/2024-1-spring/2024-1-spring.pdf#page=37) · 🖼 mask · NCC in mask · 🖼 rotated volume
- 2021-1 · [NCC template](../Exams/2021-1-spring/my-solution.ipynb) · p[21](../Exams/2021-1-spring/2021-1-spring.pdf#page=21) · NCC at a pixel

### 11 Landmark registration

Guide: [11-landmark-registration](guides/11-landmark-registration.md) · Exercise: [lect-7](../Exercises/lecture07/lect-7.ipynb) §6–7 (landmarks, F before/after)

- 2025-1 · [Pedestrian registration](../Exams/2025-1-spring/my-solution.ipynb) · p[3–4](../Exams/2025-1-spring/2025-1-spring.pdf#page=3) · translation component · SSD after translation
- 2024-2 · [Cell analysis](../Exams/2024-2-fall/my-solution.ipynb) · p[29–31](../Exams/2024-2-fall/2024-2-fall.pdf#page=29) · BLOB count · centroid distance · sensitivity → missed cells
- 2023-2 · [Stick person landmarks](../Exams/2023-2-fall/my-solution.ipynb) · p[31–33](../Exams/2023-2-fall/2023-2-fall.pdf#page=31) · optimal translation · SSD before · rotation
- 2023-1 · [Shoe landmarks](../Exams/2023-1-spring/my-solution.ipynb) · p[16–18](../Exams/2023-1-spring/2023-1-spring.pdf#page=16) · blue difference after warp · scale · change in F
- 2022-2 · [Rocket landmarks](../Exams/2022-2-fall/my-solution.ipynb) · p[34–36](../Exams/2022-2-fall/2022-2-fall.pdf#page=34) · pixel after warp · F before · F after
- 2022-1 · [Registration](../Exams/2022-1-spring/my-solution.ipynb) · p[34–35](../Exams/2022-1-spring/2022-1-spring.pdf#page=34) · DICE · landmark distance
- 2021-2 · [Landmarks](../Exams/2021-2-fall/my-solution.ipynb) · p[21–22](../Exams/2021-2-fall/2021-2-fall.pdf#page=21) · centroid distance · RGB after warp
- 2021-1 · [Cat landmarks](../Exams/2021-1-spring/my-solution.ipynb) · p[13–14](../Exams/2021-1-spring/2021-1-spring.pdf#page=13) · SSD · 🖼 result

### 12 2D transforms

Guide: [12-2d-transforms](guides/12-2d-transforms.md) · Exercise: [lect-7](../Exercises/lecture07/lect-7.ipynb) §1–5 (rotate options, Euclidean, inverse, similarity, swirl)

- 2025-1 · [Satellite image transformations](../Exams/2025-1-spring/my-solution.ipynb) · p[24–26](../Exams/2025-1-spring/2025-1-spring.pdf#page=24) · matrix element (0,0) · bilinear mean · transformed points
- 2023-1 · [Concert lights](../Exams/2023-1-spring/my-solution.ipynb) · p[36](../Exams/2023-1-spring/2023-1-spring.pdf#page=36) · % foreground and Otsu after rotation
- 2022-2 · [Rotation](../Exams/2022-2-fall/my-solution.ipynb) · p[38](../Exams/2022-2-fall/2022-2-fall.pdf#page=38) · RGB value after rotation
- 2022-1 · [Transform matrix](../Exams/2022-1-spring/my-solution.ipynb) · p[21](../Exams/2022-1-spring/2022-1-spring.pdf#page=21) · transformed point

### 13 3D registration

Guide: [13-3d-registration](guides/13-3d-registration.md) · Exercise: [lect-9](../Exercises/lecture09/lect-9.ipynb) §1–6 (ortho view, rotation matrix, registration, combining transforms)

- 2025-2 · [Registration of 3D microscopy images](../Exams/2025-2-fall/my-solution.ipynb) · p[35–38](../Exams/2025-2-fall/2025-2-fall.pdf#page=35) · 🖼 stitched ortho view · NCC in degrees
- 2024-1 · [3D image registration](../Exams/2024-1-spring/my-solution.ipynb) · p[37–40](../Exams/2024-1-spring/2024-1-spring.pdf#page=37) · 🖼 mask · NCC in mask · 🖼 rotated volume
- 2023-2 · [3D MRI registration](../Exams/2023-2-fall/my-solution.ipynb) · p[8–11](../Exams/2023-2-fall/2023-2-fall.pdf#page=8) · 🖼 apply matrix · Euler parameters · MSE in mask
- 2023-1 · [3D roll/yaw](../Exams/2023-1-spring/my-solution.ipynb) · p[12](../Exams/2023-1-spring/2023-1-spring.pdf#page=12) · 🖼 affine matrix

### 14 Metrics

Guide: [14-metrics](guides/14-metrics.md) · Exercise: none in the repo (lectures 10–12 not done yet)

- 2024-2 · [Cell analysis](../Exams/2024-2-fall/my-solution.ipynb) · p[29–31](../Exams/2024-2-fall/2024-2-fall.pdf#page=29) · BLOB count · centroid distance · sensitivity → missed cells
- 2024-2 · [Analysis of breast cancer data](../Exams/2024-2-fall/my-solution.ipynb) · p[36–40](../Exams/2024-2-fall/2024-2-fall.pdf#page=36) · number classified positive · accuracy · class means on PC1 · 🖼 scatter · features/observations

### 15 Theory

Guide: [15-theory](guides/15-theory.md) · Exercise: [lect-10](../Exercises/lecture10/lect-10.ipynb) §2 (Haar feature, integral image), §6 (three past exam questions)

- 2025-1 · [Theory](../Exams/2025-1-spring/my-solution.ipynb) · p[22](../Exams/2025-1-spring/2025-1-spring.pdf#page=22) · false statement
- 2025-1 · [Tea bag print quality](../Exams/2025-1-spring/my-solution.ipynb) · p[37](../Exams/2025-1-spring/2025-1-spring.pdf#page=37) · which pipeline
- 2024-2 · [Skier tracking](../Exams/2024-2-fall/my-solution.ipynb) · p[13](../Exams/2024-2-fall/2024-2-fall.pdf#page=13) · which components
- 2022-2 · [Face detection](../Exams/2022-2-fall/my-solution.ipynb) · p[9–10](../Exams/2022-2-fall/2022-2-fall.pdf#page=9) · Haar feature value · integral image value
- 2022-1 · [Compression](../Exams/2022-1-spring/my-solution.ipynb) · p[10–12](../Exams/2022-1-spring/2022-1-spring.pdf#page=10) · chain code · gray-scale run-length · binary run-length
- 2022-1 · [Parking signs](../Exams/2022-1-spring/my-solution.ipynb) · p[39](../Exams/2022-1-spring/2022-1-spring.pdf#page=39) · which approach
- 2021-2 · [Plant system](../Exams/2021-2-fall/my-solution.ipynb) · p[28](../Exams/2021-2-fall/2021-2-fall.pdf#page=28) · which components

### 16 Frame rate, bandwidth and camera size

Guide: [16-frame-rate-camera](guides/16-frame-rate-camera.md) · Exercise: [lect-2](../Exercises/lecture02/lect-2.ipynb) §1–2 (lens formula, field of view)

- 2023-2 · [Turtle video frame rate](../Exams/2023-2-fall/my-solution.ipynb) · p[2](../Exams/2023-2-fall/2023-2-fall.pdf#page=2) · system fps
- 2023-1 · [Surveillance frame rate](../Exams/2023-1-spring/my-solution.ipynb) · p[27–28](../Exams/2023-1-spring/2023-1-spring.pdf#page=27) · system fps · bandwidth
- 2022-2 · [Warehouse video](../Exams/2022-2-fall/my-solution.ipynb) · p[41–42](../Exams/2022-2-fall/2022-2-fall.pdf#page=41) · fps · % changed
- 2021-2 · [Ball camera](../Exams/2021-2-fall/my-solution.ipynb) · p[23](../Exams/2021-2-fall/2021-2-fall.pdf#page=23) · physical diameter
- 2021-1 · [Fish camera](../Exams/2021-1-spring/my-solution.ipynb) · p[22](../Exams/2021-1-spring/2021-1-spring.pdf#page=22) · width in pixels

### 17 Dynamic programming path and Hough transform

Guide: [17-dp-hough](guides/17-dp-hough.md) · Exercise: [lect-11](../Exercises/lecture11/lect-11.ipynb) §1–4 (accumulator + backtracking, PCB paths, seam carving, polar resampling)

- 2025-2 · [Fundus vessel tracing](../Exams/2025-2-fall/my-solution.ipynb) · p[39](../Exams/2025-2-fall/2025-2-fall.pdf#page=39) · DP cost at a column
- 2023-2 · [Stick person Hough](../Exams/2023-2-fall/my-solution.ipynb) · p[16](../Exams/2023-2-fall/2023-2-fall.pdf#page=16) · which (θ, ρ) set
- 2022-2 · [Hough points](../Exams/2022-2-fall/my-solution.ipynb) · p[5](../Exams/2022-2-fall/2022-2-fall.pdf#page=5) · which points cross
- 2022-2 · [DP path](../Exams/2022-2-fall/my-solution.ipynb) · p[6](../Exams/2022-2-fall/2022-2-fall.pdf#page=6) · min of last accumulator row
- 2022-1 · [DP path](../Exams/2022-1-spring/my-solution.ipynb) · p[3–4](../Exams/2022-1-spring/2022-1-spring.pdf#page=3) · 🖼 optimal path · median accumulator on path
- 2022-1 · [Hough lines](../Exams/2022-1-spring/my-solution.ipynb) · p[23–24](../Exams/2022-1-spring/2022-1-spring.pdf#page=23) · which line · points on a line
- 2021-2 · [Back-tracing](../Exams/2021-2-fall/my-solution.ipynb) · p[27](../Exams/2021-2-fall/2021-2-fall.pdf#page=27) · DP backtrack value


## Weekly exercises

The course's weekly exercises (`Exercises/`), with the exam topics they practise. Same lists as the "Exercise:" lines above.

| Lecture | Notebook | Sections | § |
|---|---|---|---|
| 1 | [lect-1](../Exercises/lecture01/lect-1.ipynb) | image handling, colour maps, histograms, coordinates, colour channels, DICOM | basics, 1 |
| 1b | [lect-1b](../Exercises/lecture01b/lect-1b.ipynb) | iris data: covariance, PCA by hand and with sklearn | 5 |
| 2 | [lect-2](../Exercises/lecture02/lect-2.ipynb) | camera angle (`atan2`), lens formula, CCD size | 16 |
| 2b | [lect-2b](../Exercises/lecture02b/lect-2b.ipynb) | image differencing, background subtraction (webcam script) | 7 |
| 3 | [lect-3](../Exercises/lecture03/lect-3.ipynb) | type conversion, histogram stretch, gamma, thresholding, Otsu, RGB/HSV sign detection | 1 |
| 4 | [lect-4](../Exercises/lecture04/lect-4.ipynb) | correlation, border handling, mean/median/Gaussian, Prewitt, edge detection | 1 |
| 4b | [lect-4b](../Exercises/lecture04b/lect-4b.ipynb) | erosion, dilation, opening, closing, outlines | 1 |
| 5 | [lect-5](../Exercises/lecture05/lect-5.ipynb) | BLOB analysis: clear border, label, area, perimeter, circularity | 3 |
| 6 | [lect-6](../Exercises/lecture06/lect-6.ipynb) | CT: minimum distance and parametric classifiers, spleen finder, DICE | 2, 4 |
| 6b | [lect-6b](../Exercises/lecture06b/lect-6b.ipynb) | LDA with two features (T1 + T2), posterior > 0.5 | 9 |
| 7 | [lect-7](../Exercises/lecture07/lect-7.ipynb) | rotate, Euclidean / similarity transforms, inverse, swirl, landmark registration | 11, 12 |
| 8 | [lect-8](../Exercises/lecture08/lect-8.ipynb) | cats: data matrix, mean image, SSD, PCA, synthesis, closest in PCA space | 6 |
| 9 | [lect-9](../Exercises/lecture09/lect-9.ipynb) | 3D: ortho view, rotation matrix, SimpleITK registration, combining transforms, noise | 13 |
| 10 | [lect-10](../Exercises/lecture10/lect-10.ipynb) | Viola-Jones: cascade classifier, Haar features, integral image, webcam face detection, exam questions | 15 |
| 11 | [lect-11](../Exercises/lecture11/lect-11.ipynb) | dynamic programming: accumulator, backtracking, PCB connectivity, seam carving, polar resampling | 17 |

The course has no exercise for §8 gradient descent, §10 NCC or §14 metrics. Each lecture folder also holds the course's own
`course-solution.ipynb` and (most lectures) `course-imports.md`: compare your answers with them.

---

## 2025-2 fall (02503) · data in repo

Notebook: [my-solution.ipynb](../Exams/2025-2-fall/my-solution.ipynb)

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Candy sorting | [3–15](../Exams/2025-2-fall/2025-2-fall.pdf#page=3) | foreground pixels · Otsu · BLOB count after close+erode · 0.75 quantile of mean B · false positives · % first 3 PCs · 🖼 PCA scatter · 🖼 selected BLOBs · 🖼 furthest pair | 3, 1, 5 |
| Change detection on computed tomography | [19–22](../Exams/2025-2-fall/2025-2-fall.pdf#page=19) | background max · changed pixels · DICE · largest overlap BLOB | 7, 2 |
| Candy quality control | [24–28](../Exams/2025-2-fall/2025-2-fall.pdf#page=24) | BLOB count · candidates by circularity · centroid distance mean/std · average crop colour · most different pair | 3, 6 |
| Tiger identification | [30–33](../Exams/2025-2-fall/2025-2-fall.pdf#page=30) | 🖼 parametric result · LDA posterior at a pixel | 4, 9 |
| Registration of 3D microscopy images | [35–38](../Exams/2025-2-fall/2025-2-fall.pdf#page=35) | 🖼 stitched ortho view · NCC in degrees | 13, 10 |
| Fundus vessel tracing | [39](../Exams/2025-2-fall/2025-2-fall.pdf#page=39) | DP cost at a column | 17 |
| Finding objects using gradient descent | [41–42](../Exams/2025-2-fall/2025-2-fall.pdf#page=41) | p(1) · step distance D after 40 iterations | 8 |

## 2025-1 spring

Notebook: [my-solution.ipynb](../Exams/2025-1-spring/my-solution.ipynb)

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Pedestrian registration | [3–4](../Exams/2025-1-spring/2025-1-spring.pdf#page=3) | translation component · SSD after translation | 11 |
| Animal similarity | [6–8](../Exams/2025-1-spring/2025-1-spring.pdf#page=6) | NCC angle · NCC · 🖼 histogram | 10 |
| Letter recognition | [12–14](../Exams/2025-1-spring/2025-1-spring.pdf#page=12) | letters left · BLOB count · BLOBs with perimeter > 15 | 3 |
| Change detection in video | [16–21](../Exams/2025-1-spring/2025-1-spring.pdf#page=16) | BLOBs in change image · background max · 🖼 change image · changed pixels | 7, 3 |
| Theory | [22](../Exams/2025-1-spring/2025-1-spring.pdf#page=22) | false statement | 15 |
| Satellite image transformations | [24–26](../Exams/2025-1-spring/2025-1-spring.pdf#page=24) | matrix element (0,0) · bilinear mean · transformed points | 12 |
| Statistical analysis of chest CT scans | [28–34](../Exams/2025-1-spring/2025-1-spring.pdf#page=28) | 🖼 PCA scatter · BLOBs before filter · DICE · closest slice in PCA · kept BLOB perimeter | 6, 2 |
| Gradient descent | [35](../Exams/2025-1-spring/2025-1-spring.pdf#page=35) | 🖼 which step size | 8 |
| Tea bag print quality | [37](../Exams/2025-1-spring/2025-1-spring.pdf#page=37) | which pipeline | 15 |
| Car navigation | [39–44](../Exams/2025-1-spring/2025-1-spring.pdf#page=39) | 🖼 background set to 255 · background class range | 4 |

## 2024-2 fall

Notebook: [my-solution.ipynb](../Exams/2024-2-fall/my-solution.ipynb)

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Finding the kidneys in computed tomography scans | [3–6](../Exams/2024-2-fall/2024-2-fall.pdf#page=3) | minimum area for filtering · DICE · area in cm² · median HU | 2 |
| Traffic jam analysis | [8–12](../Exams/2024-2-fall/2024-2-fall.pdf#page=8) | 🖼 scatter · misclassified samples · rain count | 9 |
| Skier tracking | [13](../Exams/2024-2-fall/2024-2-fall.pdf#page=13) | which components | 15 |
| Sorting screws and bolts using machine vision | [15–20](../Exams/2024-2-fall/2024-2-fall.pdf#page=15) | components for 44% · closest pair · 🖼 PC1 extremes · distance in PCA space · 🖼 PCA scatter | 6 |
| Gradient descent | [24–27](../Exams/2024-2-fall/2024-2-fall.pdf#page=24) | 🖼 path · iterations until c < 2 | 8 |
| Cell analysis | [29–31](../Exams/2024-2-fall/2024-2-fall.pdf#page=29) | BLOB count · centroid distance · sensitivity → missed cells | 3, 11, 14 |
| Game dice | [33–34](../Exams/2024-2-fall/2024-2-fall.pdf#page=33) | 🖼 which ROIs (min-distance) · parametric threshold | 4 |
| Analysis of breast cancer data | [36–40](../Exams/2024-2-fall/2024-2-fall.pdf#page=36) | number classified positive · accuracy · class means on PC1 · 🖼 scatter · features/observations | 5, 14 |

## 2024-1 spring · data in repo

Notebook: [my-solution.ipynb](../Exams/2024-1-spring/my-solution.ipynb)

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Statistical analysis of wine measurements | [3–7](../Exams/2024-1-spring/2024-1-spring.pdf#page=3) | class mean difference on PC1 · PC1 range · first value after scaling · mean of covariance · % first 5 PCs | 5 |
| Flower design using principal component analysis (PCA) | [9–16](../Exams/2024-1-spring/2024-1-spring.pdf#page=9) | 🖼 synthesized variation · 🖼 average · furthest pair on PC1 · % PC1 · 🖼 closest on PC2 | 6 |
| Spine analysis on computed tomography scans | [18–23](../Exams/2024-1-spring/2024-1-spring.pdf#page=18) | 🖼 HU histogram · mean/std HU · min/max area · DICE | 2 |
| Analysis of zebra stripe patterns | [25–27](../Exams/2024-1-spring/2024-1-spring.pdf#page=25) | white pixels in mask · class range · Gaussian mean/std | 4 |
| Image registration using gradient descent | [29–30](../Exams/2024-1-spring/2024-1-spring.pdf#page=29) | x1 after 5 iterations · iterations until C < 0.2 | 8 |
| Sorting plastic using linear discriminant analysis | [32–33](../Exams/2024-1-spring/2024-1-spring.pdf#page=32) | y(x) + class · 🖼 scatter | 9 |
| 3D image registration | [37–40](../Exams/2024-1-spring/2024-1-spring.pdf#page=37) | 🖼 mask · NCC in mask · 🖼 rotated volume | 13, 10 |
| Red flowers on the balcony (standalone question) | [42](../Exams/2024-1-spring/2024-1-spring.pdf#page=42) | median filter + threshold count | 1 |

## 2023-2 fall · data in repo

Notebook: [my-solution.ipynb](../Exams/2023-2-fall/my-solution.ipynb)

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Turtle video frame rate | [2](../Exams/2023-2-fall/2023-2-fall.pdf#page=2) | system fps | 16 |
| Holiday photo | [4–6](../Exams/2023-2-fall/2023-2-fall.pdf#page=4) | foreground pixels · max abs Prewitt · mean after stretch | 1 |
| 3D MRI registration | [8–11](../Exams/2023-2-fall/2023-2-fall.pdf#page=8) | 🖼 apply matrix · Euler parameters · MSE in mask | 13 |
| HSV change detection | [13–15](../Exams/2023-2-fall/2023-2-fall.pdf#page=13) | largest BLOB area · threshold (mean + 2·std) · changed pixels | 7, 3 |
| Stick person Hough | [16](../Exams/2023-2-fall/2023-2-fall.pdf#page=16) | which (θ, ρ) set | 17 |
| Heart CT | [19–22](../Exams/2023-2-fall/2023-2-fall.pdf#page=19) | class range μ ± 3σ · BLOBs before filter · DICE · min-distance limit | 2, 4 |
| Pistachio PCA | [24–27](../Exams/2023-2-fall/2023-2-fall.pdf#page=24) | sum of squared projection · smallest std · components for 97% · max abs covariance | 5 |
| Stick person landmarks | [31–33](../Exams/2023-2-fall/2023-2-fall.pdf#page=31) | optimal translation · SSD before · rotation | 11 |
| Fish image PCA | [35–37](../Exams/2023-2-fall/2023-2-fall.pdf#page=35) | % first 2 PCs · SSD between two photos · furthest in PCA space | 6 |

## 2023-1 spring

Notebook: [my-solution.ipynb](../Exams/2023-1-spring/my-solution.ipynb)

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Abdominal CT | [3–5](../Exams/2023-1-spring/2023-1-spring.pdf#page=3) | mean HU kidneys · limits μ ± σ · DICE | 2 |
| Glass PCA | [7–10](../Exams/2023-1-spring/2023-1-spring.pdf#page=7) | % first 3 PCs · covariance (0,0) · first value after scaling · max abs projection | 5 |
| 3D roll/yaw | [12](../Exams/2023-1-spring/2023-1-spring.pdf#page=12) | 🖼 affine matrix | 13 |
| Cardboard boxes | [14](../Exams/2023-1-spring/2023-1-spring.pdf#page=14) | foreground pixels after HSV + dilation | 1 |
| Shoe landmarks | [16–18](../Exams/2023-1-spring/2023-1-spring.pdf#page=16) | blue difference after warp · scale · change in F | 11 |
| Video change detection | [20–21](../Exams/2023-1-spring/2023-1-spring.pdf#page=20) | changed pixels · background region mean | 7 |
| Book letters | [23–25](../Exams/2023-1-spring/2023-1-spring.pdf#page=23) | eroded foreground · median filter value · letters left | 1, 3 |
| Surveillance frame rate | [27–28](../Exams/2023-1-spring/2023-1-spring.pdf#page=27) | system fps · bandwidth | 16 |
| Pizza image PCA | [30–34](../Exams/2023-1-spring/2023-1-spring.pdf#page=30) | furthest from average · % PC1 · PC1 extremes · closest to new photo | 6 |
| Concert lights | [36](../Exams/2023-1-spring/2023-1-spring.pdf#page=36) | % foreground and Otsu after rotation | 12, 1 |

## 2022-2 fall

Notebook: [my-solution.ipynb](../Exams/2022-2-fall/my-solution.ipynb)

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Kidney CT | [3–4](../Exams/2022-2-fall/2022-2-fall.pdf#page=3) | min-distance thresholds · DICE | 4, 2 |
| Hough points | [5](../Exams/2022-2-fall/2022-2-fall.pdf#page=5) | which points cross | 17 |
| DP path | [6](../Exams/2022-2-fall/2022-2-fall.pdf#page=6) | min of last accumulator row | 17 |
| Face detection | [9–10](../Exams/2022-2-fall/2022-2-fall.pdf#page=9) | Haar feature value · integral image value | week 11 |
| Parking lot | [12–13](../Exams/2022-2-fall/2022-2-fall.pdf#page=12) | 🖼 binary image · Otsu after stretch | 1 |
| Rocket Prewitt | [16](../Exams/2022-2-fall/2022-2-fall.pdf#page=16) | white pixels | 1 |
| LDA pen and paper | [17](../Exams/2022-2-fall/2022-2-fall.pdf#page=17) | y(x) + class | 9 |
| Cows and sheep | [19–20](../Exams/2022-2-fall/2022-2-fall.pdf#page=19) | min-distance threshold · Gaussian values | 4 |
| Mini figures | [22–23](../Exams/2022-2-fall/2022-2-fall.pdf#page=22) | BLOBs above area · largest BLOB perimeter | 3 |
| Car PCA | [25–28](../Exams/2022-2-fall/2022-2-fall.pdf#page=25) | data matrix value · % first 2 PCs · abs projection · 🖼 pairplot | 5 |
| Rocket landmarks | [34–36](../Exams/2022-2-fall/2022-2-fall.pdf#page=34) | pixel after warp · F before · F after | 11 |
| Rocket Gaussian filter | [37](../Exams/2022-2-fall/2022-2-fall.pdf#page=37) | pixel value | 1 |
| Rotation | [38](../Exams/2022-2-fall/2022-2-fall.pdf#page=38) | RGB value after rotation | 12 |
| Car tracking HSV | [39](../Exams/2022-2-fall/2022-2-fall.pdf#page=39) | foreground after erosion | 1 |
| Warehouse video | [41–42](../Exams/2022-2-fall/2022-2-fall.pdf#page=41) | fps · % changed | 16, 7 |

## 2022-1 spring (older format)

Notebook: [my-solution.ipynb](../Exams/2022-1-spring/my-solution.ipynb)

| Scenario | Pages | They ask | § |
|---|---|---|---|
| DP path | [3–4](../Exams/2022-1-spring/2022-1-spring.pdf#page=3) | 🖼 optimal path · median accumulator on path | 17 |
| Aorta CT | [6–8](../Exams/2022-1-spring/2022-1-spring.pdf#page=6) | mean/std · area in mm² · parametric threshold | 2, 4 |
| Compression | [10–12](../Exams/2022-1-spring/2022-1-spring.pdf#page=10) | chain code · gray-scale run-length · binary run-length | week 2 |
| Car pixels | [16](../Exams/2022-1-spring/2022-1-spring.pdf#page=16) | foreground pixels | 1 |
| Spoon image PCA | [18–20](../Exams/2022-1-spring/2022-1-spring.pdf#page=18) | average pixel · % PC1 · PCA coordinates | 6 |
| Transform matrix | [21](../Exams/2022-1-spring/2022-1-spring.pdf#page=21) | transformed point | 12 |
| Hough lines | [23–24](../Exams/2022-1-spring/2022-1-spring.pdf#page=23) | which line · points on a line | 17 |
| Volcano LDA | [26–27](../Exams/2022-1-spring/2022-1-spring.pdf#page=26) | posterior of misclassified · count | 9 |
| Football PCA | [29–30](../Exams/2022-1-spring/2022-1-spring.pdf#page=29) | max abs projection · 🖼 explained variance | 5 |
| Registration | [34–35](../Exams/2022-1-spring/2022-1-spring.pdf#page=34) | DICE · landmark distance | 11, 2 |
| Grain classifier | [37–38](../Exams/2022-1-spring/2022-1-spring.pdf#page=37) | parametric and min-distance thresholds | 4 |
| Parking signs | [39](../Exams/2022-1-spring/2022-1-spring.pdf#page=39) | which approach | 15 |

## 2021-2 fall (older format)

Notebook: [my-solution.ipynb](../Exams/2021-2-fall/my-solution.ipynb)

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Pizza nutrient PCA | [2–3](../Exams/2021-2-fall/2021-2-fall.pdf#page=2) | components for 95% · synthesized pizza value | 5 |
| Orchid image PCA | [4–10](../Exams/2021-2-fall/2021-2-fall.pdf#page=4) | 🖼 thresholded average · PC as image value · projected value | 6 |
| Morphology | [11](../Exams/2021-2-fall/2021-2-fall.pdf#page=11) | 🖼 result | 1 |
| BLOBs | [14–15](../Exams/2021-2-fall/2021-2-fall.pdf#page=14) | count after border removal · count after filter | 3 |
| Prewitt filter on the HSV S channel | [16–17](../Exams/2021-2-fall/2021-2-fall.pdf#page=16) | 🖼 filtered S channel | 1 |
| Histogram stretch | [18](../Exams/2021-2-fall/2021-2-fall.pdf#page=18) | pixel value | 1 |
| Spleen classifier | [19](../Exams/2021-2-fall/2021-2-fall.pdf#page=19) | min-distance range | 4 |
| BLOB area filter | [20](../Exams/2021-2-fall/2021-2-fall.pdf#page=20) | count | 3 |
| Landmarks | [21–22](../Exams/2021-2-fall/2021-2-fall.pdf#page=21) | centroid distance · RGB after warp | 11 |
| Ball camera | [23](../Exams/2021-2-fall/2021-2-fall.pdf#page=23) | physical diameter | 16 |
| Box segmentation | [24](../Exams/2021-2-fall/2021-2-fall.pdf#page=24) | DICE | 2 |
| Road and sky | [25–26](../Exams/2021-2-fall/2021-2-fall.pdf#page=25) | min-distance and parametric ranges (pen and paper) | 4 |
| Back-tracing | [27](../Exams/2021-2-fall/2021-2-fall.pdf#page=27) | DP backtrack value | 17 |
| Plant system | [28](../Exams/2021-2-fall/2021-2-fall.pdf#page=28) | which components | 15 |

## 2021-1 spring (older format)

Notebook: [my-solution.ipynb](../Exams/2021-1-spring/my-solution.ipynb)

| Scenario | Pages | They ask | § |
|---|---|---|---|
| Iris PCA | [2–3](../Exams/2021-1-spring/2021-1-spring.pdf#page=2) | % first 2 PCs · projected first flower | 5 |
| Histogram stretch | [4](../Exams/2021-1-spring/2021-1-spring.pdf#page=4) | mean after stretch | 1 |
| Erosion | [5–6](../Exams/2021-1-spring/2021-1-spring.pdf#page=5) | foreground pixels | 1 |
| Image PCA | [7](../Exams/2021-1-spring/2021-1-spring.pdf#page=7) | % PC1 | 6 |
| Filters | [8–9](../Exams/2021-1-spring/2021-1-spring.pdf#page=8) | median and filter pixel values | 1 |
| BLOBs | [10–12](../Exams/2021-1-spring/2021-1-spring.pdf#page=10) | foreground after border removal · count · letters left | 3 |
| Cat landmarks | [13–14](../Exams/2021-1-spring/2021-1-spring.pdf#page=13) | SSD · 🖼 result | 11 |
| CT threshold | [16](../Exams/2021-1-spring/2021-1-spring.pdf#page=16) | foreground pixels | 2 |
| NASA dust classifier | [18–19](../Exams/2021-1-spring/2021-1-spring.pdf#page=18) | min-distance and parametric thresholds | 4 |
| NCC template | [21](../Exams/2021-1-spring/2021-1-spring.pdf#page=21) | NCC at a pixel | 10 |
| Fish camera | [22](../Exams/2021-1-spring/2021-1-spring.pdf#page=22) | width in pixels | 16 |
| Mushroom LDA | [23](../Exams/2021-1-spring/2021-1-spring.pdf#page=23) | posterior probability | 9 |
