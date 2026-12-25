import numpy as np


def apply_erosion(image, kernel):
    # 获取图像和kernel的尺寸
    image_height, image_width = image.shape
    kernel_height, kernel_width = kernel.shape

    # 计算输出图像的尺寸
    output_height = image_height - kernel_height + 1
    output_width = image_width - kernel_width + 1

    # 初始化输出图像
    eroded_image = np.zeros((output_height, output_width), dtype=np.uint8)

    # 应用腐蚀操作
    for i in range(output_height):
        for j in range(output_width):
            # 获取当前窗口
            window = image[i:i + kernel_height, j:j + kernel_width]
            # 检查窗口是否完全匹配kernel
            if np.all(window >= kernel):
                eroded_image[i, j] = 1
            else:
                eroded_image[i, j] = 0

    return eroded_image


def apply_dilation(image, kernel):
    # 获取图像和kernel的尺寸
    image_height, image_width = image.shape
    kernel_height, kernel_width = kernel.shape

    # 计算输出图像的尺寸
    output_height = image_height + kernel_height - 1
    output_width = image_width + kernel_width - 1

    # 初始化输出图像
    dilated_image = np.zeros((output_height, output_width), dtype=np.uint8)

    # 应用膨胀操作
    for i in range(image_height):
        for j in range(image_width):
            if image[i, j] == 1:
                dilated_image[i:i + kernel_height, j:j + kernel_width] = 1

    return dilated_image


def apply_opening(image, kernel):
    # 应用腐蚀操作
    # eroded_image = apply_erosion(image, kernel)

    # 应用膨胀操作
    opened_image = apply_dilation(image, kernel)

    return opened_image


# 示例输入图像（8x8的二维数组）
image = np.array([
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 0, 1, 1, 0, 0, 0],
    [0, 1, 1, 0, 1, 1, 1, 1],
    [0, 1, 0, 1, 1, 0, 0, 1],
    [0, 0, 1, 0, 1, 1, 0, 1],
    [0, 0, 1, 1, 1, 1, 1, 0],
    [1, 1, 1, 0, 1, 0, 1, 1],
    [0, 0, 0, 0, 0, 0, 1, 0]
], dtype=np.uint8)

# 示例kernel（3x3的矩阵）
kernel = np.array([
    [0, 1, 0],
    [0, 1, 1],
    [0, 1, 0]
], dtype=np.uint8)

# 应用opening操作
result_image = apply_opening(image, kernel)

# 打印结果图像
print(result_image)