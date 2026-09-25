## Hands-on Lab 

The **NVIDIA A100** is a data-center Tensor Core GPU built on the Ampere architecture (launched in 2020), designed for AI training, inference, data analytics, and high-performance computing (HPC). 

**Hosted vs. self-hosted** is a design decision. Models that are too big for your hardware are consumed as remote endpoints. Smaller models can run locally. Mixing the two is a common production tactic for cost, latency, and capability.

**Software interfaces matter**. Production LLM apps depend on structured I/O, such as tool or function calling and API integration, so models can interact reliably with other systems.

**Orchestration is the application layer.** Value comes from composing endpoints (models, tools, services) rather than relying on a single model. LangChain-style chains and agents are the pattern.

## Encoder vs. Decoder Models

1. GPT is a decoder model. The "G" stands for Generative, and GPT is built from a stack of transformer decoder blocks. 

### Encoder: the reader
Imagine reading a whole sentence before you answer a question about it. An encoder works that way. Every word can look at every other word, both before and after it, so the model builds a full understanding of the text. 
**BERT is the classic example. It is good at sentiment detection, question answering, search and embeddings.**

### Decoder: the writer
Imagine a friend who writes a story one word at a time and can't peek at words they haven't written yet. A decoder works that way. Each word can only look at the words before it. The model predicts the next token, adds it to the text, and repeats.
**This is why GPT-style models suit chat, writing and code.** 

The original Transformer had both parts. The encoder reads the input, and the decoder writes the output while looking back at what the encoder understood. This design suits translation. GPT dropped the encoder and kept only the decoder. 