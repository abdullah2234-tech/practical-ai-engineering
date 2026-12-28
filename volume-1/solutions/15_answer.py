def batch(text):
    try:
        n = int(text)
    except ValueError:
        return None
    if n > 0:
        return n
    return None

for item in ["x", "0", "-3", "8"]:
    print(batch(item))
