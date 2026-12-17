# Rubric Self-Check: CIFAR-10 Image Classifier (revised version)

Checked Dec 17, 2026 (ET) against `docs/classroom_rubric_full.md`.
Notebook: `CIFAR-10_Image_Classifier-STARTER.ipynb`. It was run from a fresh kernel, top to bottom, with
`jupyter nbconvert --to notebook --execute --inplace`. Execution counts are 1 to 11 in order, and there are no errors and no stderr or warning outputs.

Cell numbers are 0-based notebook cell indices. The starter's cells are all kept. Short markdown "Rubric – ..." notes were added above each section.

## Run summary
- Split: the 50,000-image training set was split with seed 42 into **45,000 training** and **5,000 validation** images. Validation uses the test-style transforms, with no augmentation.
- The test set was **not** used during training. It was evaluated once, in the testing section.
- 30 epochs. Training time **1069.3 s (17.8 min)** on CPU with 8 threads.
- **Best epoch by validation accuracy: epoch 30, validation accuracy 88.98%.** Its weights were restored and saved.
- **Final test accuracy: 88.40% (8840/10000).**
- Per-class test accuracy ranges from **70.90% (cat)** to **94.80% (car and truck)**.

| # | Rubric item | Requirement (short) | Result | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Transform data for use in neural networks | Transforms specified in a list; at minimum `.toTensor()` | PASS | Rubric note in cell 4. Cell 6 defines `train_transforms = [RandomCrop(32, padding=4), RandomHorizontalFlip(), ToTensor(), Normalize(...)]` and `eval_transforms = [ToTensor(), Normalize(...)]`. Output: `Training transforms:   [RandomCrop(size=(32, 32), padding=4), RandomHorizontalFlip(p=0.5), ToTensor(), Normalize(mean=(0.4914, 0.4822, 0.4465), std=(0.247, 0.2435, 0.2616))]` |
| 2 | Augment training data to improve robustness | At least one augmentation in the training transforms list | PASS | Cell 6: the training list includes `RandomCrop(32, padding=4)` and `RandomHorizontalFlip()`. The validation and test transforms have no augmentation. |
| 3 | Use DataLoader to feed training data | DataLoader for both train and test sets, from torchvision | PASS | Cell 6: `train_data_aug`/`testset` come from `torchvision.datasets.CIFAR10(..., download=True)`. `trainloader`, `validloader`, and `testloader` are `DataLoader`s. Output: `Training images: 45000 \| Validation images: 5000 \| Test images: 10000` |
| 4 | Explore datasets and describe their properties | Show size and shape of training data; show at least one test image with `plt.imshow()` | PASS | Rubric note in cell 7. Cell 10 output: `Training split size: 45000 images`, `Training split array shape (N, H, W, C): (45000, 32, 32, 3)`, `Single training image shape (H, W, C): (32, 32, 3)`, `Training batch tensor shape (batch, C, H, W): (128, 3, 32, 32)`. Cell 10 shows test image 0 ("Test image 0: cat") with `plt.imshow`, plus the first five test images through the starter's `show5`, which also uses `plt.imshow`. |
| 5 | Build a neural network for image classification | Model class whose `forward` outputs a probability for each of the 10 classes using softmax | PASS | Rubric note in cell 11. Cell 13 defines `class Model(nn.Module)` with `return F.softmax(logits, dim=1)`. Output: `Output shape for 4 images: (4, 10)`, `All outputs >= 0: True`, `Sum of probabilities per image: [1.0, 1.0, 1.0, 1.0]` |
| 6 | Select a loss function for classification | A loss function that works for classification | PASS | Rubric note in cell 14 explains NLLLoss on the log of the softmax output. Cell 16: `criterion = nn.NLLLoss()`, output `Loss function: NLLLoss()`. In cell 19 the loss is `criterion(torch.log(probs + 1e-12), labels)`. |
| 7 | Define an optimizer | An optimizer from `torch.optim` | PASS | Cell 16: `optimizer = optim.Adam(model.parameters(), lr=0.001, weight_decay=1e-4)`, output `Optimizer: Adam (lr=0.001, weight_decay=1e-4)`. Cell 19 adds `optim.lr_scheduler.CosineAnnealingLR`. |
| 8 | Train to achieve a given level of accuracy | Training DataLoader feeds the network and batch loss is computed; at least 45% accuracy | PASS | Rubric note in cell 17. Cell 19 loops over `trainloader`, computes the batch loss, and calls `loss.backward()` and `optimizer.step()`. It records train loss, validation loss, and validation accuracy for each epoch, and keeps the best epoch by validation accuracy (epoch 30, 88.98%). Cell 25: `Test accuracy: 88.40% (8840/10000)`, `Rubric minimum (45%) reached: True` |
| 9 | Compute and plot average loss | Average loss per epoch recorded and plotted after training | PASS | Rubric note in cell 20. Cell 19 output: `Average training loss per epoch: [1.4461, 1.032, ..., 0.2819, 0.2842]` and `Average validation loss per epoch: [1.0701, ..., 0.3215]`. Cell 22 plots "Average loss per epoch" (training and validation) and "Validation accuracy per epoch", both with titles, axis labels, and legends (plot saved). |
| 10 | Use DataLoaders to test accuracy | Test DataLoader used to get predictions and compare them to true labels | PASS | Rubric note in cell 23. Cell 25 loops over `testloader`, takes `probs.argmax(dim=1)`, and compares with `labels` (`matches = preds == labels`). Output: `Test accuracy: 88.40% (8840/10000)`. Per class: plane 88.60%, car 94.80%, bird 83.20%, cat 70.90%, deer 88.60%, dog 84.20%, frog 92.80%, horse 92.00%, ship 94.10%, truck 94.80%. |
| 11 | Make decisions based on model results | At least three sentences comparing accuracy to the hypothetical model, with a build-or-buy recommendation | PASS | Rubric note in cell 29. Cell 31 (markdown) has 3 paragraphs and more than 3 sentences. It uses the measured **88.40%**, compares it with Detectocorp's 70% (+18.40 points), compares it with the notebook's state-of-the-art figures (78.9%, 90.6%, 96.0%, 99.0%, 98.5%), and recommends **building in-house**. |
| 12 | Save trained model parameters | `torch.save()` saves the weights | PASS | Rubric note in cell 26. Cell 28: `torch.save(model.state_dict(), MODEL_PATH)`. Output: `Saved model weights (best epoch 30) to cifar10_model.pth`, `Reloaded model reproduces the saved model's outputs: True`. The .pth file is git-ignored. |

**Summary: 12/12 PASS.**

## Changes from the previous version
- Removed test-set evaluation during training. A 45k/5k train/validation split (seed 42) is used instead, and the best epoch is chosen by validation accuracy.
- Added a setup cell (seeds, all CPU threads, warning filter) and rubric notes above each section.
- Removed the duplicate model printout.
- The save check now compares outputs on one test batch instead of re-running the full test set.
- Rewrote the recommendation with the new numbers.

## Remaining nitpicks
- The best epoch by validation accuracy is the last epoch (30), so "best epoch" selection made no difference in this run. Validation accuracy was still rising slightly at the end.
- The starter's `show5` helper (cell 9, unchanged) displays images rotated, because it calls `plt.imshow(image.T)`. The separate test-image display in cell 10 is oriented correctly.
- The starter's own markdown still contains instructional text such as "YOUR CODE HERE"-style guidance in prose ("go back and check your code"). It was left unchanged because it is part of the official starter.
