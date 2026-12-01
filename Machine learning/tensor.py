import torch

x = torch.tensor(10)

print(x)
print(x.ndim)
print(x.shape)


y = torch.tensor([1,2,3,4,5,6])

print(y)
print(y.ndim)
print(x.shape)


z = torch.tensor([[1,2,3],[4,5,6]])

print(z)
print(z.ndim)
print(z.shape)
