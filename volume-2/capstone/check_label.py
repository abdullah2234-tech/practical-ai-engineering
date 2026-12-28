from toolkit import tools
def expected(s):
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return "".join(c for c in s.upper() if c in letters)

for s in ["bB-2b", "", "a2a", "42!", "q.F"]:
    got = tools["label"](s)
    if got != expected(s):
        raise ValueError((s, got, expected(s)))
    print(repr(s), repr(got))
