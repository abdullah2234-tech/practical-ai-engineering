class Desk:
    def __init__(self):
        self.notes = []

a, b = Desk(), Desk()
a.notes.append("open")
print(b.notes)
