cut = (2 + 6) / 2
for t in [2, 4, 6]:
    tag = "slow" if t >= cut else "fast"
    print(t, tag)
