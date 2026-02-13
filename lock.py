import asyncio

# An asyncio.Lock is a synchronization primitive that can be used to control access to a shared resource by multiple coroutines.
# It is a mutual exclusion lock, meaning that only one coroutine can hold the lock at a time.
lock = asyncio.Lock()

shared_resource = 1
async def worker(id):
    global shared_resource
    print(f"Worker {id} is trying to acquire the lock,current resource is {shared_resource} ")
    async with lock:
        # Critical section starts
        print(f"Worker {id} has acquired the lock")
        shared_resource += 1
        await asyncio.sleep(1) # simulating any I/O function
        print(f"worker changed the resource,final resource is {shared_resource}")
        print(f"Worker {id} is releasing the lock")
        # Critical section ends

async def main():
    tasks = []
    for i in range(5):
        task = asyncio.create_task(worker(i))
        tasks.append(task)
    await asyncio.gather(*tasks)

asyncio.run(main())