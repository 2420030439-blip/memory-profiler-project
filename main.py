import psutil
import time
import matplotlib.pyplot as plt

memory_usage = []

def get_memory():
    process = psutil.Process()
    mem = process.memory_info().rss / (1024 * 1024)  # MB
    return mem

# Dummy function to simulate memory leak
def memory_leak():
    data = []
    for i in range(10):
        data.append(" " * 10**6)  # allocate memory
        time.sleep(1)
        mem = get_memory()
        memory_usage.append(mem)
        print(f"Step {i+1}: Memory = {mem:.2f} MB")

# Run simulation
memory_leak()

# Detect leak (simple logic)
if memory_usage[-1] > memory_usage[0]:
    print("\n⚠ Possible Memory Leak Detected!")
else:
    print("\n✅ No Memory Leak")

# Plot graph
plt.plot(memory_usage, marker='o')
plt.title("Memory Usage Over Time")
plt.xlabel("Time")
plt.ylabel("Memory (MB)")
plt.show()