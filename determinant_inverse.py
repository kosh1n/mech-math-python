"""Determinant, rank and inverse — check hand calculations with NumPy."""

import numpy as np

A = np.array([[3.0, 1.0, 2.0],
              [0.0, 2.0, 1.0],
              [1.0, 0.0, 2.0]])
B = np.array([[4.0, 1.0],
              [2.0, 3.0]])
C = np.array([[1.0, 3.0, 2.0],
              [2.0, 6.0, 4.0],
              [0.0, 1.0, 1.0]])  # row 2 = 2 * row 1, so rank < 3

print("det(A) =", round(np.linalg.det(A)))          # hand answer: 9
print("rank(C) =", np.linalg.matrix_rank(C))        # hand answer: 2

B_inv = np.linalg.inv(B)
print("B_inv =\n", B_inv)                            # (1/10)[[3,-1],[-2,4]]
print("B @ B_inv =\n", np.round(B @ B_inv, 10))      # should be identity

# A singular matrix has det = 0 and no inverse:
print("det(C) =", round(np.linalg.det(C)))           # 0 -> not invertible
