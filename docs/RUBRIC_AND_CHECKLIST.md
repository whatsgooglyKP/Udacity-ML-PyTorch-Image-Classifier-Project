# Create Your Own Image Classifier (nd229 / cd0281) — Rubric, Setup, and Submission Checklist

Prepared Dec 16, 2026 (ET). **Source of truth:** the classroom pages saved in this folder:
- `classroom_rubric_full.md` (classroom rubric page)
- `classroom_overview.md` (Project Overview)
- `classroom_working_locally.md` (Working Locally)
- `CLASSROOM_RUBRIC.md` (Kevin's earlier paste of the same rubric; same 12 items)

The project is the **CIFAR-10** classifier with the Detectocorp build-vs-buy scenario. It is **not** the older
102-flower project: there is no train.py, no predict.py, and no cat_to_name.json.

## 1. Rubric (verbatim from classroom_rubric_full.md)

| # | Section | Criteria | Submission Requirements (verbatim) | Verified |
| --- | --- | --- | --- | --- |
| 1 | Data Loading and Exploration | Transform data for use in neural networks. | Torchvision transforms are specified in a list for use in the data loader. At a minimum, .toTensor() is included to use the DataLoader with the neural network. | Yes — classroom rubric |
| 2 | Data Loading and Exploration | Augment training data to improve robustness of neural networks. | At least one data augmentation technique (rotation, cropping, etc.) is implemented as part of the list of transforms for the DataLoader. | Yes — classroom rubric |
| 3 | Data Loading and Exploration | Use DataLoader to feed training data to PyTorch models. | A DataLoader object for both train and test sets has been created using the train and test sets loaded from torchvision. | Yes — classroom rubric |
| 4 | Data Loading and Exploration | Explore datasets and describe their properties to set and optimize neural network parameters. | Notebook contains code that shows the size and shape of the training data. At least one of the images in the test set is printed to the screen using plt.imshow(). | Yes — classroom rubric |
| 5 | Model Design and Training | Use PyTorch to build a neural network for image classification. | A Model class is created and implements a forward method that outputs a prediction probability for each of the 10 classes using softmax. | Yes — classroom rubric |
| 6 | Model Design and Training | Select a loss function for training a classification network. | A loss function that works for classification tasks is specified. | Yes — classroom rubric |
| 7 | Model Design and Training | Define an optimizer to minimize loss function and update model parameters for improved accuracy. | An optimizer from torch.optim is used to minimize the loss function. | Yes — classroom rubric |
| 8 | Model Design and Training | Train a neural network using PyTorch to achieve a given level of accuracy. | The training DataLoader is used to feed data to the neural network and compute the batch loss. The trained model achieves at least 45% accuracy. | Yes — classroom rubric |
| 9 | Model Design and Training | Compute and plot average loss to track model performance. | The average value of the loss function at each epoch is recorded and plotted after training is complete. | Yes — classroom rubric |
| 10 | Model Testing and Evaluation | Use DataLoaders to test the accuracy of a model. | The test DataLoader is used to get predictions from the neural network and compare the predictions to the true labels. | Yes — classroom rubric |
| 11 | Model Testing and Evaluation | Make decisions based on model results. | Students explain in no fewer than three sentences how their model's accuracy compares to the hypothetical model proposed and make a recommendation on whether to build or buy an object detection solution. | Yes — classroom rubric |
| 12 | Model Testing and Evaluation | Save trained model parameters for later use. | The torch.save() function is used to save the weights of the trained model. | Yes — classroom rubric |

### Accuracy targets
- **Rubric minimum: 45%.** Item 8: "The trained model achieves at least 45% accuracy." The starter notebook's "Testing your model" section says: "If your accuracy is under 45%, you'll need to make improvements."
- **Comparison model: Detectocorp, 70% on CIFAR-10.** classroom_overview.md: "Detectocorp's algorithm claims a 70% accuracy rate on the CIFAR-10 dataset" and "compare its performance to both Detectocorp's algorithm (which achieved 70% accuracy) as well as the state of the art results detailed in the notebook".
- Beating 70% is **not** required by the rubric. Several public copies of a newer version of this notebook (for example github.com/TNMayer/Udacity-Image-Classifier-Project) say: "If you want to beat Detectocorp's algorithm, you'll need to achieve an accuracy greater than 70%. (Beating Detectocorp's algorithm is not a requirement for passing this project, but you're encouraged to try!)". That wording is from public copies, not from the classroom pages saved here.
- Note: the official starter zip linked on the Working Locally page contains an **older wording** of the intro: "Our target accuracy is 70%, but any accuracy over 50% is a great start." It does not name Detectocorp. The 70% figure is the same, and the Detectocorp details come from the classroom overview.

### Things the rubric does NOT ask for
- No train.py / predict.py command-line apps.
- No specific architecture, loss function, or optimizer is mandated.
- No HTML export is mentioned in the classroom pages saved here.

## 2. Starter notebook
- Official starter (linked from the Working Locally page): https://video.udacity-data.com/topher/2021/January/600087a6_cifar-10-image-classifier-starter/cifar-10-image-classifier-starter.zip
- Downloaded and unzipped. It contains `CIFAR-10_Image_Classifier-STARTER.ipynb` (8,183 bytes, dated Dec 30, 2020, md5 9891c1cdd46ad1f537e49d7863d44cc1). It is in the workspace root, unmodified.
- Structure: Imports (do not change) → Load the Dataset → Explore the Dataset (includes the provided `show5` helper) → Build your Neural Network → loss/optimizer → Running your Neural Network → plot loss → Testing your model → Saving your model → Make a Recommendation → placeholder cell "**Double click this cell to modify it**". Student cells are marked `## YOUR CODE HERE ##`.
- Difference to be aware of: public copies of student work from later years show a newer notebook. It has the Detectocorp intro text, a `show5` that uses `np.rot90(image.T, k=3)`, extra recommendation prompts ("How does your model compare to Detectocorp's model?", "...advanced solutions in the literature?", "What did you do...", "Is it necessary to improve this accuracy?"), and a "Submit Your Project" cell linking rubric 3077. If Kevin's classroom workspace shows that newer text, he can download the notebook from the classroom workspace instead. The rubric items are the same either way.

## 3. Local setup (from classroom_working_locally.md)
- Python version 3.6 or higher.
- Pytorch version 1.4 or higher (`pip install torch`).
- Torchvision version 0.8 or higher (`pip install torchvision`).
- Numpy version 1.16 or higher.
- Matplotlib version 3.0 or higher.
- The page also suggests Anaconda with the settings recommended at https://pytorch.org/get-started/locally/.
- Steps on the page: download the starter zip, unzip it, run `jupyter CIFAR-10_Image_Classifier-STARTER.ipynb`, complete the cells, then zip the notebook and submit it.

Box status (Dec 16, 2026):
- `.venv` created with Python 3.13.5. Installed: torch 2.16.0+cpu, torchvision 0.29.2+cpu, numpy 2.5.5, matplotlib 3.11.2, jupyterlab. `.venv` is git-ignored.
- **GPU vs CPU:** this box has no GPU (`nvidia-smi` not found, `torch.cuda.is_available()` is False), so training runs on CPU. The starter says to use `torch.device()` and `.to()` for both model and data if using a GPU. CPU is fine for small CIFAR-10 CNNs, but epochs are slower.

### Dataset
- CIFAR-10 is included in torchvision. The starter says: "CIFAR-10 is fortunately included in the torchvision module ... Make sure to specify `download=True`!"
- Public archive: https://www.cs.toronto.edu/~kriz/cifar-10-python.tar.gz (HTTP 200, Content-Length 170,498,071 bytes).
- Download status: a torchvision download into `data/` was started on this box. It was very slow and had not finished when this document was written (see the report). `data/` is git-ignored. The notebook will download the data itself on first run if it is missing.

## 4. Submission checklist
Data Loading and Exploration
- [ ] Transforms are defined as a **list** and include at least `transforms.ToTensor()`. (Item 1)
- [ ] The training transforms list includes at least one augmentation, such as `RandomHorizontalFlip`, `RandomRotation`, or `RandomCrop`. (Item 2)
- [ ] A train DataLoader and a test DataLoader are created from torchvision CIFAR-10 train/test sets. (Item 3)
- [ ] Code prints the size and shape of the training data. (Item 4)
- [ ] At least one **test-set** image is displayed with `plt.imshow()`. The provided `show5` uses `plt.imshow`. (Item 4)

Model Design and Training
- [ ] A `Model` class (nn.Module) with a `forward` method outputs a probability for each of the 10 classes using softmax (`F.softmax(..., dim=1)`). (Item 5)
- [ ] A classification loss is specified, for example CrossEntropyLoss, or NLLLoss if the output is log-softmax. (Item 6)
- [ ] An optimizer from `torch.optim` is used. (Item 7)
- [ ] Training uses the training DataLoader and computes the batch loss. (Item 8)
- [ ] Test accuracy is **at least 45%**. Record the actual printed number; do not estimate it. (Item 8)
- [ ] The average loss for each epoch is recorded and plotted after training. (Item 9)

Model Testing and Evaluation
- [ ] Test accuracy is computed with the test DataLoader by comparing predictions with the true labels. (Item 10)
- [ ] The recommendation is **at least three sentences**. It compares the model's accuracy with Detectocorp's 70% and recommends build or buy. (Item 11)
- [ ] The weights are saved with `torch.save()`, for example `torch.save(model.state_dict(), 'cifar10_model.pth')`. (Item 12)

Submission
- [ ] Restart the kernel and run all cells, and confirm the outputs (plots, accuracy, recommendation) are saved in the notebook.
- [ ] Zip the completed notebook and submit it on the classroom submission page. (classroom_working_locally.md)
- [ ] Do not include the CIFAR-10 data or large checkpoints unless the submission page asks for them. The classroom pages saved here only say to zip the notebook.

## 5. GitHub
- Before this task, whatsgooglyKP had no repo with classifier, flower, aipnd, udacity (other than Udacity-Agentic-AI-UdaPlay-Project, a different project), cifar, or nd229 in the name.
- See the final report for the private repo created for this project.
