import asyncio

# An asyncio.Semaphore is a synchronization primitive that can be used to control access to a shared resource by multiple coroutines.
# It is a counting semaphore, meaning that it can be acquired by multiple coroutines at a time, up to the limit specified when the semaphore was created.
semaphore = asyncio.Semaphore(2) # allow 2 coroutines to access the resource at a time

async def worker(id):
    print(f"Worker {id} is trying to acquire the semaphore")
    async with semaphore:
        # Critical section starts
        print(f"Worker {id} has acquired the semaphore")
        await asyncio.sleep(1) # simulating any I/O function
        print(f"Worker {id} is releasing the semaphore")
        # Critical section ends

async def main():
    tasks = []
    for i in range(5):
        task = asyncio.create_task(worker(i))
        tasks.append(task)
    await asyncio.gather(*tasks)

asyncio.run(main())
