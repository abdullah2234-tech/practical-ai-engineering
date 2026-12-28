import math
plan = 100
for step in [1, 10, 50, 100]:
    warm = min(1., step/10)
    decay = 0.55 + 0.45*math.cos(math.pi*step/plan)
    print(step, round(0.001*warm*decay, 7))
