class Meter:
    def __init__(self):
        self.count = 0

    def add(self, n):
        self.count += n

a = Meter()
b = Meter()
a.add(4)
b.add(3)
print(a.count, b.count)
