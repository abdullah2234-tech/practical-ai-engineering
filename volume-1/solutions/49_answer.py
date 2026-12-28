vocab = {"cat": 1, "dog": 2}
inverse = {v: k for k, v in vocab.items()}
print(" ".join(inverse.get(i, "?") for i in [2, 1, 4]))
