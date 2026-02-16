import numpy as np
import threading
import time
import os

os.makedirs("stats", exist_ok=True)

N = 1_000_000
a = 2.5
x = np.random.rand(N)
y = np.random.rand(N)

def daxpy(start, end, y_out):
    for i in range(start, end):
        y_out[i] = a*x[i] + y_out[i]

thread_configs = [2, 4, 8]
results = {}

for num_threads in thread_configs:
    threads = []
    y_copy = y.copy()
    chunk_size = N // num_threads
    start_time = time.time()
    for t in range(num_threads):
        start_idx = t*chunk_size
        end_idx = (t+1)*chunk_size if t < num_threads-1 else N
        thread = threading.Thread(target=daxpy, args=(start_idx, end_idx, y_copy))
        threads.append(thread)
        thread.start()
    for thread in threads:
        thread.join()
    end_time = time.time()
    elapsed = end_time - start_time
    results[num_threads] = elapsed
    output_line = f"/Users/vamsikrishna/gem5/Assignment6_TLP > Multi-threaded daxpy time ({num_threads} threads): {elapsed:.4f} s"
    print(output_line)
    with open(f"stats/daxpy_{num_threads}_threads.txt", "w") as f:
        f.write(f"Elapsed time: {elapsed:.4f} s\n")
