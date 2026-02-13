import asyncio 

# Coroutine :- they are specialized Python functions defined with async def that can pause their execution using await to yield control back to the event loop, allowing other tasks to run. They are the foundation of asynchronous programming in Python, enabling non-blocking I/O operations and cooperative multitasking without the need for threads. 
# define a coroutine that simulates a time-consuming task
async def fetch_data(delay):
    print(f"Fetching data from API with delay {delay} seconds...")
    await asyncio.sleep(delay) # Simulate I/O operation (api call, file read, etc.)
    # await can only be used inside an async function
    print("Data fetched successfully!")
    return {"data": "some_data"} # return some data 

# Define another coroutine that calls the first coroutine
async def main():
    print("Start of main coroutine")
    task =  fetch_data(2)
    print("End of main coroutine")
    # await the fetch_data coroutine, pausing execution of main until fetch_data completes
    data = await task  # coroutine is does not gonna start until await is called or wraped in asyncio.create_task()
    print(f"Data received: {data}")


# run the main coroutine
asyncio.run(main())
    
# if we use 2 different task in code and run it through await then it gonna run one after another not parallelely , to solve it we gonna use asyncio.create_task()
