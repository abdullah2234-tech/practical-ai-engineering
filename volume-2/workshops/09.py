from learner import train, retrieve
for row in retrieve(train(), 'sum positive values'):
    print(row)
