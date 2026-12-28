n = 128762880
for bytes_each in [4, 16]:
    print(round(n*bytes_each / 2**30, 3), "GiB")
