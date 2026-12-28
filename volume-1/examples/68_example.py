tokens_per_step = 2048
steps = 5000
speed = 1600
total = tokens_per_step * steps
print(total, round(total/speed/3600, 2))
