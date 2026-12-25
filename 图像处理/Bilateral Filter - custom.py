import math

imgArr = [
    [0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 0],
    [0, 1, 0, 0, 1, 0],
    [0, 0, 0, 0, 0, 0],
]

# fenzi = math.exp(-1) + math.exp(-0.5) + 1
# fenmu = math.exp(-1) + math.exp(-0.5) + 1 + math.exp(-1.02) * 3 + math.exp(-0.52) * 3
# print(fenzi/fenmu)
# exit()
def bilateral_filter(imgArr, sigma_s, sigma_r, kernel_size):
    padding = kernel_size // 2
    m, n = len(imgArr), len(imgArr[0])
    new_imgArr = [[0 for _ in range(n-2*padding)] for _ in range(m-2*padding)]
    for row in range(len(imgArr)-2*padding):
        for col in range(len(imgArr[0])-2*padding):
            trans_row, trans_col = row + 1, col + 1
            guassin_sum = 0
            guassin_I = 0
            print()
            print('BF[I]_{' + str(row) + ',' + str(col) + '} = \\frac{1}{W_{' + str(row) + ',' + str(col) + '}} ·\\\\')
            for i in range(row, row+kernel_size):
                for j in range(col, col+kernel_size):
                    G_s = math.exp(-((i-trans_row)**2+(j-trans_col)**2)/(2 * sigma_s**2))
                    G_r = math.exp(-((imgArr[i][j]-imgArr[trans_row][trans_col])**2)/(2 * sigma_r**2))
                    s = '+' + str(imgArr[i][j]) + '·\\frac{e ^{' + str(-((i-trans_row)**2+(j-trans_col)**2)/(2 * sigma_s**2))+ '}}{2\pi} · \\frac{e^{' + str(-((imgArr[i][j]-imgArr[trans_row][trans_col])**2)/(2 * sigma_r**2)) + '}}{2·'+str(sigma_r**2)+ '·\\pi}'
                    if j == col+kernel_size-1:
                        s += '\\\\'
                    print(s)

                    guassin_I += G_s * G_r
                    guassin_sum += G_s * G_r * imgArr[i][j]
            guassin_sum = guassin_sum / guassin_I
            new_imgArr[row][col] = round(guassin_sum, 2)
            print('=' + str(guassin_sum) + '\\\\,')
    return new_imgArr

result = bilateral_filter(imgArr, 1, 5, 3)
print(result)