import numpy as np
import matplotlib.pyplot as plt

# 给定的点
points = np.array([[1, 2], [2, 1], [3, 2], [2, 3]])

# 图像的宽度和高度
height, width = 4, 4  # 假设图像大小为4x4

# 定义Hough变换的参数空间
a_max, b_max = width, height
r_max = int(np.sqrt(width**2 + height**2)) + 1
hough_space = np.zeros((a_max, b_max, r_max))

# 遍历每个点
for x, y in points:
    for a in range(a_max):
        for b in range(b_max):
            r = int(np.sqrt((x - a)**2 + (y - b)**2))
            if r < r_max:
                hough_space[a, b, r] += 1

# 找到Hough空间中的峰值
a_idx, b_idx, r_idx = np.unravel_index(hough_space.argmax(), hough_space.shape)
a, b, r = a_idx, b_idx, r_idx

# 输出检测到的圆的参数
print(f"Detected circle: center = ({a}, {b}), radius = {r}")

# 可视化Hough空间
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
a_vals, b_vals, r_vals = np.meshgrid(np.arange(a_max), np.arange(b_max), np.arange(r_max), indexing='ij')
ax.scatter(a_vals, b_vals, r_vals, c=hough_space.flatten(), cmap='viridis')
ax.set_xlabel('a')
ax.set_ylabel('b')
ax.set_zlabel('r')
plt.title('Hough Space')
plt.show()