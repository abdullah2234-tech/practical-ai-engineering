def add(a, b):
    return a + b

tools = {"add": add}
name = "delete"
if name in tools:
    print(tools[name](7, 3))
else:
    print("review")
