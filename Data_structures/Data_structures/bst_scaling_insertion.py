import random
import time
import matplotlib.pyplot as plt
import numpy as np

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None
    
    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
        else:
            self._insert(self.root, key)
    
    def _insert(self, node, key):
        if key < node.key:
            if node.left is None:
                node.left = Node(key)
            else:
                self._insert(node.left, key)
        else:
            if node.right is None:
                node.right = Node(key)
            else:
                self._insert(node.right, key)

def time_bst_build(n):
    bst = BST()
    data = random.sample(range(n*10), n)  # unique random integers
    start = time.time()
    for key in data:
        bst.insert(key)
    end = time.time()
    return end - start

if __name__ == "__main__":
    import numpy as np

    sizes = [100, 500, 1000, 2000, 5000, 10000, 30000, 1000000]
    times = []

    for n in sizes:
        t = time_bst_build(n)
        print(f"n={n}, time={t:.5f} seconds")
        times.append(t)

    # Plot
    plt.loglog(sizes, times, 'o-', label='BST build time')
    plt.loglog(sizes, 2e-6*np.array(sizes), linestyle='--')
    plt.loglog(sizes, 4e-7*np.array(sizes)*np.log(np.array(sizes)), linestyle='-.')
    plt.xlabel('Number of elements (n)')
    plt.ylabel('Time to build BST (seconds)')
    plt.title('BST Build Time vs Number of Elements')
    plt.legend()
    plt.grid(True)
    plt.show()

