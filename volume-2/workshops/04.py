from contract import valid
for x in [False, 0, 1.0, 1_000_001]:
    print(x, valid(x, 'number'))
