## Large Language Modelling 

1. A pipeline has three stages. The flow is input → tokenization → model inference → task-dependent post-processing → output. The tokenizer turns text into IDs, the model turns IDs into logits, and post-processing turns logits into labels and scores. In fill-mask, post-processing is what produces the ranked tokens with probabilities. Passing "none" disables post-processing. The "deep learning" part is only the middle tensor-to-tensor step. 

