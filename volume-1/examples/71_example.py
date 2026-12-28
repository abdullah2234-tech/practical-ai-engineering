def add(a, b):
    return a + b

tools = {"add": add}
name = "add"
if name in tools:
    print(tools[name](7, 3))
else:
    print("review")
