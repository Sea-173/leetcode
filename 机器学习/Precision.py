"""
给出计算precision的函数
"""

def getPrecision(pred_label, y_true):
    tp, fp = 0, 0

    for i, j in zip(y_true, pred_label):
        if i == 1 and j == 1:
            tp += 1
        elif i == 0 and j == 1:
            fp += 1

    return tp / (tp + fp)