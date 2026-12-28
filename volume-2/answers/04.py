from contract import valid
for n in [0, 32, 33]:
    print(n, valid([0]*n, 'numbers'))
