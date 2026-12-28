from math import exp
s = [-2., -2.]
print(exp(s[0]) / sum(exp(x) for x in s))
