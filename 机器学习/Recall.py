"""
计算Recall
"""

def getRecall(pred_label, y_true):
    tp, fn = 0, 0

    for i, j in zip(y_true, pred_label):
        if i == 1 and j == 1:
            tp += 1
        elif i == 1 and j == 0:
            fn += 1
    return tp / (tp + fn)