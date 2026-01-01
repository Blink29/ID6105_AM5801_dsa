import time
import random
import matplotlib.pyplot as plt
import numpy as np

# --- Merge Sort Implementation ---
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left, right):
    result = []
    l = r = 0
    while l < len(left) and r < len(right):
        if left[l] <= right[r]:
            result.append(left[l])
            l += 1
        else:
            result.append(right[r])
            r += 1
    result.extend(left[l:])
    result.extend(right[r:])
    return result

# --- Benchmarking Function ---
def benchmark():
    sizes = [1000 * i for i in range(1, 21)]  # From 1000 to 20000
    times = []

    for n in sizes:
        arr = random.sample(range(n * 10), n)  # Unique elements
        start = time.time()
        merge_sort(arr)
        end = time.time()
        times.append(end - start)

    # Plotting
    plt.figure(figsize=(10, 6))
    plt.plot(sizes, times, label='Observed Runtime', marker='o')
    
    # Compare with n*log(n)
    n_log_n = [n * np.log2(n) for n in sizes]
    # Scale n log n to match the magnitude of measured time
    scale = times[-1] / n_log_n[-1]
    n_log_n_scaled = [x * scale for x in n_log_n]
    
    plt.plot(sizes, n_log_n_scaled, label='O(n log n) (scaled)', linestyle='--')
    
    plt.xlabel('Input Size (n)')
    plt.ylabel('Time (seconds)')
    plt.title('Empirical Complexity of Merge Sort')
    plt.legend()
    plt.grid(True)
    plt.show()

# Run benchmark
benchmark()

