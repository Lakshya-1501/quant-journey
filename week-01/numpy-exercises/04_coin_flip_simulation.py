# Code Exercise 4: Simulate 1000 coin flips with np.random, compute empirical probability of heads

import numpy as np

# Tails - 0
# Heads - 1

flips = np.random.randint(0,2,size=1000)

num_head = np.sum(flips)

prob_head = num_head / 1000

print("Empirical Probability of Heads:", prob_head)