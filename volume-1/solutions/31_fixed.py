x, h = 3., 0.01
a = (x+h)**2
b = (x-h)**2
print(round((a-b)/(2*h), 4))
