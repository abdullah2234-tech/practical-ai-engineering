class Counter:
    def __init__(self, start):
        self.count = start

    def reset(self):
        self.count = 0

c = Counter(6)
print(c.count)
c.reset()
print(c.count)
