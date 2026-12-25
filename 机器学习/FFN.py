import torch
import numpy as np

x = torch.zeros(2)
x[0], x[1] = 1., 2.
x.requires_grad_(True)
y = 0

w1 = torch.zeros([2,2])
w1[0][0] = 1.
w1[0][1] = -1.
w1[1][0] = -1.
w1[1][1] = 1.
w1.requires_grad_(True)

w2 = torch.zeros([2,2])
w2[0][0] = -1.
w2[0][1] = -1.
w2[1][0] = 1.
w2[1][1] = 1.
w2.requires_grad_(True)

w3 = torch.zeros([2])
w3[0], w3[1] = 1., 1.
w3.requires_grad_(True)

z1 = torch.t(w1) @ x
print('z1: ', z1)

u1 = torch.tanh(z1)
print('u1: ', u1)

z2 = torch.t(w2) @ u1
print('z2: ', z2)

u2 = torch.tanh(z2)
print('u2: ', u2)

z = torch.t(w3) @ u2
print('z: ', z)
y_hat = torch.sigmoid(z)
# print('y_hat: ', y_hat)

loss = - torch.log(1-y_hat)
loss.backward()

print('w1 grad: ', w1.grad)
print('w2 grad: ', w2.grad)
print('w3 grad: ', w3.grad)
