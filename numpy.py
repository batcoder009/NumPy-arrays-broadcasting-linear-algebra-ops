import numpy as np

a = np.array([1, 2, 3, 4])
b = np.arange(0, 10, 2)
c = np.random.rand(3, 3)  
print("Arrays:\n", a, b, c)

print("Sum of a:", np.sum(a))
print("Mean of b:", np.mean(b))
print("Element-wise multiplication a*b[:4]:", a * b[:4])

matrix = np.arange(1, 10).reshape(3, 3)
vector = np.array([1, 0, -1])
print("Matrix:\n", matrix)
print("Broadcasted addition:\n", matrix + vector)


mat1 = np.array([[2, 3], [1, 4]])
mat2 = np.array([[1, 2], [3, 4]])
dot_product = np.dot(mat1, mat2)
print("Dot product:\n", dot_product)

inverse = np.linalg.inv(mat1)
print("Inverse:\n", inverse)

determinant = np.linalg.det(mat1)
print("Determinant:", determinant)

eigenvalues, eigenvectors = np.linalg.eig(mat1)
print("Eigenvalues:", eigenvalues)
