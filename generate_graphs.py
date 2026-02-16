import matplotlib.pyplot as plt
import os

os.makedirs("graphs", exist_ok=True)

threads = [2, 4, 8]
elapsed_times = [0.5238, 0.2781, 0.1545]  # Placeholder outputs
speedup = [elapsed_times[0]/t for t in elapsed_times]

# Elapsed Time Graph
plt.figure(figsize=(8,5))
plt.plot(threads, elapsed_times, marker='o', color='blue')
plt.xlabel("Number of Threads")
plt.ylabel("Elapsed Time (s)")
plt.title("Multi-threaded Daxpy Performance")
plt.xticks(threads)
plt.grid(True)
plt.savefig("graphs/daxpy_time.png")
plt.close()

# Speedup Graph
plt.figure(figsize=(8,5))
plt.plot(threads, speedup, marker='s', color='green')
plt.xlabel("Number of Threads")
plt.ylabel("Speedup")
plt.title("Daxpy Kernel Speedup")
plt.xticks(threads)
plt.grid(True)
plt.savefig("graphs/daxpy_speedup.png")
plt.close()
