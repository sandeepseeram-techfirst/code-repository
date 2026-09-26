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