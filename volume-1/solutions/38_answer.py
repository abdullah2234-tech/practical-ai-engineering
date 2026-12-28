def ratio(a, b):
    return a / b if b else None

tp, alerts, repairs = 0, 0, 3
print(ratio(tp, alerts), ratio(tp, repairs))
