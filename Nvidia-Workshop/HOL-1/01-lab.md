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

'''
from transformers import AutoTokenizer, BertTokenizer, BertModel, FillMaskPipeline, AutoModelForMaskedLM, BertForMaskedLM, BertForPreTraining 

from transformers import AutoTokenizer, AutoModel        ## General-purpose fully-automatic
from transformers import AutoModelForMaskedLM            ## Default import for FillMaskPipeline
from transformers import BertTokenizer, BertForMaskedLM  ## Realized components after automatic resolution

class MyMlmPipeline(FillMaskPipeline):
    ## My Masked Language Modeling Pipeline

    ### CASE 0: Construct your pipeline automatically by pulling in the components
    ###   with their respective configs from HuggingFace. Pipeline assumes preprocessing/postprocessing.
    def __init__(self, *args, **kwargs):
        ## The fully-automatic version
        super().__init__(
            tokenizer = AutoTokenizer.from_pretrained('bert-base-uncased'),
            model = AutoModelForMaskedLM.from_pretrained("bert-base-uncased"),
            # model = BertForMaskedLM.from_pretrained("bert-base-uncased"),
            *args, **kwargs  ## <- pass in any extra arguments
        )

    ### CASE 1: Uncomment out the __call__ method to see what data is flowing.
    """
    def __call__(self, string, verbose=True):
        ## Verbose argument just there for our convenience
        input_tensors = self.preprocess(string)
        if verbose: print('\npreprocess outputs:\n', input_tensors, '\n')
        output_tensors = self.forward(input_tensors)
        if verbose: print('forward outputs:\n', output_tensors, '\n')
        output = self.postprocess(output_tensors)
        return output
    """
    
    ### CASE 2: Uncomment out the manual overrides below to verify the pipeline still works
    """
    def preprocess(self, string):
        string = [string] if isinstance(string, str) else string
        inputs = self.tokenizer(string, return_tensors="pt")           ### strings -> indices
        inputs = {k: v.to("cuda") for k, v in inputs.items()}          ### move to GPU
        return inputs

    def forward(self, tensor_dict):
        output_tensors = self.model.forward(**tensor_dict)             ### indices -> vectors -> probabilities
        return {**output_tensors, **tensor_dict}

    def postprocess(self, tensor_dict):
        ## Very Task-specific; see FillMaskPipeline.postprocess
        tensor_dict = {k: v.to("cpu") for k, v in tensor_dict.items()} ### move off GPU
        return super().postprocess(tensor_dict)                        ### probabilities (or vectors) -> outputs
    """
        
unmasker = MyMlmPipeline(device="cuda")
unmasker("Hello, Mr. Bert! How is it [MASK]?")
'''
### Environment 

**System Memory:** Large language models can require massive memory, with some needing tens or even hundreds of GB. This environment is equipped to handle significant workloads, but try to keep model sizes reasonable unless otherwise instructed.

**GPU:** GPU acceleration is crucial for fast deep learning, especially given the parallel processing demands of deep models. The thousands of CUDA cores in modern NVIDIA GPUs significantly speed up training and inference by performing parallelizable tasks (like high-dimensional matrix multiplication) very quickly.

**GPU RAM:** Large models need to reside in GPU memory for fast inference. Limited GPU RAM can be a bottleneck for using accelerated LLMs, so manage your model sizes accordingly.

%%bash
echo """
===================================================
GPU SPECIFICATION
==================================================="""
nvidia-smi
echo """
===================================================
MEMORY SPECIFICATION
==================================================="""
free -h

===================================================
GPU SPECIFICATION
===================================================
Thu Dec 24 09:16:55 2026       
+-----------------------------------------------------------------------------------------+
| NVIDIA-SMI 570.86.15              Driver Version: 570.86.15      CUDA Version: 13.0     |
|-----------------------------------------+------------------------+----------------------+
| GPU  Name                 Persistence-M | Bus-Id          Disp.A | Volatile Uncorr. ECC |
| Fan  Temp   Perf          Pwr:Usage/Cap |           Memory-Usage | GPU-Util  Compute M. |
|                                         |                        |               MIG M. |
|=========================================+========================+======================|
|   0  NVIDIA A100 80GB PCIe          On  |   00000001:00:00.0 Off |                    0 |
| N/A   41C    P0             68W /  300W |    1439MiB /  81920MiB |      0%      Default |
|                                         |                        |             Disabled |
+-----------------------------------------+------------------------+----------------------+
                                                                                         
+-----------------------------------------------------------------------------------------+
| Processes:                                                                              |
|  GPU   GI   CI              PID   Type   Process name                        GPU Memory |
|        ID   ID                                                               Usage      |
|=========================================================================================|
+-----------------------------------------------------------------------------------------+

===================================================
MEMORY SPECIFICATION
===================================================
               total        used        free      shared  buff/cache   available
Mem:           216Gi       5.0Gi       161Gi        23Mi        51Gi       211Gi
Swap:             0B          0B          0B

