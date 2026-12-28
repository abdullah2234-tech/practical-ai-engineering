def route(label, score):
    allowed = {"fix", "build", "test"}
    if label not in allowed or score < 0.8:
        return "ask"
    return label

print(route("test", 0.82))
print(route("publish", 0.99))
