import asyncio


# Define  a coruotine that simulates a time delay task
async def fetch_data(delay: int):
    print("fetching data...")
    await asyncio.sleep(delay)
    print("data fetched")
    return {"data": 123}

# define another coroutine which calls the first couroutine
async def main():
    print("start of the main coroutine")
    task = fetch_data(2)
    # await the fetch courotine , pausing execution of the main until fetch_data completes
    result = await task
    print(f"recievd result {result}")
    print("end of main coroutine")

asyncio.run(main())