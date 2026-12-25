import cv2
import numpy as np

# 创建一个示例图像
input_image = np.array([
    [0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 0],
    [0, 1, 1, 1, 1, 0],
    [0, 1, 0, 0, 1, 0],
    [0, 0, 0, 0, 0, 0]
], dtype=np.float32)

# 将图像转换为灰度图像（如果输入图像是彩色图像，则不需要这一步）
# input_image_gray = cv2.cvtColor(input_image, cv2.COLOR_GRAY2BGR)

# 应用双边滤波
output_image = cv2.bilateralFilter(input_image, d=3, sigmaColor=255, sigmaSpace=1)

# 将输出图像转换回灰度图像
# output_image_gray = cv2.cvtColor(output_image, cv2.COLOR_BGR2GRAY)

# 打印输出图像
print(output_image)