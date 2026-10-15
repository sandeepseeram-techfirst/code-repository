## Large Language Modelling 

1. A pipeline has three stages. The flow is input → tokenization → model inference → task-dependent post-processing → output. The tokenizer turns text into IDs, the model turns IDs into logits, and post-processing turns logits into labels and scores. In fill-mask, post-processing is what produces the ranked tokens with probabilities. Passing "none" disables post-processing. The "deep learning" part is only the middle tensor-to-tensor step. 

2. The tokenizer and model must match. The tokenizer holds the vocabulary and special tokens, and it also does truncation and padding. For BERT it is WordPiece with a 30,000-token vocabulary, and it lowercases the text. A wrong tokenizer fails silently, because the model still returns output, just wrong output. A tokenizer is like model weights in that it has an algorithm and a vocabulary, and both are saved and loaded together. 

3. **config.json** controls model construction. It defines the architecture class and hyperparameters used to build the model before the weights load. It overrides Transformers defaults. Other frameworks, such as NVIDIA NeMo, read or convert the same files to work on the tensors directly. This is why the Hub works as a cross-framework interchange format.

4. BERT-base facts.

* It has 12 layers, a 768 hidden size, 12 attention heads and 110M parameters, against 340M for BERT-large.

* It is trained with a masked-language-modeling objective on English text.

* Input is capped at 512 tokens after tokenization.

* The model card documents biased predictions that carry over to every fine-tune of it. The instructor's "read intended uses and limitations" advice is meant literally. 


### Masked Language Modeling (MLM)
Training Goal: Recover the original tokens.
Augmentation: Among the training data, replace some of the tokens with [MASK] and swap some more with random tokens.
Objective: Gain bidirectional reasoning skills for per-token tasks.

### Next-Sentence Prediction (NSP)
Training Goal: Predict in if sentence A follows sentence B.
Augmentation: Lump together sentence pairs, with 50% chance of A and B appearing in that order in the dataset.
Objective: Enforce long-span reasoning and endow the first token with general classification skills.

Zero-Shot Inference: A model is asked to predict things that it was never specifically trained to predict.
Few-Shot Inference: A model is asked to predict things that have come up in training (or are exemplified in the context), but the amount of training done on this category of data is aggressively limited.


### Token-Level Predictions
Generate predictions for every entry in the sequence.
Great for 1-to-1 token conversion or selection tasks, including Range Prediction for generating subsets.

### Sequence-Level Prediction
Pull passage-level data by taking the values from a specific sequence entry and pulling out insight from it.
Great for semantic analysis and passage classification.

### Multi-Query Prediction
Query the encoder architecture multiple times over to generate a number of sequence-level predictions.
Useful for generating an unbounded number of realizations, one generation at a time.

### Machine Translation
Machine Translation is the task of automatically translating text from one language to another using software. While the term may sound straightforward, machine translation is an extremely complex task that requires models to understand and generate languages with vastly different grammar, syntax, word order, and even cultural nuances.

For instance, translating from a language like Japanese, which often places the verb at the end of the sentence, to English, which follows a subject-verb-object (SVO) structure, can be tricky. Additionally, languages often have unique idiomatic expressions and contextual meanings that must be accurately captured by the model.


