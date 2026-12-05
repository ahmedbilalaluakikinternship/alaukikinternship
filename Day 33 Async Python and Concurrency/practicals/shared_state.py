
import threading
import time

counter = 0
lock = threading.Lock()

def increment_counter():
    global counter

    for _ in range(100000):
        with lock:
            counter += 1

thread1 = threading.Thread(target=increment_counter)
thread2 = threading.Thread(target=increment_counter)

start = time.perf_counter()

thread1.start()
thread2.start()

thread1.join()
thread2.join()

end = time.perf_counter()

print("Final Counter:", counter)
print(f"Execution Time: {end - start:.4f} seconds")
