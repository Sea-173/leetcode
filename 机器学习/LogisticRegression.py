import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset

# 定义数据
w = torch.rand([3, 1])
x = torch.FloatTensor([
    [0, 0],
    [0, 1],
    [1, 0],
    [1, 1]
])
y = torch.tensor([1, 0, 0, 1], dtype=torch.float32).view(-1, 1)

# 创建数据加载器
dataset = TensorDataset(x, y)
dataloader = DataLoader(dataset, batch_size=4, shuffle=True)


# 定义模型
class LogisticRegression(nn.Module):
    def __init__(self, input_dim):
        super(LogisticRegression, self).__init__()
        self.linear = nn.Linear(input_dim, 1)
    def forward(self, x):
        return torch.sigmoid(self.linear(x))


model = LogisticRegression(2)

# 定义损失函数和优化器
criterion = nn.BCELoss()  # 二元交叉熵损失
optimizer = optim.SGD(model.parameters(), lr=0.1)

# 训练模型
num_epochs = 1000

for epoch in range(num_epochs):
    for X_batch, y_batch in dataloader:
        # 前向传播
        y_pred = model(X_batch)
        loss = criterion(y_pred, y_batch)

        # 反向传播和优化
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

    if (epoch + 1) % 100 == 0:
        print(f'Epoch [{epoch + 1}/{num_epochs}], Loss: {loss.item():.4f}')

# 测试模型
with torch.no_grad():
    y_pred = model(x)
    y_pred_class = (y_pred > 0.5).float()

# 计算准确率
accuracy = (y_pred_class == y).float().mean()
print(f'Accuracy: {accuracy.item():.4f}')
print(list(model.parameters()))
# 打印预测结果
print('Predictions:', y_pred_class.squeeze().tolist())