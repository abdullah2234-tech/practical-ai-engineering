state = 0
for doc in [[1,2], [4]]:
    for x in doc:
        state += x
    print(state)
