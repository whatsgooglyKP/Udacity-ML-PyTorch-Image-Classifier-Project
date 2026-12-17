# Rubric Self-Check — CIFAR-10 Image Classifier

Checked Dec 17, 2026 (ET) against `docs/classroom_rubric_full.md`.
Notebook: `CIFAR-10_Image_Classifier-STARTER.ipynb`, executed top to bottom with
`jupyter nbconvert --to notebook --execute --inplace`. All outputs below are saved in the notebook.
Cell numbers are 0-based notebook cell indices, the same order as the cells appear.

Final run: 30 epochs, training time 1332.8 s (22.2 min) on CPU (8 threads), test accuracy **88.76% (8876/10000)**.
The first full run gave the same losses and accuracy (training took 1640.8 s that time).

| # | Rubric item | Requirement (short) | Result | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Transform data for use in neural networks | Transforms specified in a list; at minimum `.toTensor()` | PASS | Cell 3: `train_transforms = [RandomCrop(32, padding=4), RandomHorizontalFlip(), ToTensor(), Normalize(...)]`, `test_transforms = [ToTensor(), Normalize(...)]`. Output: `train transforms: [RandomCrop(size=(32, 32), padding=4), RandomHorizontalFlip(p=0.5), ToTensor(), Normalize(mean=(0.4914, 0.4822, 0.4465), std=(0.247, 0.2435, 0.2616))]` |
| 2 | Augment training data | At least one augmentation in the training transforms list | PASS | Cell 3: training list includes `transforms.RandomCrop(32, padding=4)` and `transforms.RandomHorizontalFlip()`. The test list has no augmentation. |
| 3 | Use DataLoader to feed training data | DataLoader for both train and test sets from torchvision | PASS | Cell 3: `trainset`/`testset` = `torchvision.datasets.CIFAR10(..., download=True)`; `trainloader` (batch 128, shuffle) and `testloader` (batch 256). Output in cell 6: `Number of training images: 50000`, `Number of test images: 10000` |
| 4 | Explore datasets and describe their properties | Show size and shape of training data; show at least one test image with `plt.imshow()` | PASS | Cell 6 output: `Shape of training data array (N, H, W, C): (50000, 32, 32, 3)`, `Shape of one training image (H, W, C): (32, 32, 3)`, `Training batch tensor shape (batch, C, H, W): (128, 3, 32, 32)`. Cell 6 shows test image 0 ("Test image 0: cat") with `plt.imshow`, plus the first five test images (cat, ship, ship, plane, frog) via the starter's `show5`, which calls `plt.imshow`. 6 image outputs are saved in cell 6. |
| 5 | Build a neural network for image classification | Model class whose `forward` outputs a probability for each of the 10 classes using softmax | PASS | Cell 8: `class Model(nn.Module)`, a CNN with 3 conv blocks (BatchNorm, ReLU, MaxPool), dropout, and `return F.softmax(logits, dim=1)`. Output: `Output shape for a batch of 4 images: (4, 10)`, `Probabilities sum to 1 per image: tensor([1.0000, 1.0000, 1.0000, 1.0000])` |
| 6 | Select a loss function for classification | A loss function that works for classification | PASS | Cell 10: `criterion = nn.NLLLoss()`. Because `forward` returns softmax probabilities, the training and evaluation code passes `torch.log(probs + 1e-12)` to NLLLoss. The reason is explained in comments in cell 10. |
| 7 | Define an optimizer | An optimizer from `torch.optim` | PASS | Cell 10: `optimizer = optim.Adam(model.parameters(), lr=0.001, weight_decay=1e-4)`. Cell 12 adds `optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=30)`. |
| 8 | Train to achieve a given level of accuracy | Training DataLoader feeds the network and batch loss is computed; at least 45% accuracy | PASS | Cell 12 loops over `trainloader`, computes `loss = criterion(torch.log(probs + 1e-12), labels)`, and calls `loss.backward()` / `optimizer.step()`. It prints batch loss every 250 batches. Final test accuracy **88.76%**, above 45% and above Detectocorp's 70%. |
| 9 | Compute and plot average loss | Average loss per epoch recorded and plotted after training | PASS | Cell 12: `avg_loss = running_loss / n_batches`, appended to `train_losses`. Output: `Average training loss per epoch: [1.4188, 1.0073, ..., 0.2804, 0.2805, 0.2748]`, falling from 1.4188 (epoch 1) to 0.2748 (epoch 30). Cell 14 plots average training loss per epoch, plus test accuracy per epoch (plot image saved). |
| 10 | Use DataLoaders to test accuracy | Test DataLoader used to get predictions and compare them to true labels | PASS | Cell 16 loops over `testloader`, takes `probs.argmax(dim=1)`, and compares with `labels`. Output: `Test accuracy: 88.76% (8876/10000)`. Per-class: plane 90.50%, car 94.40%, bird 82.40%, cat 74.20%, deer 89.70%, dog 84.80%, frog 91.50%, horse 92.30%, ship 93.30%, truck 94.50%. Range 74.20% (cat) to 94.50% (truck). |
| 11 | Make decisions based on model results | At least three sentences comparing accuracy to the hypothetical model, with a build-or-buy recommendation | PASS | Cell 20 (markdown) has 3 paragraphs and more than 3 sentences. It uses the measured 88.76%, compares it with Detectocorp's 70% (+18.76 points), compares it with the notebook's state-of-the-art list (78.9%, 90.6%, 96.0%, 99.0%, 98.5%), and recommends **building in-house**. |
| 12 | Save trained model parameters | `torch.save()` saves the weights | PASS | Cell 18: `torch.save(model.state_dict(), "cifar10_model.pth")`. Output: `Saved model weights to cifar10_model.pth`, then `Loaded model test accuracy: 88.76% (8876/10000)` after reloading. The .pth file is git-ignored. |

**Summary: 12/12 PASS.**

## Notes / borderline points
- The loss choice: the rubric wants softmax output, so the model returns probabilities and NLLLoss is applied to their log. That is the same as CrossEntropyLoss on logits, apart from the small 1e-12 added for numerical safety.
- The test set is also evaluated after each epoch for monitoring (printed in cell 12). It is not used to pick the model or tune anything; the final model is the one from epoch 30.
- The official starter's intro says "Our target accuracy is 70%". The result, 88.76%, is above that.
