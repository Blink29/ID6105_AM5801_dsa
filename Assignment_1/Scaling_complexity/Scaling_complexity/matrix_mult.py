import numpy as np
import time
import matplotlib.pyplot as plt

# Matrix sizes to test
sizes = list(range(100, 5000, 100))
times = []

# Measure time for multiplying n x n matrices
for n in sizes:
    A = np.random.rand(n, n)
    B = np.random.rand(n, n)
    
    start = time.time()
    # Standard matrix multiplication
    C = np.dot(A, B)
    end = time.time()
    
    times.append(end - start)

# Plotting
plt.loglog(sizes, times, marker='o')
plt.loglog(sizes, 1e-10*np.array(sizes)**3, linestyle='--')
plt.title('Matrix Multiplication Runtime (Standard $\\mathcal{O}(n^3)$ Scaling)')
plt.xlabel('Matrix Size (n x n)')
plt.ylabel('Time (seconds)')
plt.grid(True)

# Optional: Add a big-theta label
plt.text(sizes[1], times[1], r'$\Theta(n^3)$', fontsize=12, color='red')

plt.show()

