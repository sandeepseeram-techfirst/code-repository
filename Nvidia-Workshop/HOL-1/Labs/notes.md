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


System Memory: Large language models can require massive memory, with some needing tens or even hundreds of GB. This environment is equipped to handle significant workloads, but try to keep model sizes reasonable unless otherwise instructed.

GPU: GPU acceleration is crucial for fast deep learning, especially given the parallel processing demands of deep models. The thousands of CUDA cores in modern NVIDIA GPUs significantly speed up training and inference by performing parallelizable tasks (like high-dimensional matrix multiplication) very quickly.

GPU RAM: Large models need to reside in GPU memory for fast inference. Limited GPU RAM can be a bottleneck for using accelerated LLMs, so manage your model sizes accordingly.


* The pipeline converts data to and from tensor representations via the preprocess and postprocess stages. In preprocess, the tokenizer converts the input string into a series of tokens — symbolic representations of words, letters, or subwords — that function as basic building blocks of a sentence. This tokenization process is fundamental to all large language models since it gives us something to latch onto.

* Word Embeddings: Semantic vectors representing the input tokens.
Position Embeddings: Semantic vectors representing the position of the words.
Token Type Embedding: Semantic vectors representing whether the token belongs to the first or second sentence.


The LayerNorm layer normalizes the data flowing through it so that each minibatch subscribes to a similar distribution. You've probably seen BatchNorm from computer vision; this has a similar logic, but now the normalization covers the layer outputs instead of the batch. For some more discussion, we found the PowerNorm paper helpful.

The Dropout layer just masks out some of the values during training. You've probably seen this before, and the logic is the same as usual; prevent over-reliance on a selection of features and distribute the logic throughout the network.


To summarize the key points of the LLM intake strategy:

A passage is tokenized into an ordered sequence of tokens (unique class instances).
The tokens are embedded into a vector that captures useful semantic features (meaning, position, etc).
With this, we have some obvious options for how to reason about our data:

Token-by-token reasoning: Treat each token in isolation (like classification tasks).
Problem: Tokens need to understand the context of other tokens in the sequence.
Dense layer approach: Reason about the sequence as a whole by combining all tokens at once.
Problem: Creates an intractable neural network.
The LLM solution is to do something between those two options:

Allow reasoning to be done on each token (Token-Level Reasoning), but also allow for small opportunities in which the network can consider the sequence as a whole (Sequence-Level Reasoning)!

That's where the transformer components come in! 


Transformer Attention
Transformers, introduced in the 2017 paper Attention Is All You Need, have become central to state-of-the-art language models. This architecture uses an attention mechanism to create an interface where the other entries of the sequence can communicate semantic information to other tokens in the series.

The formulation goes as follows: If we have semantic and positional information present in our embeddings, we can train a mapping from our embeddings into three semantic spaces 
, 
, and 
:

 (Key) and 
 (Query) are arguments to a similarity function (recall scaled softmax attention) to guage how much weight should be given between any pair of sequence entries in the input.

 (Value) is the information that should pass through to the next component, and is weighted by SoftmaxAttention(Key, Query) to produce an output that is positionally and semantically motivated.


 Masked Language Modeling (MLM)
Training Goal: Recover the original tokens.
Augmentation: Among the training data, replace some of the tokens with [MASK] and swap some more with random tokens.
Objective: Gain bidirectional reasoning skills for per-token tasks.


Zero-Shot Inference: A model is asked to predict things that it was never specifically trained to predict.
Few-Shot Inference: A model is asked to predict things that have come up in training (or are exemplified in the context), but the amount of training done on this category of data is aggressively limited.


Token-Level Predictions
Generate predictions for every entry in the sequence.
Great for 1-to-1 token conversion or selection tasks, including Range Prediction for generating subsets.
Sequence-Level Prediction
Pull passage-level data by taking the values from a specific sequence entry and pulling out insight from it.
Great for semantic analysis and passage classification.
Multi-Query Prediction
Query the encoder architecture multiple times over to generate a number of sequence-level predictions.
Useful for generating an unbounded number of realizations, one generation at a time.


Encoder-Decoder Models (e.g., Flan-T5): These models first encode the input into a fixed representation and then decode it into a new, ordered sequence. For example, in translation, the encoder understands the source sentence, while the decoder generates the translated sentence.
Decoder-Only Models (e.g., GPT-2): Unlike encoder-decoder models, decoder-only models predict tokens based on previous context and excel at tasks that where the input and output distributions blur together, such as in open-ended text generation and dialogue systems.


Machine Translation is the task of automatically translating text from one language to another using software. While the term may sound straightforward, machine translation is an extremely complex task that requires models to understand and generate languages with vastly different grammar, syntax, word order, and even cultural nuances.

For instance, translating from a language like Japanese, which often places the verb at the end of the sentence, to English, which follows a subject-verb-object (SVO) structure, can be tricky. Additionally, languages often have unique idiomatic expressions and contextual meanings that must be accurately captured by the model.

Shifting from Encoders to Decoders
The complexity of translation arises from the need to not just understand the source language (encoding) but also to generate a fluent and coherent translation in the target language (decoding). This is where encoder-decoder models shine. For natural language specifically:

The encoder processes the source language sentence, turning it into a fixed representation that captures its meaning.
The decoder takes this representation and generates the translated sentence in the target language, word by word.
This combination allows the model to first "understand" the meaning of a sentence before attempting to "generate" the translation. Such a structured approach leads to more accurate translations, especially in languages with drastically different sentence structures.

However, for other generative tasks, like creating open-ended text or dialogues, we can bypass the need for a fixed input representation and instead rely on a model that generates outputs one token at a time. This leads us to the next section, where we explore decoder-only models like GPT-2, which are designed for these more open-ended tasks.


Why Decoder-Only Models?
GPT-2 is an example of a decoder-only model, which is designed for autoregressive text generation. Unlike encoder-decoder models, which use a separate encoder to understand the input, decoder-only models generate text one token at a time. The model is trained to predict the next token in a sequence based on the previous ones, a process known as autoregression.

How Does Autoregressive Generation Work?
The model is given an initial prompt like "Hello world,".
It predicts the most likely next token based on the prompt.
The predicted token is added to the input sequence, and the process is repeated until the model generates a complete output.
This method allows the model to generate open-ended sequences without needing a fixed input context, making it ideal for tasks like dialogue generation, storytelling, and text completion.


An inference server acts as a centralized service for managing and interacting with models. Instead of having each user or environment load the model separately, the server handles the loading, optimization, and serving of the model, allowing other environments to interact with it as needed. This allows us to serve large or resource-intensive models efficiently and distribute their capabilities to multiple downstream processes - even those with heavily-limited GPU resources - as long as they can connect to a port and receive data.

Typically, this process involves the following steps:

Load and prepare the model. The server downloads the model and configuration files into a shared location, ensuring all required resources are accessible.
Optimize the model. For efficiency, the server may convert the model to use lower-precision formats (e.g., FP16 or INT8), which reduce memory usage and improve runtime performance without significant loss in accuracy.
Integrate an inference pipeline. The server organizes the model and its configurations into a functional pipeline that handles input processing, inference, and output generation efficiently.
Optimize the pipeline. The server replaces parts of the pipeline with more optimized interfaces - such as fused kernels, lower-assumptions strategies, and removed communication buffers - to maximize real-world performance and minimize cost/inefficiency.
Expose the model via a consistent interface. The server creates API endpoints for accessing the model, ensuring they are:
Standard: Follow well-known protocols to allow easy integration and compatibility with client tools.
Independent: Handle multiple requests in isolation, ensuring a consistent experience regardless of concurrent usage.
Scalable: Manage simultaneous requests effectively, preventing bottlenecks or crashes during heavy usage.