## Deep Learning

Throughout your learning adventure with deep learning, you have probably optimized a variety of models for tasks like classification and regression. In order, you probably advanced in something like the following:

* When you started out, you used linear and logistic regression to model and interpret simple linear relationships that associated your inputs with your outputs.

* When that wasn't enough, you started stacking linear layers one after another and adding non-linear activations to give your model more predictive power.

* When your data started getting intractably high-dimensional, you started using more informed sparsely-connected techniques like convolution to add more control to your reasoning criteria.

* When you realized that you didn't have enough data to properly train your models for each specific task, you got pre-trained components (i.e. VGG-16/ResNet) that were trained on a giant repository of training data and already contained the necessary logic you wanted.


**Like vision, language is highly complex and high-dimensional. For instance, a simple 200x200 color image contains 200x200x3 = 120,000 features! Now, consider the even larger number of combinations possible in natural language—it’s enormous! Fortunately, creative techniques and large pre-trained models simplify the problem, providing efficient solutions.** 

## HuggingFace 

HuggingFace is an open-source community that offers simple strategies for accessing, developing, and hosting large deep learning models for testing and deployment. The topics they support span many tasks and modalities. 

**The transformers Package:** Loading in the model requires the use of the transformers package, which is HuggingFace’s primary library for language models. Its name refers to the transformer architecture,   

**Pipelines:** HuggingFace simplifies complex deep learning tasks with its Pipeline API. A pipeline allows you to move from input to output without worrying about the internal workings. 