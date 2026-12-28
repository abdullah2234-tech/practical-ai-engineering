raw = [" FIX ", "", " Test"]
clean = [s.strip().lower() for s in raw if s.strip()]
print(clean)
print(raw)
