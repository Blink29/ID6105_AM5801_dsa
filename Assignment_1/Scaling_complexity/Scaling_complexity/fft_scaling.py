import numpy as np
import matplotlib.pyplot as plt
import time

# Input sizes: powers of 2 from 2^8 to 2^20
sizes = 2 ** np.arange(8, 22)
times = []

# Measure FFT time for each size
for N in sizes:
    x = np.random.rand(N)
    start = time.perf_counter()
    np.fft.fft(x)
    end = time.perf_counter()
    times.append(end - start)

# Plot results
plt.figure(figsize=(8, 5))
plt.loglog(sizes, times, 'o-', label='FFT runtime')
plt.loglog(sizes, times[0] * sizes * np.log2(sizes) / (sizes[0] * np.log2(sizes[0])), 'r--', label=r'$O(N \log N)$')
plt.xlabel("Input size N")
plt.ylabel("Time (seconds)")
plt.title("Scaling of 1D Fast Fourier Transform (FFT)")
plt.legend()
plt.grid(True, which="both", ls="--")
plt.tight_layout()
plt.show()

