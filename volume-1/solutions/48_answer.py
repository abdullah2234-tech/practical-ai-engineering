raw = "café".encode("utf8")
bad = raw[:-1].decode("utf8", errors="replace")
print(ascii(bad))
print(raw[:-2].decode("utf8"))
