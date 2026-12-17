# Create Your Own Image Classifier (Udacity nd229 / cd0281) — CIFAR-10

Completed PyTorch image classifier for Kevin Pinard's Udacity M.S. in AI project **Create Your Own Image Classifier**.
Trained a custom convolutional neural network on **CIFAR-10**, compared it against **Detectocorp's hypothetical 70%** CIFAR-10 benchmark, and wrote a build-vs-buy recommendation.
There are **no** `train.py` / `predict.py` command-line scripts for this project.

## Results
- **Test accuracy:** **88.40% (8,840 / 10,000)** — **+18.40 percentage points** above Detectocorp's 70% benchmark (evaluated once on the held-out test set using the best validation checkpoint).
- **Best validation accuracy:** **88.98%** at epoch 30 (5,000-image non-augmented validation split).
- **Per-class test accuracy:** ranged from **70.90% (cat)** to **94.80% (car, truck)**.
- **Model & training:** 3-block CNN (`3 → 32 → 64 → 128` channels with `BatchNorm2d`, `ReLU`, `MaxPool2d`, `Dropout2d`, and `Dropout(0.3)`), `RandomCrop(32, padding=4)` + `RandomHorizontalFlip()` augmentation on 45,000 training images, `NLLLoss`, `Adam` (`lr=0.001`, `weight_decay=1e-4`), `CosineAnnealingLR`, 30 epochs on CPU (`SEED = 42`).
- **Recommendation:** **Build in-house**, with the caveat that CIFAR-10 tests image classification rather than object detection and should be validated on real roadside images before deployment.

## Contents
- `CIFAR-10_Image_Classifier-STARTER.ipynb` — completed, executed notebook with training logs, plots, test evaluation, and recommendation.
- `CIFAR-10_Image_Classifier-STARTER.html` — rendered HTML export of the completed notebook.
- `docs/` — classroom rubric, overview, and working-locally pages, plus `RUBRIC_AND_CHECKLIST.md`.
- `data/` — CIFAR-10 download location (git-ignored).

## Setup (from the classroom "Working Locally" page)
Requirements: Python 3.6+, PyTorch 1.4+, torchvision 0.8+, NumPy 1.16+, Matplotlib 3.0+.

```bash
cd /workspace/udacity/image-classifier
python3 -m venv .venv            # or: uv venv .venv
source .venv/bin/activate
pip install torch torchvision numpy matplotlib jupyterlab
```

On this box a `.venv` already exists with CPU builds: `torch 2.16.0+cpu`, `torchvision 0.29.2+cpu`,
`numpy`, `matplotlib`, and `jupyterlab` (Python 3.13). Training runs on CPU.

## Dataset
CIFAR-10 is bundled with `torchvision` and downloads automatically when the notebook creates the
datasets with `download=True`:

```python
torchvision.datasets.CIFAR10(root="./data", train=True,  download=True, transform=...)
torchvision.datasets.CIFAR10(root="./data", train=False, download=True, transform=...)
```

Original archive: https://www.cs.toronto.edu/~kriz/cifar-10-python.tar.gz (about 170 MB).
CIFAR-10 has 50,000 training and 10,000 test 32x32 color images in 10 classes:
`plane`, `car`, `bird`, `cat`, `deer`, `dog`, `frog`, `horse`, `ship`, `truck`.

## Run
```bash
source .venv/bin/activate
jupyter lab CIFAR-10_Image_Classifier-STARTER.ipynb
```

## Submit
Per the classroom page: zip the completed notebook and submit it on the submission page at the end of the lesson.
See `docs/RUBRIC_AND_CHECKLIST.md` for the rubric and checklist.

## Acknowledgments
AI-assisted with Grok Bot by xAI (12/16/2026–12/17/2026) — debugging, code review, and rubric check.
