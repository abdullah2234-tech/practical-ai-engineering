def parse(s):
    try:
        return int(s) or None
    except ValueError:
        return None

print(parse("0"))
