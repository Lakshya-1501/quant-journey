# Code Exercise 5: Use np.linalg.eig to find eigenvalues of a 3×3 symmetric matrix — verify by hand 

import numpy as np

A = np.array([
    [2, 1, 0],
    [1, 2, 0],
    [0, 0, 3]
])

eigenvalues, eigenvectors = np.linalg.eig(A)

print("\nEigenvalues:")
print(eigenvalues)

print("\nEigenvectors:")
print(eigenvectors)