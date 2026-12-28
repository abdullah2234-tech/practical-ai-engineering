from operations import simulate
def reference(s):
    return ''.join(c for c in s.upper() if 'A'<=c<='Z')
for s in ['9R-a', ' aB_', '5']:
    got = simulate(('letters','upper'),s)
    assert got == reference(s)
    print(repr(got))
