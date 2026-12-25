"""
计算一个数的平方根
"""

def getSqrt(x):
    lr = 0.001
    x0 = x // 2

    while True:
        y = (x0 ** 2 - x) ** 2
        if abs(y) < 1e-3:
            break
        x0 = x0 - lr * 4*x0*(x0**2-x)
    return abs(x0)

print(getSqrt(45))