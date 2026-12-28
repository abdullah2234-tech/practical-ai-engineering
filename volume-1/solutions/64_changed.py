batch, length = 4, 64
accum, workers = 4, 3
tokens = batch * length * accum * workers
print(tokens, tokens * 1000)
