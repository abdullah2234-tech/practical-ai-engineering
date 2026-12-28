from operations import candidates
paths = candidates('text','text',3)
print(sum(len(p)==3 for p in paths))
print(8**3)
