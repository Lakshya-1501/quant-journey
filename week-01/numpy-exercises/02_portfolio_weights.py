# Code Exercise 2: Matrix multiplication — implement portfolio weights × returns using np.dot and @ operator

import numpy as np

# 5 assets — portfolio weights (must sum to 1.0)
weights = np.array([0.10,0.20,0.30,0.25,0.15])
# Single period return for each asset
returns = np.array([0.08,-0.03,0.12,0.05,-0.01])

# Method 1: np.dot
portfolio_returns_dot = np.dot(weights,returns)
print('Portfolio return (np.dot): ', portfolio_returns_dot)

# Method 2: @ operator
portfolio_returns_at = weights @ returns
print('Portfolio return @: ', portfolio_returns_at)

# For extended time
return_matrix = np.random.uniform(-0.15,0.25,size=(5,10))  # 5 assets, 10 days returns
portfolio_series = weights @ return_matrix
print("Portfolio Series: ",portfolio_series)