def parse(text):
    try:
        value = int(text)
    except ValueError:
        return None
    return value

print(parse("-12"), parse("twelve"))
