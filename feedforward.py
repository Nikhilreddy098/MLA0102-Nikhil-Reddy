import numpy as np

x = np.array([[0,0],[0,1],[1,0],[1,1]])
y = np.array([[0],[1],[1],[0]])

np.random.seed(1)
w1 = np.random.randn(2,2)
w2 = np.random.randn(2,1)
lr = 0.1

def sigmoid(z): return 1/(1+np.exp(-z))

for _ in range(5000):
    a1 = sigmoid(np.dot(x, w1))
    a2 = sigmoid(np.dot(a1, w2))
    w2 += lr * np.dot(a1.T, (y - a2) * a2 * (1 - a2))
    w1 += lr * np.dot(x.T, np.dot((y - a2) * a2 * (1 - a2), w2.T) * a1 * (1 - a1))

print("Predictions:")
print(np.round(a2, 3))
