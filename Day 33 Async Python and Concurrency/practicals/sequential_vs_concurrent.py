
import asyncio
import time

async def task(name, delay):
    print(f"{name} started")
    await asyncio.sleep(delay)
    print(f"{name} completed")

async def sequential_execution():
    print("\nSequential Execution")
    start = time.perf_counter()

    await task("Task 1", 2)
    await task("Task 2", 2)
    await task("Task 3", 2)

    end = time.perf_counter()
    print(f"Sequential Time: {end - start:.2f} seconds")

async def concurrent_execution():
    print("\nConcurrent Execution")
    start = time.perf_counter()

    await asyncio.gather(
        task("Task 1", 2),
        task("Task 2", 2),
        task("Task 3", 2)
    )

    end = time.perf_counter()
    print(f"Concurrent Time: {end - start:.2f} seconds")

async def main():
    await sequential_execution()
    await concurrent_execution()

asyncio.run(main())
