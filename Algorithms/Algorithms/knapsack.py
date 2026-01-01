import time
import random
import matplotlib.pyplot as plt
import sys
import numpy as np

sys.setrecursionlimit(10000)  # Increase recursion limit for brute force

# Brute-force recursive solution
def knapsack_brute_force(values, weights, W, n):
    if n == 0 or W == 0:
        return 0
    if weights[n - 1] > W:
        return knapsack_brute_force(values, weights, W, n - 1)
    else:
        return max(
            knapsack_brute_force(values, weights, W, n - 1),
            values[n - 1] + knapsack_brute_force(values, weights, W - weights[n - 1], n - 1)
        )

# Dynamic Programming solution
def knapsack_dp(values, weights, W):
    n = len(values)
    dp = [[0] * (W + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(W + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(dp[i - 1][w], values[i - 1] + dp[i - 1][w - weights[i - 1]])
            else:
                dp[i][w] = dp[i - 1][w]
    
    return dp[n][W]

# Generate test data
def generate_test_data(n_items, max_weight=15, max_value=100):
    weights = [random.randint(1, max_weight) for _ in range(n_items)]
    values = [random.randint(1, max_value) for _ in range(n_items)]
    capacity = int(sum(weights) / 2)
    return values, weights, capacity

# Collect timing data
item_sizes = list(range(5, 31, 5))  # Up to 30 for brute force
brute_times = []
dp_times = []

for n_items in item_sizes:
    values, weights, capacity = generate_test_data(n_items)
    
    # Time brute force (skip if it takes too long)
    try:
        start = time.time()
        result_brute = knapsack_brute_force(values, weights, capacity, n_items)
        brute_times.append(time.time() - start)
    except RecursionError:
        brute_times.append(None)
    
    # Time DP
    start = time.time()
    result_dp = knapsack_dp(values, weights, capacity)
    dp_times.append(time.time() - start)

# Plotting
plt.figure(figsize=(10, 6))
plt.loglog(item_sizes, dp_times, label='Dynamic Programming', marker='o')
plt.loglog(item_sizes, brute_times, label='Brute Force', marker='o')
plt.loglog(item_sizes, 3.e-7*(2.**(np.array(item_sizes))), label='Exponential', marker='*',linestyle='--')

plt.xlabel("Number of Items")
plt.ylabel("Execution Time (seconds)")
plt.title("0/1 Knapsack: Brute Force vs Dynamic Programming Scaling")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

