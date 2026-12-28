batch, length = 8, 64
accum, workers = 2, 3
tokens = batch * length * accum * workers
print(tokens, tokens * 1000)
