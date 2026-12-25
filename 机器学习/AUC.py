"""
给出一个AUC的实现函数
"""
import numpy as np

# 没有考虑同一个threshold下存在1和0的情况
def getAUC(pred_label, y_true):
    pos = y_true[y_true == 1]
    neg = y_true[y_true == 0]

    threshold = np.sort(pred_label)[::-1]
    y = y_true[np.argsort(pred_label)][::-1]

    tpr, fpr = 0, 0
    tpr_all, fpr_all = [0], [0]
    x_step = 1 / float(len(neg))
    y_step = 1 / float(len(pos))

    y_sum = 0

    for i in range(len(threshold)):
        if y[i] == 1:
            tpr += y_step
        else:
            fpr += x_step
            y_sum += tpr
        tpr_all.append(tpr)
        fpr_all.append(fpr)
    auc = y_sum * x_step
    return tpr_all, fpr_all, auc


def getAUC2(pred_label, y_true):
    # pos, neg = y_true[y_true==1], y_true[y_true] == 0

    threshold = np.sort(pred_label)[::-1]
    y = y_true[np.argsort(threshold)][::-1]

    tpr, fpr = 0, 0
    tpr_all, fpr_all = [0], [0]
    # x_step, y_step = 1/float(len(neg)), 1/float(len(pos))
    auc = 0

    i = 0
    while i < len(threshold):
        right, up = 0, 0
        if y[i] == 1:
            up += 1
        else:
            right += 1
        i += 1
        while threshold[i] == threshold[i-1]:
            if y[i] == 1:
                up += 1
            else:
                right += 1
            i += 1

        auc += (tpr*2 + up) * right / 2
        tpr += up
        fpr += right
        tpr_all.append(tpr)
        fpr_all.append(fpr)
    return tpr, fpr, auc