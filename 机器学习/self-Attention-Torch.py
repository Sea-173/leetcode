import torch
import torch.nn as nn
import torch.nn.functional as F


class SingleHeadSelfAttention(nn.Module):
    def __init__(self, input_dim):
        super(SingleHeadSelfAttention, self).__init__()
        self.input_dim = input_dim

        # 初始化权重矩阵
        self.W_Q = nn.Linear(input_dim, input_dim)
        self.W_K = nn.Linear(input_dim, input_dim)
        self.W_V = nn.Linear(input_dim, input_dim)

    def forward(self, x):
        batch_size, seq_len, input_dim = x.size()

        # 计算查询、键、值
        Q = self.W_Q(x)
        K = self.W_K(x)
        V = self.W_V(x)

        # 计算注意力分数
        attention_scores = torch.matmul(Q, K.transpose(-2, -1)) / torch.sqrt(
            torch.tensor(input_dim, dtype=torch.float32))

        # 应用softmax得到注意力权重
        attention_weights = F.softmax(attention_scores, dim=-1)

        # 计算加权值
        weighted_values = torch.matmul(attention_weights, V)

        return weighted_values


# 示例使用
input_dim = 4
seq_len = 5
batch_size = 1

# 随机生成输入数据
x = torch.randn(batch_size, seq_len, input_dim)

# 初始化self-attention层
attention = SingleHeadSelfAttention(input_dim)

# 前向传播
output = attention(x)

print("输入数据:\n", x)
print("输出数据:\n", output)