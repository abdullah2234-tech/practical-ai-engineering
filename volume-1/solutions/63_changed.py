d, layers, t = 512, 8, 256
block = 12*d*d + 13*d
tables = (256 + t + 256)*d
total = layers*block + tables + 2*d
print(block, total)
print(round(16*total/2**20, 2))
