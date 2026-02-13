import asyncio

async def fetch_data(id,sleep_time):
    print(f"Fetching data for id {id}")
    await asyncio.sleep(sleep_time)
    print(f"Data fetched for id {id}")
    return {"id":id,"data":"some_data"}


async def main():
    # gather() is used to run multiple coroutines in parallel/concurrently and wait for all of them to complete.
    # It returns a list of results in the same order as the coroutines were passed to it.
    #But the main issue in gather() is that , it is not good in error handling
    # like if any one of the coroutine fails it doesnt stop the other coroutines to run.
    results =  await asyncio.gather(fetch_data(1,2),fetch_data(2,1),fetch_data(3,3))
    for result in results:
        print(f"Data received: {result}")

asyncio.run(main())
