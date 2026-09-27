import torch

tokenizer = unmasker.tokenizer

string = "Hello World From Me, my cat and my dog!"
tokens = [tokenizer.convert_ids_to_tokens(x) for x in tokenizer.encode(string)]
token_ids = torch.tensor(tokenizer(string)['input_ids']).cuda()
embeddings = model.bert.embeddings.word_embeddings(token_ids).cpu()
print(embeddings.shape)
embeddings 