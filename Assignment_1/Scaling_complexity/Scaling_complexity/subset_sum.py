import time
import matplotlib.pyplot as plt

# 1️⃣ Naive recursive subset sum
def subset_sum(nums, target, i=0):
    # Base cases
    if target == 0:
        return True
    if i >= len(nums) or target < 0:
        return False

    # Recursive: include or exclude nums[i]
    include = subset_sum(nums, target - nums[i], i + 1)
    exclude = subset_sum(nums, target, i + 1)
    return include or exclude

# 2️⃣ Measure scaling
sizes = list(range(5, 28))  # number of elements (keep small to avoid huge runtimes)
times = []
exp_values = []

for n in sizes:
    nums = list(range(1, n + 1))  # simple sequence
    target = sum(nums) // 2       # typical hard target

    start = time.time()
    subset_sum(nums, target)
    end = time.time()

    elapsed = end - start
    times.append(elapsed)
    exp_values.append(1e-7*2**n)
    print(f"n={n}  time={elapsed:.5f} sec")

# 3️⃣ Plot results
plt.figure(figsize=(8, 5))
plt.plot(sizes, times, 'o-', label="Naive Subset Sum")
plt.plot(sizes, exp_values, 's--', label="2^n", alpha=0.7)
plt.yscale("log")  # exponential growth becomes a straight-ish line
plt.xlabel("Number of elements (n)")
plt.ylabel("Execution time (seconds) [log scale]")
plt.title("Naive Subset Sum Scaling ~ O(2^n)")
plt.grid(True, which="both", linestyle="--", alpha=0.6)
plt.legend()
plt.show()

