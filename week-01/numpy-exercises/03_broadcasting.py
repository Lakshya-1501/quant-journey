# Code Exercise 3: Broadcasting — add a 1D array to each row of a 2D array without a for loop 

import numpy as np

matrix = np.array([
    [1,2,3,4],
    [5,6,7,8],
    [9,10,11,12]
])

arr = np.array([10,20,30,40])

print("Matrix:")
print(matrix)

print("\nArray:")
print(arr)

print("\nResult:")
print(matrix+arr)