"""Eigenvalues: the directions a matrix only stretches, never rotates."""

import numpy as np

A = np.array([[2.0, 1.0],
              [1.0, 2.0]])

values, vectors = np.linalg.eig(A)
print("eigenvalues:", values)                 # 3 and 1
print("eigenvectors (columns):\n", vectors)

# Check A v = λ v for each pair
for i in range(len(values)):
    v = vectors[:, i]
    print(f"A v = {A @ v},  λ v = {values[i] * v}")

# det(A - λI) = 0 is where today's determinant practice comes in:
for lam in values:
    print(f"det(A - {lam:.0f}I) =", round(np.linalg.det(A - lam * np.eye(2))))
