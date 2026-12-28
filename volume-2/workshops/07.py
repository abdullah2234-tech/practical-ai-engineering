from learner import train
counts, vocab, examples = train()
print(len(counts), len(vocab), len(examples))
print(dict(counts['total']))
