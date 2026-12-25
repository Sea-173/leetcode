import torch
import torch.nn.functional as F

x = torch.FloatTensor([
    # [x1, x2, 1]
    [0, 0, 0, 1],
    [0, 1, 0, 1],
    [1, 0, 0, 1],
    [1, 1, 1, 1]
    # [0, 0,  1],
    # [0, 1,  1],
    # [1, 0,  1],
    # [1, 1,  1]
])
y = torch.tensor([1, 0, 0, 1], dtype=torch.float32).view(-1, 1)
# w = torch.rand([3, 1])
w = torch.FloatTensor([-1, -1, 2, 0.5]).view(4,1)
# w = torch.FloatTensor([0.5, 0.5, -0.8]).view(3,1)
lr = 0.1

for _ in range(0):
    y_hat = torch.sigmoid(torch.matmul(x, w))
    gradient = torch.matmul(x.t(), y_hat - y)/4
    w = w - lr * gradient

y_hat = torch.sigmoid(torch.matmul(x, w))
print(torch.matmul(x, w))
print(y_hat)
y_pred = (y_hat>0.5).long()
print(y_pred)
print(w)