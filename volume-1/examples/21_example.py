from statistics import mean

def report(values):
    return round(mean(values), 2)

if __name__ == "__main__":
    print(report([1, 2, 4]))
