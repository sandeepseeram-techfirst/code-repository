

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