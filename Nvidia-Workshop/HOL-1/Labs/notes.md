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
