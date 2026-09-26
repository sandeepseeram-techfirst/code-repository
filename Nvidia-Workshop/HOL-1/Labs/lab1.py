from transformers import pipeline

## Loading in the pipeline and predict the mask fill (example from model card)
unmasker = pipeline(
    'fill-mask', 
    model='bert-base-uncased',
    device='cuda',  ## Feel free to use GPU. For such a small model, not necessary
)
unmasker("Hello I'm a [MASK] model.") 