import asyncio


# Define  a coruotine that simulates a time delay task
async def fetch_data(delay: int):
    print("fetching data...")
    # simulate a network call
    await asyncio.sleep(delay)
    print("data fetched")
    return {"data": 123}

# define another coroutine which calls the first couroutine
async def main():
    task1 = fetch_data(2)
    task2 = fetch_data(2)
    # await the fetch courotine , pausing execution of the main until fetch_data completes
    result1 = await task1
    print(f"recievd result {result1}")
    result2 = await task2
    print(f"recievd result {result2}")

asyncio.run(main())

# no concurrency