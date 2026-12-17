# Project Overview

Project: Create Your Own Image Classifier

Source: https://learn.udacity.com/nd229?version=9.0.99&partKey=cd0281&lessonKey=6ef2eec9-bf1d-4cc0-9803-4c3188bdb58d&conceptKey=b4bad5ba-d128-4d3a-bfc5-74dda56a1b57

AI Notice

This learning experience may include AI-generated images, audio, and/or video. All content is reviewed and approved by Udacity learning and subject matter experts.

[video: Show Transcript / Summarize Video]

In this project, you'll demonstrate the skills you’ve developed in this course by building an image classifier using PyTorch. To do this project, you'll need to pull together the new deep learning skills you've just learned, such as data augmentation and building neural networks in order to solve the problem presented in the scenario below.

## Scenario

You are a new machine learning engineer at a self-driving car startup. Management is trying to decide whether to build or buy an image classification algorithm for objects that may be on the side of the road. They are considering buying a computer vision algorithm from a company called Detectocorp. Detectocorp’s algorithm claims a 70% accuracy rate on the CIFAR-10 dataset, a benchmark used to evaluate the state of the art for computer vision systems.

But before making this purchase, management wants to explore whether you can build an in-house solution that performs well. They have asked you to try your hand at creating a neural network that can classify arbitrary objects and potentially be fine-tuned on a larger dataset using transfer learning.

Using the skills you’ve acquired building neural networks using PyTorch, your task is to build an image classifier using the CIFAR-10 dataset and evaluate its accuracy. Then you'll compare its performance to both Detectocorp’s algorithm (which achieved 70% accuracy) as well as the state of the art results detailed in the notebook—and make a recommendation to management about whether to build the solution in-house or buy the algorithm from Detectocorp.

## CIFAR-10

Your image classifier will be trained and evaluated on one of the most classic and well-studied computer vision datasets, CIFAR-10. This dataset has spurred loads of innovation in neural network design and implementation. In late 2018, GPipe (https://arxiv.org/abs/1811.06965) achieved a 99% accuracy rate, with 557 million parameters. GPipe is an extremely large network with a lot of advanced techniques not introduced in this course, but feel free to use any architecture that suits your needs.

Your classifier should be able to classify images like these:

Example of CIFAR-10 images

## Main Steps

[video: Show Transcript / Summarize Video]

The following are the main steps of this project. The notebook also contains instructions and hints that will guide you through this process:

- Explore and prepare the data for training and testing.
- Design and build your neural network.
- Train the neural network on the training set.
- Evaluate your network's performance on the test set.
- Make a recommendation on the build vs. buy business decision.

Main steps of the project
