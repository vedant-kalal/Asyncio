import asyncio

async def fetch_data(id,sleep_time):
    print(f"Fetching data for id {id}")
    await asyncio.sleep(sleep_time)
    print(f"Data fetched for id {id}")
    return {"id":id,"data":"some_data"}


async def main():
    tasks = []
    async with asyncio.TaskGroup() as tg: # TaskGroup is a context manager that creates a group of tasks.
        # here async with is used , means it can make the tasks run parallel ina group (function named TaskGroup()) whihc is taken as tg.
        for i, sleep_time in enumerate([2,1,3], start=1): # enumerate() is used to get the index and value of the items in the list.
            task = tg.create_task(fetch_data(i,sleep_time))
            tasks.append(task)
    # after task group is exited, all the tasks are completed.
    # if any task fails/cancels, the task group will raise an exception and cancel all the other tasks.
    
    results = [task.result() for task in tasks]
    for result in results:
        print(f"received data: {result}")

asyncio.run(main())