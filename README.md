# Microstructure Classification of Bronze Ware Mold

A computer vision pipeline for analyzing SEM (scanning electron microscope) images of ancient Chinese bronze ware molds (土范). The system uses SAM for zero-shot particle segmentation and VGG-B for three-class material classification (gravel / clay / cavity), with results served through a full-stack web application.

Built for Prof. Jing Zhichun (荆志淳) at SUSTech's Institute for Advanced Study in Social Science as part of CS330 Multimedia Information Processing.

---

## Repository Structure

```
.
├── ml/                     # Early MixNet experiments (binary classification)
│   ├── model.py            # Custom MixNet: Inception branches + residual blocks
│   ├── preprocessing.ipynb # Sliding-window crop of raw SEM images
│   ├── train.ipynb         # Training loop, loss/accuracy curves
│   └── utils.py            # Image I/O and sliding-window utilities
│
├── pipeline/               # Main SAM + VGG pipeline
│   ├── app.py              # Flask REST backend (upload / process / retrieve)
│   ├── pipline.py          # End-to-end pipeline: SAM → mask extraction → VGG → reconstruct
│   ├── classifier.py       # VGG-B model definition and inference
│   ├── utils.py            # Pipeline utilities
│   ├── split.py            # Data preprocessing and patch generation
│   ├── split.ipynb         # Interactive split notebook
│   ├── test.ipynb          # Pipeline testing notebook
│   └── test_request.py     # HTTP request test against running backend
│
├── frontend/               # Vue.js visualization app
│   ├── src/                # App source (components, router, pages)
│   ├── public/             # Static assets: result images, previews, pipeline slides
│   ├── index.html
│   └── vite.config.js
│
├── report/
│   ├── report.pdf          # Project report (Chinese)
│   └── presentation.pdf    # Final presentation slides
│
├── data/                   # Not committed — place SEM TIFF images here
│   └── README.md
│
└── 2023 References on ceramic petrography/
    └── (reference PDFs)
```

---

## Pipeline

```
SEM image input
    │
    ▼
Sliding-window crop (224×224 tiles)
    │
    ▼
SAM segmentation (ViT-H, zero-shot)
    │  pred_iou_thresh=0.94, min_mask_region_area=1024
    ▼
Mask extraction per particle
    │
    ▼
VGG-B classification  →  gravel (沙砾) / clay (黏土) / cavity (空腔)
    │
    ▼
Color overlay reconstruction + tile stitching
    │
    ▼
Confidence distribution + area pie chart
```

---

## Components

### `ml/` — MixNet (early experiments)

Binary classifier distinguishing bronze mold from reference clay samples. Architecture: Conv block → Inception-style multi-scale branches (3×3, 5×5, pool) → 3 residual blocks → FC classifier. Trained on 256×256 patches cropped from 2048×2048 raw SEM images.

### `pipeline/` — SAM + VGG system

The production pipeline. SAM runs on each 224×224 tile to generate per-particle masks without retraining. VGG-B then classifies each mask into one of three material categories. Results are stitched back into the original image dimensions with per-category color overlays and quantitative composition statistics.

The Flask backend (`app.py`) exposes three endpoints:
- `POST /upload` — accepts image file upload
- `GET /img/<id>.png` — retrieves stored or processed image
- `GET /process/<id>.png` — runs full pipeline and caches results

### `frontend/` — Vue.js app

Three-section interface:
1. **Pipeline walkthrough** — carousel of processing stages
2. **Static gallery** — curated results with click-to-expand overlay
3. **Live demo** — upload any SEM image, view SAM overlay + per-class masks + analysis charts in browser

---

## Setup

### Backend

```bash
pip install flask flask-cors torch torchvision opencv-python numpy segment-anything
# Place SAM checkpoint at model/sam_vit_h_4b8939.pth
# Place trained VGG classifier at model/classifier_0.pth
cd pipeline
python app.py
```

### Frontend

```bash
cd frontend
yarn install
yarn dev
```

---

## Data

SEM images are not included in this repository due to file size. Place TIFF files in `data/` — the directory is gitignored. Images should be organized by magnification level (500×, 1000×, 2000×).

The `ml/` preprocessing notebook expects images in `data/` and writes cropped patches to `split_imgs/` (also gitignored).

---

## Report

Full technical report and presentation slides are in `report/`. The report covers dataset construction, SAM parameter tuning, VGG-B training details, result visualization, and quantitative composition analysis methodology.
