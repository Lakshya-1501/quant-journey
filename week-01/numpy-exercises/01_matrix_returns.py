# Code Exercise 1: Create a 5×5 matrix of random returns, compute row-wise and column-wise mean, std

import numpy as np

# Simulate daily returns for 5 assets over 5 days
returns = np.random.uniform(-0.15,0.25,size=(5,5))
print(returns)

# Row-wise
row_mean = np.mean(returns,axis=1)
row_std = np.std(returns,axis=1)
print('Row-wise mean: ')
print(row_mean)
print('Row-wise std: ')
print(row_std)

# Column-wise
col_mean = np.mean(returns,axis=0)
col_std = np.std(returns,axis=0)
print('Col-wise mean: ')
print(col_mean)
print('Col-wise std: ')
print(col_std)
