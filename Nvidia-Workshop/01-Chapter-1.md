# From Deep Learning to LLMs:  

## 1. Environment Setup

```
[Click ▶ at bottom of environment]
        │
        ▼
[Docker-based environment starts]   (defined in a "composers" directory)
        │
        ├── downloads model components
        ├── downloads Jupyter notebooks
        └── sets up the environment
        │
        ▼
   Ready to use
```

The Docker files are also pasted into the environment, so reading them is optional.

***

## 2. Classical Programming vs. Supervised Learning

```
CLASSICAL                          SUPERVISED ML
┌───────┐   hand-written   ┌────────┐     ┌───────┐ ┌────────┐
│ Input │ ──► function ──► │ Output │     │ Input │+│ Output │ (many examples)
└───────┘   (you specify)  └────────┘     └───┬───┘ └───┬────┘
                                              └────┬────┘
                                                   ▼
                                          learns a function f(x)
                                                   ▼
                                      generalizes to NEW data from
                                         the SAME distribution
```

**When to use ML:**
- The algorithm is too complex to specify by hand, or not worth specifying.
- You have enough good data.
- You can define a good training formulation.

The course focuses on **supervised** learning.

***

## 3. Running Example: Image Classification

A 200×200 RGB image has 200 × 200 × 3 = **120,000 input dimensions**. That is too high-dimensional for a handwritten algorithm.

Deep learning solves this with a progressive chain of functions:

```
Image → [Conv] → [Conv] → [Conv] → Flatten → [Dense] → [Dense] → Probabilities
200x200x3   └─ feature extractor ─┘    │       └── task head ──┘   (cat/dog/bird)
                                   1 long vector
```

***

## 4. Dense vs. Sparse (Convolutional) Layers

| | Dense | Convolutional (sparse) |
|---|---|---|
| Operation | Matrix multiply on all inputs | Local filters over small regions |
| Connections | Every input to every output | Local only |
| Assumption | None about structure | Tailored to images |
| Role | Task head | Feature extractor |
| Training | Harder, treats data like plain regression values | Easier, with built-in inductive bias |

**Nonlinearity matters.** Without a nonlinearity between layers, stacked matrix multiplies collapse into one:

```
W2 · (W1 · x)  =  (W2·W1) · x   ← just one layer
W2 · σ(W1 · x)                  ← real depth
```

**Convolution builds up hierarchically:**

```
pixels → edges/small patterns → parts → objects
 (reason locally, then reason on those reasonings, repeatedly)
```

***

## 5. Feature Extractor vs. Task Head

```
┌──────────────────────────┐   ┌─────────────────────┐
│     FEATURE EXTRACTOR    │ → │      TASK HEAD      │
│  general, transferable   │   │  task-specific      │
│  (e.g. ImageNet backbone)│   │  (cat/dog/bird)     │
└──────────────────────────┘   └─────────────────────┘
   reuse across problems         must change if classes change
```

- ImageNet-trained backbones transfer to other problems because they learn **general features**.
- Adding a "hamster" class means the head has no learned knowledge of hamsters. It may need retraining. The speaker says it may mean fully retraining.
- This is the idea behind **transfer learning**. It returns later with pre-trained language models.

***

## 6. Differentiability and Training

Every function in the pipeline must be **differentiable**. That lets us compute the gradient (slope) of the loss with respect to every parameter.

```
Input ─► Model(weights) ─► Hypothesis ─┐
                                       ├─► LOSS (how wrong?)
Ground truth ──────────────────────────┘
                 ▲                          │
                 └── update weights ◄───────┘
                     (follow the gradient downhill)
```

**Loss landscape:**

```
Loss
 │\            /\
 │ \    /\    /  \     ← local minima
 │  \  /  \  /    \
 │   \/    \/      \__ global minimum (ideal)
 └───────────────────────► weights
```

**Steps:**
1. Define a loss metric over the data.
2. Evaluate the loss for the current hypothesis.
3. Adjust the weights iteratively, one step at a time.
4. Repeat until the loss approaches a minimum (local, ideally global).

**Generalization:** The hope is that low loss on training data carries over to unseen inputs. This only holds if the **loss metric is valid**.

***

## 7. Framing Language as a Modeling Problem

Language is **classes in a sequence**.

```
Characters:  h e l l o ,   h o w ...      (small vocabulary, ~26 letters + punctuation + case)
Tokens:      "Hello" "," "how" "'s" "it" "going" "?"   (sub-word pieces)
Rare word:   "unbelievableness" → "un" "believ" "able" "ness"   (split into pieces; illustrative)
```

Tokens are preferred over characters because they carry **more information per unit** and stay reasonably small.

**What's new compared with plain classification:**

```
Image classification:   one input  ──► ONE class
Language modeling:      sequence   ──► ORDERED SEQUENCE of classes
                        (sentence / paragraph / document)
```

Standard classification experience gives a good foundation, but extra machinery is needed. The upcoming sections cover it.

***

## 8. What's Coming: Three Task Types

```
"The movie was great"
   │
   ├─ 1. SEQUENCE PREDICTION   → one label for the whole text      (e.g. positive sentiment)
   ├─ 2. PER-TOKEN PREDICTION  → a label for every token           (e.g. tagging)
   └─ 3. FORECASTING           → predict the continuation/response (generation, i.e. LLMs)
```

The next section uses **pre-trained architectures and weights**. You learn **how to use** the models first. You learn **how they work** later.

***

## 9. Key Takeaways

1. ML replaces hand-written functions with functions learned from data.
2. Depth needs nonlinearity between layers.
3. Convolution is a sparse, structure-aware feature extractor. Dense layers are the task head.
4. Feature extractors transfer. Task heads are task-specific.
5. Training needs differentiability, a loss, and iterative weight updates.
6. Language modeling is classification over an **ordered sequence of tokens**.
7. The path runs from sequence classification to per-token tasks to generation.

*Note: the token-splitting examples above are illustrative. The transcript only says long or nonsensical words get broken into smaller tokens.*