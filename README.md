# Create Your Own Image Classifier (Udacity nd229 / cd0281) — CIFAR-10

Local workspace for Kevin Pinard's Udacity M.S. in AI project **Create Your Own Image Classifier**.
Build a PyTorch image classifier on **CIFAR-10** in the starter notebook, compare it with
**Detectocorp's hypothetical 70%** CIFAR-10 accuracy, and write a build-vs-buy recommendation.
There are **no** train.py / predict.py command-line scripts for this project.

## Contents
- `CIFAR-10_Image_Classifier-STARTER.ipynb` — completed, executed PyTorch CIFAR-10 image classifier notebook (88.98% validation / 88.40% test accuracy).
- `CIFAR-10_Image_Classifier-STARTER.html` — static HTML export of the executed notebook.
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

On this box a `.venv` already exists with CPU builds: torch 2.16.0+cpu, torchvision 0.29.2+cpu,
numpy, matplotlib, jupyterlab (Python 3.13). There is no GPU on this box, so training runs on CPU.

## Dataset
CIFAR-10 is bundled with torchvision and downloads automatically when the notebook creates the
datasets with `download=True`:

```python
torchvision.datasets.CIFAR10(root="./data", train=True,  download=True, transform=...)
torchvision.datasets.CIFAR10(root="./data", train=False, download=True, transform=...)
```

Original archive: https://www.cs.toronto.edu/~kriz/cifar-10-python.tar.gz (about 170 MB).
CIFAR-10 has 50,000 training and 10,000 test 32x32 color images in 10 classes:
plane, car, bird, cat, deer, dog, frog, horse, ship, truck.

## Run
```bash
source .venv/bin/activate
jupyter lab CIFAR-10_Image_Classifier-STARTER.ipynb
# (classroom wording: jupyter CIFAR-10_Image_Classifier-STARTER.ipynb)
```

## Submit
Per the classroom page: zip the completed notebook and submit it on the submission page at the end of the lesson.
See `docs/RUBRIC_AND_CHECKLIST.md` for the rubric and checklist.

## Acknowledgments
AI-assisted with Grok Bot by xAI (12/16/2026–12/17/2026) — debugging, code review, and rubric check.
