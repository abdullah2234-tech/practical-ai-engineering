import math
step, plan = 100, 100
scale = 0.55 + 0.45*math.cos(math.pi*step/plan)
print(round(scale, 2))
