import numpy as np

# Define two vectors
v1 = np.array([2, 4, 6])
v2 = np.array([1, 3, 5])

print("Vector 1:", v1)
print("Vector 2:", v2)

# 1. Vector Addition
add = v1 + v2
print("\nVector Addition:", add)

# 2. Dot Product
dot = np.dot(v1, v2)
print("Dot Product:", dot)

# 3. Scalar Multiplication
scalar = 3 * v1
print("Scalar Multiplication (3 * v1):", scalar)
