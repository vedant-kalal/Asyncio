import asyncio

async def fetch_data(id,sleep_time):
    print(f"Fetching data for id {id}")
    await asyncio.sleep(sleep_time)
    print(f"Data fetched for id {id}")
    return {"id":id,"data":"some_data"}

# create_task() is used to schedule the execution of a coroutine object, returning a Task object.
# create_task() helps in running another coroutine in parallel if the first coroutine is blocked or waiting for I/O operation to complete.
async def main():
    task1 = asyncio.create_task(fetch_data(1,2))
    task2 = asyncio.create_task(fetch_data(2,3))
    task3 = asyncio.create_task(fetch_data(3,1))
    # here total 2+3+1 = 6 seconds should be taken if all coroutines are run sequentially.
    # but here it gonna take only 3 seconds as it gonna run in parallel.
    # when 1st coroutine runs it waits for 2 secs (it is waiting) so 2nd coroutine gonna run in parallel. and same for 3rd coroutine.
    # so total time gonna be 2-3 seconds.
    result1 = await task1
    result2 = await task2
    result3 = await task3
    print(result1)
    print(result2)
    print(result3)

async def main2():
    # But if we want that 3rd coroutine should run after 1st and 2nd coroutine we can fit code in the way we want the whole process to run.
    task1 = asyncio.create_task(fetch_data(1,2))
    task2 = asyncio.create_task(fetch_data(2,3))
    
    result1 = await task1
    result2 = await task2

    task3 = asyncio.create_task(fetch_data(3,1))

    result3 = await task3
    print(result1)
    print(result2)
    print(result3)

asyncio.run(main())
asyncio.run(main2())

