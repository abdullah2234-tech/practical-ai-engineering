words = "fix form fix chart".split()
vocab = {"<unk>": 0}
for word in sorted(set(words)):
    vocab[word] = len(vocab)
query = "fix chart".split()
print(vocab)
print([vocab.get(w, 0) for w in query])
