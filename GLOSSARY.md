# CS 387 Glossary

Terms from units 19 to 21, in alphabetical order. The notebook in parentheses at the end of each entry is where the course explains the term. When two are listed, the first one introduces it and the second one explains it more fully.

## A

**Accuracy**: the fraction of examples whose label the model gets right. (19_0_1, 19_1_1)

**Accuracy paradox**: when one class is rare, a model that never predicts that class can still have very high accuracy, because almost every answer of "not that class" is right. On a set with 5 Ragdolls in 155 photos, a detector that never says "Ragdoll" has an accuracy of 0.968, against 0.981 for the Pets model, which finds 4 of the 5. (19_1_2)

**Activation function**: the function a neuron applies to its weighted sum. Sigmoid, ReLU and the step function are the ones used in these units. (19_1_3, 20_1_1)

**Adam**: an optimizer that moves every weight against its slope, as gradient descent does, but adjusts the step size for each weight separately based on that weight's recent slopes. This usually makes the learning rate easier to choose. A learning rate of 0.001 is the usual starting value. (20_0_2, 21_0_1)

**Autograd**: the part of PyTorch that works out slopes. It keeps a record of every calculation that uses a tracked tensor, and `.backward()` uses that record to get the slope for every weight at once. Short for automatic gradients. (20_0_1)

## B

**Backpropagation**: working backward from the loss through the recorded steps of a calculation, multiplying the slope of each step along the way, to get the slope for every weight. It is how autograd works. (20_0_1)

**Backward pass**: the part of a training step that goes from the loss back to the weights and fills in each weight's `.grad`. It is started by `loss.backward()`. (20_0_1)

**Baseline**: the score of a simple method that doesn't learn anything from the data, used to judge whether a model's score is any good. An example is always predicting the most common breed. (19_1_1)

**Batch**: a small group of training examples that the model works through before its weights are updated once. The Pets model in 19_0_1 uses batches of 32 photos, and the networks in unit 21 use batches of 64 images. (19_0_1, 21_0_1)

**Batch dimension**: the first dimension of the tensors a PyTorch model works on, with one entry for each example. `.unsqueeze(0)` adds it when there is only one example. (20_0_1)

**Bias**: the extra learned number added to a neuron's weighted sum. It shifts the sum up or down whatever the features are. It has nothing to do with bias in the sense of unfairness. (19_1_3)

**Binary cross-entropy**: the cross-entropy loss for a yes/no problem with a sigmoid output, `nn.BCELoss` in PyTorch. (20_1_1)

**Broadcasting**: NumPy's rule for combining arrays of different shapes, such as adding a bias of shape (4,) to scores of shape (800, 4). The smaller array is repeated to match the larger one. (19_1_4)

## C

**Class (in Python)**: a bundle of data together with the functions that work on that data. A PyTorch model is written as a class. This is a different use of the word from a class a model predicts, such as a breed. (20_1_1)

**Confidence**: in these notebooks, the probability the model gives to the answer it picks, which is the highest of its probabilities. With four breeds it is always at least 0.25. High confidence doesn't mean the answer is right. (19_0_2)

**Confusion matrix**: a table with one row for each true class and one column for each predicted class, where each cell counts the examples with that combination. The diagonal holds the right answers. (19_0_2, 19_1_2)

**Cross-entropy loss**: the loss used for classification. For each example it is −log of the probability the model gave to the true class, averaged over the examples. It is near 0 for confident right answers and large for confident wrong ones. PyTorch's `nn.CrossEntropyLoss` takes raw scores and applies softmax itself. (19_1_4, 21_0_1)

## D

**`DataLoader`**: the PyTorch tool that deals out a dataset in batches. With `shuffle=True` it puts the examples in a new random order every epoch. (21_0_1)

**Decision boundary**: the places where a model's answer changes from one class to another. For a single neuron it is where the weighted sum equals 0, which is a straight line when there are two features. (19_1_5)

**Device**: where a tensor is stored and used, either `'cuda'` (a GPU) or `'cpu'`. All the tensors in one calculation have to be on the same device, and `.to(device)` moves them. (20_0_1)

**Diverging**: what happens when the learning rate is too large. Each step overshoots the bottom of the bowl and lands farther up the other side, so the loss grows instead of shrinking. (20_0_2)

**Dot product**: multiplying two arrays of the same length element by element and adding up the results, written `x @ w` in NumPy. A neuron's weighted sum is the dot product of the features and the weights, plus the bias. (19_1_3)

**Dropout**: a way to slow overfitting. During training, `nn.Dropout(p)` sets each hidden value to 0 with probability p, choosing again for every image and batch, and divides the values that remain by 1 − p. During evaluation it does nothing. (21_1_1)

## E

**Early stopping**: keeping a copy of the weights whenever the validation loss reaches a new low, stopping when it hasn't improved for a set number of epochs (the patience), and then putting the best copy back. (21_1_1)

**Epoch**: one pass through all of the training examples. (19_0_1)

**Evaluation**: measuring a model's loss and accuracy on a set of data without changing its weights, with `model.eval()` and `torch.no_grad()`. (21_0_1)

## F

**F1 score**: a single number that combines precision and recall. (19_1_2)

**False negative (FN)**: an example of the class you care about that the model missed. (19_1_2)

**False positive (FP)**: an example of another class that the model gave the label you care about, also called a false alarm. (19_1_2)

**Fashion-MNIST**: a set of 70,000 grayscale photos of clothing and shoes, each 28 × 28 pixels, in 10 classes. The course uses 10,000 training, 5,000 validation and 10,000 test images from it. (21_0_1)

**Feature extraction**: reusing a pretrained model by freezing the whole pretrained network and training only a new last layer on the features it computes. This is what 19_0_1 does. (19_0_1)

**Features**: the numbers a model works from when it makes a prediction. ResNet-18 turns each photo into 512 features for its last layer. The network learned to compute them, and they don't correspond to anything we can name, such as ear length or fur color. (19_0_2)

**Fine-tuning**: reusing a pretrained model by letting training change some or all of its pretrained weights, usually only a little. (19_0_1, 22_1_1)

**Flattening**: laying the rows of an image end to end as one row of numbers, so that an `nn.Linear` layer can use it. It loses the information about which pixels are next to each other. (21_0_1)

**Forward pass**: running the inputs through the model to get its outputs. (20_0_1, 21_0_1)

**Freezing**: stopping some of a model's weights from changing during training. In PyTorch this is done by setting `requires_grad = False` on them. (19_0_1)

## G

**GPU (graphics processing unit)**: a chip originally designed for graphics that can do thousands of multiplications at the same time. Most neural networks train much faster on a GPU than on a CPU. (19_0_1)

**Gradient**: PyTorch's word for a slope: how much the loss changes when a weight changes by a tiny amount. After `loss.backward()`, each weight's gradient is in its `.grad`. New gradients are added to the old ones until you clear them with `optimizer.zero_grad()`. (20_0_1)

**Gradient descent**: the method used to train every network in the course. Work out every weight's slope, move every weight a small step against its slope, and repeat. (20_0_2)

**`grad_fn`**: the note a tracked tensor carries about the calculation that produced it. Autograd follows these notes backward. (20_0_1)

## H

**Hidden layer**: a layer of neurons between the inputs and the output layer. Its outputs are new features that the network computes for itself. Two hidden neurons are enough to turn XOR into a problem that one straight line can separate. (19_1_5, 20_1_1)

## I

**ImageNet**: a large collection of labeled web photos. In this course it means the version used for a yearly research competition, with about 1.2 million training photos in 1,000 categories. ResNet-18 was pretrained on it. (19_0_1)

## L

**Label**: the right answer for an example. In the Pets data, the label is the breed. (19_0_1)

**Last layer**: the final step of a network, which turns the features into one score per possible answer. 19_0_1 replaces ResNet-18's last layer, which gives 1,000 scores, with one that gives 4. (19_0_1, 19_1_3)

**Layer**: one stage of calculation in a neural network. It takes in a list of numbers, combines them using its own learned numbers, and passes a new list of numbers on. (19_0_1)

**Learning rate**: the small number that a weight's slope is multiplied by to get the size of a gradient descent step. If it is too small, training barely moves. If it is too large, training diverges. (20_0_2)

**Logarithm**: in this course, "log" always means the natural logarithm, `np.log`. It undoes e^x, so log(e^x) = x. log(1) is 0, and the log of a number between 0 and 1 is negative, more so the closer the number is to 0. (19_1_4)

**Logistic regression**: a model for yes/no questions that takes one weighted sum of the features, adds a bias, and applies sigmoid. It does the same calculation as a single neuron. (19_1_3)

**Logits**: another name for a model's raw scores, before softmax. (21_0_1)

**Loss**: a number that measures how wrong a model's outputs are. Training changes the weights to make it smaller. (19_0_1, 19_1_4)

## M

**Mask**: an array of `True` and `False` values used to select elements of another array of the same length, such as `breed[split == 'test']`. `&` combines two masks and `~` flips one. (19_1_1, 19_1_2)

**Matrix multiplication**: many dot products at once. `W @ x` takes the dot product of every row of `W` with `x`. See also *shape rule*. (19_1_3)

**Mean squared error (MSE)**: the average of the squared differences between predictions and actual values. It is the loss used for the penguin example. (20_0_2)

**`model.train()` and `model.eval()`**: switch the layers that behave differently in training and evaluation, such as dropout, between their two behaviors. Forgetting `model.eval()` with dropout gives results that are too low and change every time. (21_0_1, 21_1_1)

## N

**Neuron**: a weighted sum of inputs plus a bias, passed through an activation function. (19_1_3)

**`nn.Linear(n_in, n_out)`**: PyTorch's layer of `n_out` neurons, each taking `n_in` inputs. It has `n_in × n_out` weights and `n_out` biases. (20_1_1)

**`nn.Module`**: the class every PyTorch model is built on. `__init__` creates the layers, `forward` says how they are used, and calling `model(x)` runs `forward`. (20_1_1)

**`nn.Sequential`**: a shorter way to write a model whose layers are applied one after another. (20_1_1)

**Nudge test**: measuring a slope directly by changing one value a tiny amount up and down and dividing the change in the result by the total change. (20_0_1)

**NumPy array**: a grid of values of one type that supports operations on the whole array at once. Its `.shape` is, for example, `(800,)` for one dimension or `(800, 512)` for two. (19_1_1)

## O

**Optimizer**: the PyTorch object that updates the weights from their slopes. `optimizer.zero_grad()` clears the old slopes and `optimizer.step()` moves the weights. SGD and Adam are two kinds. (20_0_2)

**Overfitting**: when a model learns things that are specific to its training examples and don't carry over to new ones. It shows as training accuracy that keeps rising while validation accuracy stops improving and validation loss starts to rise. (19_1_1, 21_1_1)

**Oxford-IIIT Pet dataset**: photos of 37 breeds of cats and dogs, collected from the web and labeled by breed. 19_0 and 19_1 use four of the breeds. (19_0_1)

## P

**Patience**: in early stopping, the number of epochs without a new lowest validation loss that you allow before stopping. (21_1_1)

**Precision**: for one class, TP / (TP + FP). When the model gives that answer, it is the fraction of the time it is right. It is read down the class's column of the confusion matrix. (19_1_2)

**Pretrained model**: a model whose weights have already been learned, usually on a large dataset, and which can be downloaded and reused. (19_0_1)

## R

**Recall**: for one class, TP / (TP + FN). Of the real examples of that class, it is the fraction the model found. It is read along the class's row of the confusion matrix. (19_1_2)

**Regularization**: methods that reduce overfitting. Dropout and early stopping are the two used in unit 21. (21_1_1)

**ReLU**: the activation function max(0, z). It passes positive values through unchanged and turns negative values into 0. (20_1_1)

**`requires_grad`**: the setting that tells PyTorch to keep a record of the calculations that use a tensor, so that its slope can be worked out. (20_0_1)

**ResNet-18**: an image network with 18 layers and about 11.7 million weights, published in 2015. The Pets model is built from it. (19_0_1, 22_1_1)

## S

**Score**: one of the raw numbers the last layer outputs, one per class. It can be any number, positive or negative, and a higher score means the model favors that class more. Softmax turns scores into probabilities. (19_0_2, 19_1_3)

**SGD (stochastic gradient descent)**: gradient descent in which each step uses only one batch of the data. The random choice of examples is the "stochastic" part. `torch.optim.SGD` is PyTorch's plain gradient descent optimizer. (20_0_2, 21_0_1)

**Shape rule**: in `A @ B` the inner sizes must match, and the outer sizes give the shape of the result. For example, `(800, 512) @ (512, 4)` gives `(800, 4)`. (19_1_3, 19_1_4)

**Sigmoid**: 1 / (1 + e^(−z)). It turns any number into a probability between 0 and 1, and sigmoid(0) is 0.5. (19_1_3)

**Slope**: how much a result changes when an input changes by a tiny amount. Its sign says which way is uphill, and its size says how strongly the result responds. See also *gradient*. (20_0_1)

**Softmax**: turns a list of scores into probabilities that add up to 1. It raises e to the power of each score and divides by the total. Only the differences between the scores matter. (19_0_2, 19_1_4)

**Standardizing**: subtracting a measurement's average and dividing by its standard deviation. Afterward the measurement has an average of 0, and measurements that were on different scales can share one learning rate. (20_0_2)

**`state_dict`**: a dictionary of a model's weights. `model.load_state_dict(...)` puts a dictionary of weights back into a model. (20_1_1, 21_1_1)

**Step function**: an activation that gives 1 if the weighted sum is above 0 and 0 otherwise. Gradient descent can't train the weights before it, because its slope is 0. (19_1_5, 20_1_1)

## T

**Tensor**: PyTorch's version of a NumPy array. It can also be stored on a GPU and keep a record of how it was computed. (20_0_1)

**Test set**: examples set aside until the end and used once, for a fair measure of how the model does on examples that played no part in any choice. (19_1_1)

**`torch.no_grad()`**: turns off record keeping for the code inside it. It is used when you only need a model's outputs and not any slopes, and it saves memory and time. (20_0_1)

**Training loop**: the code that repeats the training step for every batch in every epoch. One step clears the old slopes, runs the forward pass, computes the loss, runs the backward pass and updates the weights. (20_0_1, 21_0_1)

**Training set**: the examples the model learns from. (19_1_1)

**Transfer learning**: using what a model learned on one task for another task. Feature extraction and fine-tuning are two ways to do it. (19_0_1, 22_1_1)

**Transpose**: swapping the rows and columns of a matrix, written `.T`. A (4, 512) array transposed has shape (512, 4). (19_1_4)

**True negative (TN)**: an example of another class that the model correctly left out of the class you care about. (19_1_2)

**True positive (TP)**: an example of the class you care about that the model found. (19_1_2)

## V

**Validation set**: examples the model never learns from, used to check it during training and to make choices such as how many epochs to train. Because the best option is picked on it, the winner's validation score is a little too high, which is why there is also a test set. (19_1_1)

## W

**Weighted sum**: each feature multiplied by its weight, all added up, plus the bias. It is the first step of every neuron. (19_1_3)

**Weights**: the numbers inside a model that are learned during training. The word is often used for all of a model's learned numbers, including the biases. (19_0_1, 19_1_3)

## X

**XOR**: "exclusive or." The answer is 1 when exactly one of two inputs is 1. No straight line separates the four XOR points, so no single neuron can get all four right. (19_1_5)
