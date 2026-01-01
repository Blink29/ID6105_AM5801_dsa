import time
import random
import matplotlib.pyplot as plt
import numpy as np

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]

# Measure time for different input sizes
input_sizes = list(range(100, 3100, 100))
times = []

for n in input_sizes:
    test_array = [random.randint(0, 1000) for _ in range(n)]
    start = time.time()
    bubble_sort(test_array)
    end = time.time()
    times.append(end - start)

# Plotting
plt.loglog(input_sizes, times, marker='o')
plt.loglog(input_sizes, 1e-8*np.array(input_sizes)**(2), linestyle='--')
plt.title('Bubble Sort Runtime (Polynomial Time ~ n²)')
plt.xlabel('Input Size (n)')
plt.ylabel('Time (seconds)')
plt.text(1e3, 7e-3, r'$n^2$', fontsize=12, color='black')
plt.grid(True)
plt.show()

