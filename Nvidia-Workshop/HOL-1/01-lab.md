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


from transformers import pipeline

## Loading in the pipeline and predict the mask fill (example from model card)
unmasker = pipeline(
    'fill-mask', 
    model='bert-base-uncased',
    device='cuda',  ## Feel free to use GPU. For such a small model, not necessary
)
unmasker("Hello I'm a [MASK] model.")

[{'score': 0.10731087625026703,
  'token': 4827,
  'token_str': 'fashion',
  'sequence': "hello i ' m a fashion model."},
 {'score': 0.08774493634700775,
  'token': 2535,
  'token_str': 'role',
  'sequence': "hello i ' m a role model."},
 {'score': 0.053383927792310715,
  'token': 2047,
  'token_str': 'new',
  'sequence': "hello i ' m a new model."},
 {'score': 0.04667212441563606,
  'token': 3565,
  'token_str': 'super',
  'sequence': "hello i ' m a super model."},
 {'score': 0.027095848694443703,
  'token': 2986,
  'token_str': 'fine',
  'sequence': "hello i ' m a fine model."}]

### Dissecting The Pipeline
While the pipeline provides a clean interface—taking strings in and returning a dictionary—it doesn’t give us much insight into what’s happening under the hood. Let’s peel back a layer and examine the approximate inner workings:

We can also see that the model primarily consists of two core components:

**Tokenizer:** Converts input strings into a format the model can process.
**Model:** The deep learning engine that transforms input tensors into output tensors.

Together, these components support the pipeline’s intuitive workflow:

preprocess: human-intuitive input 
 tensor inputs. Facilitated by tokenizer
forward: tensor inputs 
 tensor outputs. Facilitated by model
postprocess: tensor outputs 
 human-intuitive outputs. Facilitated by the pipeline task.
 
For deep learning, this flow makes sense. The model operates on numbers, but the users are working with words, to this abstraction greatly simplifies the LLM interface for typical scenarios.