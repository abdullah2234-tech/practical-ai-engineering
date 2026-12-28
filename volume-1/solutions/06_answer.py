label = " review-004 "
clean = label.strip()
kind, dash, code = clean.partition("-")
print(kind.upper(), code)
