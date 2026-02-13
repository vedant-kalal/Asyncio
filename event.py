import asyncio


async def waiter(event):
    print("Waiter is waiting for the event")
    await event.wait() # wait for the event to be set
    print("Event is set, waiter can proceed")

async def setter(event):
    print("Setter is setting the event")
    await asyncio.sleep(2)
    event.set() # set the event
    print("Event is set")

# An asyncio.Event is a synchronization primitive that can be used to signal between coroutines.
# It is a simple flag that can be set or cleared by one coroutine and waited for by another.
async def main():
    event = asyncio.Event() # create an event object
    waiter_task = asyncio.create_task(waiter(event))
    setter_task = asyncio.create_task(setter(event))
    await asyncio.gather(waiter_task, setter_task)

asyncio.run(main()) # run the main coroutine