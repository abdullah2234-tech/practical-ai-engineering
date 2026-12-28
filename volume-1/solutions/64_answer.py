means = [2., 8.]
sizes = [3, 1]
total = sum(a*b for a, b in zip(means, sizes))
print(sum(means)/2, total/sum(sizes))
