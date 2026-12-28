import math
step, plan = 100, 100
scale = 0.5 + 0.5*math.cos(math.pi*step/plan)
print(round(scale, 2))
