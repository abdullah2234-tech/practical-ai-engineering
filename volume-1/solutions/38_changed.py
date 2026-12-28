truth = [1, 1, 1, 0, 0]
pred =  [1, 0, 1, 0, 0]
tp = sum(a*b for a, b in zip(truth, pred))
precision = tp / sum(pred)
recall = tp / sum(truth)
print(tp, round(precision, 2), round(recall, 2))
