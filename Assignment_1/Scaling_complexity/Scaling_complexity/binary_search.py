import math
import matplotlib.pyplot as plt

# 1️⃣ Binary Search Implementation
def binary_search(arr, target):
    low, high = 0, len(arr) - 1
    steps = 0

    while low <= high:
        steps += 1
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid, steps
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1, steps

# 2️⃣ Collect data for scaling
sizes = [2**k for k in range(4, 20)]  # sizes from 16 to 2^19 (~500k)
steps_list = []
log_values = []

for n in sizes:
    arr = list(range(n))
    target = arr[-1]  # worst-case scenario
    _, steps = binary_search(arr, target)
    steps_list.append(steps)
    log_values.append(math.log2(n))
    print(f"n={n:<6} steps={steps:<3} log2(n)={math.log2(n):.2f}")

# 3️⃣ Plot results
plt.figure(figsize=(8, 5))
plt.plot(sizes, steps_list, 'o-', label="Binary Search Steps")
plt.plot(sizes, log_values, 's--', label="log₂(n)", alpha=0.7)

plt.xscale("log")  # log scale for n-axis
plt.xlabel("Array size (n) [log scale]")
plt.ylabel("Steps")
plt.title("Binary Search Scaling: O(log n)")
plt.legend()
plt.grid(True, which="both", linestyle="--", alpha=0.6)
plt.show()

