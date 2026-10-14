## Large Language Modelling 

1. A pipeline has three stages. The flow is input → tokenization → model inference → task-dependent post-processing → output. The tokenizer turns text into IDs, the model turns IDs into logits, and post-processing turns logits into labels and scores. In fill-mask, post-processing is what produces the ranked tokens with probabilities. Passing "none" disables post-processing. The "deep learning" part is only the middle tensor-to-tensor step. 

2. The tokenizer and model must match. The tokenizer holds the vocabulary and special tokens, and it also does truncation and padding. For BERT it is WordPiece with a 30,000-token vocabulary, and it lowercases the text. A wrong tokenizer fails silently, because the model still returns output, just wrong output. A tokenizer is like model weights in that it has an algorithm and a vocabulary, and both are saved and loaded together. 

3. **config.json** controls model construction. It defines the architecture class and hyperparameters used to build the model before the weights load. It overrides Transformers defaults. Other frameworks, such as NVIDIA NeMo, read or convert the same files to work on the tensors directly. This is why the Hub works as a cross-framework interchange format.

