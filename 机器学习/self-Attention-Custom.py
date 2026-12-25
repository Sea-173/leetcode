import torch, math
import torch.nn.functional as F

x = torch.zeros([5,2])
# x_0 = [
#     [0.0, 1.0],
#     [1.0, 0.0],
#     [0.5, 0.5],
#     [0.8, 0.2],
#     [0.2, 0.8]
# ]

x_1 = [
    [0.8, 0.2],
    [0.2, 0.8],
    [0.0, 1.0],
    [1.0, 0.0],
    [0.5, 0.5]
]

for i in range(5):
    for j in range(2):
        x[i][j] = x_1[i][j]

W_K = torch.zeros([2,2])
W_K[0,0] = 1.0
W_K[1,1] = 1.0

W_V = torch.zeros([2,2])
W_V[0,0] = 1.0
W_V[1,1] = 1.0

W_Q = torch.zeros([2,2])
W_Q[0,0] = 1.0
W_Q[1,1] = 1.0

K = torch.matmul(x, W_K)
print('K: ', K)

Q = torch.matmul(x, W_Q)
print('Q: ', Q)

V = torch.matmul(x, W_V)
print('V: ', V)

attention_scores = torch.matmul(Q, K.transpose(-2, -1))
print('attention_scores1: ', attention_scores)

attention_scores = attention_scores / torch.sqrt(
    torch.tensor(2, dtype=torch.float32))
print('attention_scores2: ', attention_scores)

attention_weights = F.softmax(attention_scores, dim=-1)
print('attention_weights: ', attention_weights)

weighted_values = torch.matmul(attention_weights, V)
print('weighted_value: ', weighted_values)

